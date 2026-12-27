"""Finite checks for the owner simulations. Standard library only."""

from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def bits(width):
    return product((0, 1), repeat=width)


def subsets(indices):
    for k in range(len(indices) + 1):
        yield from combinations(indices, k)


def resets():
    # All unary sources, head truth tables, and additive tables with
    # an arbitrary extra input. Evaluate in both possible exit orders.
    cases = rejected = 0
    for f, k, g in product(bits(2), bits(8), bits(4)):
        flat = f[0] == f[1]
        if flat and any(k[2 * f[0] + v] != k[4 + 2 * f[0] + v] for v in (0, 1)):
            rejected += 1
            continue
        for z, a, earlier, rev in bits(4):
            y = f[z]
            if rev:
                head = k[4*a + 2*y + earlier]
                add = g[2*(z ^ y) + head]
            else:
                add = g[2*(z ^ y) + earlier]
                head = k[4*a + 2*y + add]
            msg = z if flat else head
            u = msg ^ f[0] if flat else f[0]

            def decode_head(w):
                return k[2*f[0] + w] if flat else msg

            if rev:
                h = decode_head(earlier)
                r = g[2*u + h]
            else:
                r = g[2*u + earlier]
                h = decode_head(r)
            assert (h, r) == (head, add)
            cases += 1
    # Opposite sign with source stalled and previous values 1,0.
    assert len({(z, a ^ z) for a, z in bits(2)}) == 4
    print("reset", cases, "excluded table triples", rejected)


def sequential():
    # Four consecutive rows of width three. The second pair's targets
    # can depend on every input of the first pair through its output.
    def run(raw, seed):
        last = seed
        targets = []
        for step in range(0, 12, 6):
            x = raw[step:step+3]
            z = raw[step+3:step+6]
            y = tuple((x[j] ^ last[j]) & (1 - last[(j+1) % 3]) for j in range(3))
            if last[1]:
                targets.append(step)
            elif last[2]:
                targets.append(step+1)
            elif x[0] == last[0] and x[1] != last[1]:
                targets.append(step+3)
            last = tuple((z[j] ^ y[j]) & (1 - y[(j+1) % 3]) for j in range(3))
        return last, targets

    checks = 0
    for x, a in product(bits(12), bits(3)):
        out, targets = run(x, a)
        for group in subsets(targets):
            y = list(x)
            for j in group:
                y[j] ^= 1
            assert run(y, a)[0] == out
            checks += 1
    print("simultaneous subsets", checks)


def switches():
    # Use complementary pairs. The other cases should have a shared
    # enabling bit on some coordinate, which permits a single invisible flip.
    checked = 0
    for x, y in product(bits(2), repeat=2):
        def transfer(u):
            return int(u == x), int(u == y)

        dormant = False
        for u in bits(2):
            for k in range(2):
                v = list(u)
                v[k] ^= 1
                size = sum(i != j for i, j in zip(transfer(u), transfer(tuple(v))))
                dormant |= size == 0
                if all(i != j for i, j in zip(x, y)):
                    assert size <= 1
        assert dormant == any(i == j for i, j in zip(x, y))
        checked += 1

    def layer(row, x):
        a, b, c, d = row
        return (x[0] ^ (a & b), x[1] ^ (a | b),
                x[2] ^ (c & d), x[3] ^ (c | d))

    def outside(row, a):
        u, v, w, z = row
        # Can duplicate a signal. Only boundary discrepancies correct it.
        return (u ^ a, u, (w & v) ^ a, z | v)

    count = naive = 0
    for a in (0, 1):
        for active in (c for k in range(4) for c in combinations(range(16), k)):
            data = [int(i in active) for i in range(16)]
            row = ref = uncorrected = (a, 0, 1, a)
            code = []
            for j in range(4):
                row = layer(row, data[4*j:4*j+4])
                ref = layer(ref, (0,)*4)
                uncorrected = layer(uncorrected, (0,)*4)
                if j in (0, 2, 3):
                    code.append(tuple(x ^ y for x, y in zip(row, ref)))
                    if j != 3:
                        row = ref = outside(row, a)
                        uncorrected = outside(uncorrected, a)
            assert sum(map(sum, code)) <= len(active)
            naive += sum(x != y for x, y in zip(uncorrected, row)) > len(active)
            replay = (a, 0, 1, a)
            feed = iter(code)
            for j in range(4):
                replay = layer(replay, (0,)*4)
                if j in (0, 2, 3):
                    replay = tuple(x ^ y for x, y in zip(replay, next(feed)))
                    if j != 3:
                        replay = outside(replay, a)
            assert replay == row
            count += 1
    assert naive > 0
    print("switch tables", checked, "network", count, "uncorrected failures", naive)


def causal():
    # Exact expectation for all 2^(1+2+4) flags using a three-bit history.
    # At each step a mark has probability 1/3 and draws a fair bit.
    for rule in bits(7):
        mean = Fraction()
        for steps in product(range(3), repeat=3):
            weight = Fraction(1)
            history = 0
            for symbol in steps:
                flag = rule[history]
                if flag:
                    weight *= Fraction(6, 5) if symbol == 0 else Fraction(3, 5)
                weight *= Fraction(2, 3) if symbol == 0 else Fraction(1, 6)
                history = 2*history + 1 + int(symbol == 2)
            mean += weight
        assert mean == 1

    # A toy catalog with rare exceptions and uncertain positions.
    catalog = [x for x in bits(10) if sum(x) <= 1 or x[:7] == (1,)*7]
    masks = list(combinations(range(10), 5))

    def read(x, mask):
        cell, decoded, rare = catalog, [], []
        for i in range(10):
            u = sum(r[i] for r in cell)
            guess = int(2*u > len(cell))
            certain = not cell or 4*min(u, len(cell)-u) < len(cell)
            if certain and x[i] != guess:
                rare.append(i)
            bit = guess if certain and i in mask else x[i]
            decoded.append(bit)
            cell = [r for r in cell if r[i] == bit]
        return tuple(decoded), rare

    avoided = missed = 0
    for word in catalog:
        true, exceptions = read(word, ())
        assert true == word and 4**len(exceptions) <= len(catalog)
        ok = 0
        for mask in masks:
            recovered = read(word, mask)[0] == word
            assert recovered == set(exceptions).isdisjoint(mask)
            ok += recovered
            missed += not recovered
        assert ok > 0
        avoided += ok
    print("predictable flags", 128, "mask successes", avoided, "failures", missed)


def batched():
    # Check the frozen-counter decoder, given room and covering masks.
    # No probability estimate is inferred from these small parameters.
    rng = Random(20261228)
    rounds, width = 8, 24
    groups = [tuple(range(j*width, (j+1)*width)) for j in range(rounds)]
    middle = sum(groups[1:-1], ())
    end = groups[0] + groups[-1]

    def cover(indices, needed, size):
        labels = set(indices) & set(needed)
        assert len(labels) <= size
        pad = [i for i in indices if i not in labels]
        return labels.union(pad[:size-len(labels)])

    def read(row, indices, mask, marks):
        picks = cover(indices, set(mask) | set(marks), width//2)
        return {i: row[i] for i in picks}

    def cell(book, values):
        return [w for w in book if all(w[i] == b for i, b in values.items())]

    def frozen(book, lead, prefix):
        cand = cell(book, lead)
        ref = cand[0]
        hits = [0]*len(ref)
        for i in middle:
            if i not in prefix:
                break
            for j in middle:
                if j >= i and rounds*sum(w[j] != ref[j] for w in cand) >= len(cand):
                    hits[j] += 1
            cand = [w for w in cand if w[i] == prefix[i]]
            assert cand
        return ref, {i for i, count in enumerate(hits) if count >= width}

    cases = marks_seen = extra = 0
    for _ in range(5):
        book = []
        for j in range(16):
            w = [0]*(rounds*width)
            for idx, group in enumerate(groups):
                # A persistent correlated bit and a rarer discrepancy.
                if 1 < idx < rounds - 1:
                    w[group[0]] = j % 2
                if rng.randrange(2):
                    w[rng.choice(group[1:])] = 1
            book.append(tuple(w))
        for row in book:
            ref_end = cell(book, {i: row[i] for i in middle})[0]
            end_change = {i for i in end if ref_end[i] != row[i]}
            end_reads = {}
            for group in (groups[0], groups[-1]):
                mask = cover(group, end_change, width//4)
                end_reads.update(read(row, group, mask, ()))
            lead = {i: b for i, b in end_reads.items() if i in groups[0]}
            # The advice writer can simulate on the true prefix.
            named = []
            true_prefix = {}
            for group in groups[1:-1]:
                ref, marks = frozen(book, lead, true_prefix)
                need = {i for i in group if ref[i] != row[i] and i not in marks}
                extra += len(need)
                named.append(cover(group, need, width//4))
                true_prefix.update({i: row[i] for i in group})
            # The reader has the leading readings, the two masks,
            # and the readings from *completed* middle batches only.
            known = {}
            for group, mask in zip(groups[1:-1], named):
                ref, marks = frozen(book, lead, known)
                marks_seen += len(marks.intersection(group))
                got = read(row, group, mask, marks)
                known.update({i: got.get(i, ref[i]) for i in group})
            last_ref = cell(book, known)[0]
            known.update({i: end_reads.get(i, last_ref[i]) for i in end})
            assert tuple(known[i] for i in range(len(row))) == row
            cases += 1
    assert extra and marks_seen
    print("batch decodes", cases, "marked", marks_seen, "needed unmarked", extra)


def private_formula():
    # After removing the second pin of g(f(x,y),x), the inputs first
    # meet at f. Moving the intercept to g is necessary in general.
    failures = total = 0
    for f, g in product(bits(4), repeat=2):
        if sum(g) not in (1, 3) or not any(f) or all(f):
            continue
        seen = {}
        for x, y in bits(2):
            v = f[2*x+y]
            seen.setdefault(v, set()).add(g[2*v+x])
        failures += any(len(v) > 1 for v in seen.values())
        total += 1
    assert failures
    print("private formula tables", total, "unmoved failures", failures)


def stable_triples():
    choices = tested = wrong = no_unlock = 0
    for x, y, eligible in product(bits(3), repeat=3):
        u = [i for i in range(3) if eligible[i]]
        if len(u) < 2:
            continue
        tested += 1
        lost = rigid = 0
        for j in u:
            choices += 1
            z = y[j] if sum(y[i] for i in u) <= 1 else 0
            rigid += z != x[j]
            reads = [i for i in range(3) if i != j]
            if not any(x[i] for i in reads):
                lost += z != x[j]
        no_unlock += rigid == len(u)
        assert lost <= 1
        assert lost == 0 or any(x[i] != y[i] for i in u)
        wrong += lost
    assert no_unlock > 0
    print("triple settings", tested, "choices", choices, "failed choices", wrong,
          "rigid impossibilities for this predictor", no_unlock)


def broad_rows():
    # Row expansion identity used in cuts.md.
    counts = 0
    for w in range(2, 9):
        ders = [p for p in permutations(range(w)) if all(i != p[i] for i in range(w))]
        for k in range(1, w):
            gains = [sum(j >= k for j in p[:k]) for p in ders]
            assert (w-1)*sum(gains) == k*(w-k)*len(ders)
            assert 3*sum(4*g >= min(k, w-k) for g in gains) >= len(ders)
            counts += len(gains)
    # The physical relabeling test at B=16 with two affine bins.
    rng = Random(20261227)
    labels = list(range(16))
    worst = 0
    for _ in range(64):
        rng.shuffle(labels)
        worst = max(worst, min(
            sum(((u ^ v) & a).bit_count() % 2 == 0
                for u, v in zip(labels[::2], labels[1::2]))
            for a in range(16)))
    assert worst > 0
    # Collision for both choices of sign at every update of two rows.
    collisions = 0
    for signs in bits(8):
        def run(raw):
            parity = sum(raw) % 2
            y = tuple(b ^ parity for b in raw[:4])
            for j in (0, 4):
                y = tuple((raw[j+4+i] ^ y[i] ^ signs[j+i]) & (1-y[(i+1)%4])
                          for i in range(4))
            return parity, y

        for u, v in combinations(range(4), 2):
            x = [int(i in (u, v)) for i in range(12)]
            z = x.copy()
            z[4+(u-1)%4] = z[4+(v-1)%4] = 1
            assert x != z and run(x) == run(z)
            collisions += 1
    print("derangement gains", counts, "forced same colors", worst, "collisions", collisions)


if __name__ == "__main__":
    resets()
    sequential()
    switches()
    causal()
    batched()
    private_formula()
    stable_triples()
    broad_rows()
