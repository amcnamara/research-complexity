"""Small exact checks for the vertex isolation and matching sum arguments."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from random import Random


def words(n):
    return list(product(range(2), repeat=n))


def pivot():
    # Vary one column, keep the others fixed. Use all solutions, with a
    # nonuniform positive distribution including the original word.
    h, n = 4, 7
    digits = words(h)
    base = [digits[i] for i in (3, 5, 6, 9, 10, 12)]
    offsets = words(n)
    count = changed = 0
    for x in offsets:
        candidates = []
        for y in offsets:
            u = tuple(sum((x[j] - y[j]) * base[j][a] for j in range(n - 1))
                      for a in range(h))
            candidates.append((y[-1] - x[-1], u))
        for b in digits:
            support = [(v, u) for v, u in candidates if all(u[j] == b[j] * v
                                                            for j in range(h))]
            assert (0, (0,) * h) in support
            mass = sum(i * v**2 for i, (v, u) in enumerate(support, 1))
            if not mass:
                continue
            changed += 1
            for d in digits:
                test = sum(i * (sum(a * z for a, z in zip(d, u)) - v)**2
                           for i, (v, u) in enumerate(support, 1))
                meet = sum(a * z for a, z in zip(d, b))
                assert test == (meet - 1)**2 * mass
                assert (test > 0) == (meet != 1)
                count += 1
    print("pivot: changed supports, tested entries", changed, count)


def small_matching():
    # Two free-bit ports (0,1) and six ports of third-bit labels (2,...,7).
    # Rows have three repeatable exits. Keep the labels on parallel edges.
    rng = Random(73)
    rows = tuple(range(8))
    private = tuple(range(8, 16))
    shared, fixed, parity = 16, 17, 18
    core = (0, 1) + private + (shared, fixed)
    terminals = rows[2:] + (parity,)
    labels = []

    def add(i, j, tag):
        assert i < j
        labels.append((i, j, tag))

    for i, j in combinations(rows, 2):
        add(i, j, ("pair", i, j))
    for i in rows:
        for label in range(3):
            if label == 0 and i < 2:
                add(i, shared, ("single", i))
            elif i < 2 or label != 1 + (i - 2) // 3:
                add(i, private[i], ("exit", i, label))
    add(0, 1, ("joint",))
    for i, j in combinations(private + (shared, fixed, parity), 2):
        add(i, j, ("dummy",))

    # Independently evaluate signed polynomials and the Schur factorization.
    # The edge variables are specialized only for this finite identity check.
    tests = 0
    for trial in range(3):
        matrix = [[0] * 19 for _ in range(19)]
        for i, j, _ in labels:
            matrix[i][j] += rng.randrange(-50, 51)
            matrix[j][i] = -matrix[i][j]

        @cache
        def pf(vertices):
            if not vertices:
                return 1
            i = vertices[0]
            return sum((-1)**(d+1) * matrix[i][vertices[d]] *
                       pf(vertices[1:d] + vertices[d+1:])
                       for d in range(1, len(vertices)) if matrix[i][vertices[d]])

        g = pf(core)
        assert g
        # Eliminate a skew block by ordinary row reduction, over Q.
        a = [[Fraction(matrix[i][j]) for j in core + terminals]
             for i in core + terminals]
        for i in range(len(core)):
            j = next(j for j in range(i, len(core)) if a[j][i])
            a[i], a[j] = a[j], a[i]
            a[i] = [v / a[i][i] for v in a[i]]
            for j in range(len(a)):
                if i != j and a[j][i]:
                    a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
        index = {v: i for i, v in enumerate(core + terminals)}

        @cache
        def small(vs):
            if not vs:
                return 1
            return sum((-1)**(d+1) * a[index[vs[0]]][index[vs[d]]] *
                       small(vs[1:d] + vs[d+1:]) for d in range(1, len(vs)))

        for flags in words(6):
            s = tuple(i for i, flag in zip(rows[2:], flags) if not flag)
            if len(s) % 2:
                s += (parity,)
            assert pf(core + s) == g * small(s)
            tests += 1
    print("principal Pfaffian comparisons", tests)

    # Check free bit table interpolation for all gains, including ties.
    ties = total = 0
    for c, a, b in product(range(-2, 3), repeat=3):
        table = {}
        for u, v in words(2):
            gain = c + a*u + b*v
            x = int(gain > 0)
            if gain == 0:
                ties += 1
            table[u, v] = (x, x*u, x*v, max(0, gain))
        base = table[0, 0]
        deltas = {key: tuple(t - b for t, b in zip(val, base))
                  for key, val in table.items() if any(key)}
        for key, val in table.items():
            terms = [base] + ([deltas[key]] if any(key) else [])
            assert tuple(map(sum, zip(*terms))) == val
            assert val[3] == c*val[0] + a*val[1] + b*val[2]
            total += 1
    print("local table values, tied gains", total, ties)


def decoded_matchings():
    # One free bit, one state bit. Use five actual port rows, two exits
    # each and six dummies before adding the optional parity dummy.
    rows = tuple(range(5))
    private = tuple(range(5, 10))
    shared, parity = 10, 11
    pairs = list(combinations(rows, 2))
    exits = [(i, 5 + a) for i in rows for a in (0, 1)]
    # An exit is tagged separately from a pair by its second coordinate.
    bit = [(10, 0), (10, 1)]
    z = [(11, i) for i in rows]
    all_tags = pairs + exits + bit + z
    rng = Random(417)
    scores = [{t: 0 for t in all_tags}] + [
        {t: rng.randint(-3, 3) for t in all_tags} for _ in range(49)]
    own = [(i, 5 + (i >= 2)) for i in rows]

    def direct(rest):
        if not rest:
            yield ()
            return
        i, *more = rest
        for raw in exits:
            if raw[0] == i:
                for suffix in direct(more):
                    yield (raw,) + suffix
        for j in more:
            for suffix in direct([l for l in more if l != j]):
                yield ((i, j),) + suffix

    def perfect(rest):
        if not rest:
            yield ()
            return
        i, *more = rest
        for j in more:
            labels = []
            if j < 5:
                labels.append(((i, j),))
                if (i, j) == (0, 1):
                    labels.append(tuple(own[:2]))
            elif i >= 5:
                labels.append(())
            elif j == private[i]:
                labels.append(((i, 6 if i < 2 else 5),))
            elif i < 2 and j == shared:
                labels.append((own[i],))
            if labels:
                for suffix in perfect([l for l in more if l != j]):
                    for label in labels:
                        yield label + suffix

    records = {s: set() for s in words(4)}
    for raw in direct(rows):
        flags = tuple(int(c in raw) for c in own)
        for a, b in words(2):
            bits = [a, b]
            data = set(raw) | {c for c, yes in zip(bit, bits) if yes}
            data.update(z[i] for i in rows if flags[i] and bits[int(i >= 2)])
            records[(b,) + flags[2:]].add(frozenset(data))

    comparisons = ties = lifted = 0
    for state, choices in records.items():
        b, *flags = state
        paid = {own[i] for i in rows[2:] if flags[i-2]}
        constant = set(paid)
        if b:
            constant.add(bit[1])
            constant.update(z[i] for i in rows[2:] if own[i] in paid)
        kept = [i for i in rows if own[i] not in paid] + list(private) + [shared]
        kept += [parity] if len(kept) % 2 else []
        matchings = list(perfect(kept))
        lifted += len(matchings)
        for score in scores:
            def value(data):
                return sum(score[t] for t in data)

            best = max(map(value, choices))
            winners = set()
            for raw in matchings:
                data = constant.union(raw)
                take = {bit[0]} | {z[i] for i in (0, 1) if own[i] in raw}
                if value(take) > 0:
                    data.update(take)
                record = frozenset(data)
                assert record in choices
                if value(record) == best:
                    winners.add(record)
            assert winners
            ties += len(winners) > 1
            comparisons += 1
    print("matching completions, state-score comparisons, ties", lifted, comparisons, ties)


def diagonal_sums():
    # One order on the whole bipartite graph. Try all partial matchings
    # between the two retained endpoint sets for each chosen offset.
    from itertools import permutations
    p, rounds = 6, 3
    count = 0
    for d in range(2*p-1):
        diag = [(i, d-i) for i in range(p) if 0 <= d-i < p]
        for mask in words(len(diag)):
            chosen = [e for e, bit in zip(diag, mask) if bit]
            left = [i for i, j in chosen]
            right = [j for i, j in chosen]
            feasible = (tuple(zip(a, b)) for j in range(len(left)+1)
                        for a in combinations(left, j) for b in permutations(right, j))
            weight = lambda m: sum(p*p - i*j for i, j in m)
            values = [weight(m) for m in feasible]
            assert values.count(max(values)) == 1 and max(values) == weight(chosen)
            count += 1
    # Exact support of three repetitions on each of three anti-diagonals
    # of a two by two array, using full edge coordinates.
    sums = {(0,)*4}
    for d in range(3):
        ids = [2*i+j for i in range(2) for j in range(2) if i+j == d]
        family = [tuple(int(i in ids and m[i]) for i in range(4)) for m in words(4)]
        for _ in range(rounds):
            sums = {tuple(a+b for a, b in zip(x, y)) for x in sums for y in family}
    assert len(sums) == (rounds+1)**4
    print("diagonal masks, side-two sums", count, len(sums))


def cross():
    # Four anchors in only three coordinates. All subset sums are unique.
    anchors = [(1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    payload = 3
    sums = set()
    for data in product(words(payload), repeat=len(anchors)):
        key = tuple(sum(x[i] * y[j] for x, y in zip(anchors, data))
                    for i in range(3) for j in range(payload))
        assert key not in sums
        sums.add(key)
    assert len(sums) == 2**(len(anchors)*payload)
    print("distinct cross blocks", len(sums))


if __name__ == "__main__":
    pivot()
    small_matching()
    decoded_matchings()
    diagonal_sums()
    cross()
