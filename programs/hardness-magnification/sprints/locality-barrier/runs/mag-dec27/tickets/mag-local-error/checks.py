"""Finite controls for the structural estimates. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, prod
from random import Random


def subsets(x):
    y = x
    while y:
        yield y
        y = (y - 1) & x
    yield 0


def gadget():
    choices = {b: [z for z in range(8) if (z.bit_count() <= 1) == b] for b in (0, 1)}
    for b, zs in choices.items():
        for mask in range(1, 8):
            assert {(z & mask).bit_count() % 2 for z in zs} == {0, 1}
        for z in zs:
            assert sum(z == a for a in (0, 1, 2, 4)) == b

    def generated(depth):
        if not depth:
            return rng.randrange(2)
        return rng.randrange(1, 512), generated(depth-1), generated(depth-1)

    def direct(tree, z):
        while isinstance(tree, tuple):
            mask, left, right = tree
            tree = (left, right)[(mask & z).bit_count() % 2]
        return tree

    # Enumerate the conditional simulation on three blocks. Each root query
    # uses a dictionary from unused blocks to the current full assignment.
    def simulate(tree, table, active):
        if isinstance(tree, int):
            return Q(tree), {0: Q(1)}
        mask, left, right = tree
        parity = {z: (v & mask).bit_count() % 2 for z, v in table.items()}
        if len(set(parity.values())) == 1:
            return simulate((left, right)[next(iter(parity.values()))], table, active)
        i = next(i for i in active if any(parity[z] != parity[y]
                 for z in table for y in table if z[:i]+z[i+1:] == y[:i]+y[i+1:]))
        first = next(iter(table))
        flip = next(z[i] for z in table if parity[z] != parity[first]
                    and z[:i]+z[i+1:] == first[:i]+first[i+1:])
        pair = {first[i], flip}
        rem = [j for j in active if j != i]
        trials = []
        for ans in (0, 1):
            reduced = {z[:i]+(-1,)+z[i+1:]: v for z, v in table.items()
                       if z[i] in pair and parity[z] == ans}
            assert len(reduced) * 4 == len(table)
            trials.append(simulate((left, right)[ans], reduced, rem))
        for fixed in {z[i] for z in table} - pair:
            reduced = {z[:i]+(-1,)+z[i+1:]: v for z, v in table.items() if z[i] == fixed}
            trials.append(simulate(tree, reduced, rem))
        hist = {}
        for _, child in trials:
            for cost, mass in child.items():
                hist[cost+1] = hist.get(cost+1, 0) + mass/4
        return sum(x for x, _ in trials)/4, hist

    rng = Random(838)
    count = 0
    for depth in (1, 2, 3):
        for _ in range(12):
            tree = generated(depth)
            for switches in product(range(2), repeat=3):
                raw = {z: sum(v << (3*j) for j, v in enumerate(z))
                       for z in product(*(choices[bit] for bit in switches))}
                answer, hist = simulate(tree, raw, [0, 1, 2])
                assert answer == Q(sum(direct(tree, x) for x in raw.values()), len(raw))
                assert sum(hist.values()) == 1
                for c in range(4):
                    assert sum(p for a, p in hist.items() if a > c) <= 2**depth * Q(3, 4)**c
                count += 1
    print("parity simulation and tail cases", count)


def prefix():
    n = 7
    count = 0
    for c in range(4):
        for outputs in product(range(2), repeat=1 << c):
            f = [outputs[x % (1 << c)] for x in range(1 << n)]
            means = [Q(sum(f[x] for x in range(1 << n) if x.bit_count() == j), comb(n, j))
                     for j in range(n+1)]
            for t in range(1, n+1):
                delta = sum((-1)**j * comb(t, j)*means[j] for j in range(t+1))
                assert abs(delta) <= Q(2**t * comb(c, t), comb(n, t))
                count += 1
    print("prefix functions and orders", count)


def activity():
    # Any c-read switch tree on a random layer has the law of a prefix.
    # Check the first-moment comparison for every prefix rule vanishing at zero.
    count = 0
    for n in range(5, 11):
        for c in range(1, 5):
            for active in range(1, c+1):
                singleton = Q(active, n)
                multiplicity = comb(c, active) * (1 << ((1 << c)-c-1))
                # Delete all higher-weight accepts. This minimizes each layer
                # probability and keeps the singleton rate.
                for t in range(1, n+1):
                    smallest = singleton*n*Q(comb(n-c, t-1), comb(n, t))
                    assert smallest >= singleton*t*(1-Q((c-1)*(t-1), n-1))
                    count += multiplicity
    print("activity lower envelope cases", count)


def coupling():
    # Two groups with three blocks each. Tapes for a group are independent
    # of the other group. Keep a table of full assignments indexed by the
    # still free blocks to implement each local pivot substitution exactly.
    rng = Random(121)
    labels = [[z for z in range(8) if (z.bit_count() <= 1) == bit] for bit in range(2)]

    def run(x):
        local = [Random(tape) for tape in tapes]
        tables = []
        for j in range(2):
            choices = [labels[int(i == marks[j] and (x >> j & 1))] for i in range(3)]
            tables.append({v: sum(a << (3*h) for h, a in enumerate(v))
                           for v in product(*choices)})
        used = [set(), set()]
        transcript = 1
        for _ in range(2):
            response = 0
            for j in range(2):
                mask = masks[transcript][j]
                while True:
                    tab = tables[j]
                    parity = {z: (v & mask).bit_count() % 2 for z, v in tab.items()}
                    if len(set(parity.values())) == 1:
                        response ^= next(iter(parity.values()))
                        break
                    # Use the remaining coordinates' own order. Iteration in
                    # pre-substitution order can expose a still unused switch.
                    first = min(tab)
                    for i in range(3):
                        diff = next((z for z in sorted(tab) if parity[z] != parity[first]
                                     and z[:i]+z[i+1:] == first[:i]+first[i+1:]), None)
                        if diff:
                            break
                    assert diff and i not in used[j]
                    used[j].add(i)
                    pair = {first[i], diff[i]}
                    a = local[j].randrange(4)
                    other = sorted({z[i] for z in tab}-pair)
                    reduced = {}
                    for z, val in tab.items():
                        ok = z[i] in pair and parity[z] == a if a < 2 else z[i] == other[a-2]
                        if ok:
                            reduced[z[:i]+(-1,)+z[i+1:]] = val
                    assert 4*len(reduced) == len(tab)
                    tables[j] = reduced
            transcript = 2*transcript + response
        full = [tables[j][local[j].choice(sorted(tables[j]))] for j in range(2)]
        check = 1
        for _ in range(2):
            check = 2*check + sum((v & a).bit_count() for v, a in zip(full, masks[check])) % 2
        assert check == transcript
        for j, val in enumerate(full):
            for i in range(3):
                assert (val >> (3*i) & 7) in labels[int(i == marks[j] and (x >> j & 1))]
        return full, transcript, used

    count = both = 0
    for _ in range(512):
        marks = [rng.randrange(3) for _ in range(2)]
        tapes = [rng.getrandbits(64) for _ in range(2)]
        masks = {m: [rng.randrange(512) for _ in range(2)] for m in (1, 2, 3)}
        zero, root, used = run(0)
        good = sum(1 << i for i in range(2) if marks[i] not in used[i])
        both += good == 3
        values = {}
        for x in subsets(good):
            full, transcript, fresh = run(x)
            assert transcript == root and fresh == used
            for j, val in enumerate(full):
                key = (j, x >> j & 1)
                assert values.setdefault(key, val) == val
                if not key[1]:
                    assert val == zero[j]
            count += 1
    assert both > 0
    print("coupled assignments, both groups good", count, both)


def interpolate(points, values, length):
    if len(points) == 1:
        return [(values[points[0]], ())]
    majority = sum(1 << i for i in range(length)
                   if 2*sum(x >> i & 1 for x in points) > len(points))
    base = values.get(majority, values[points[0]])
    terms = [(base, ())]
    for i in range(length):
        subset = [x for x in points if (x ^ majority) >> i & 1]
        if subset:
            val = {x: (values[x]-base)/(2*(x ^ majority).bit_count()) for x in subset}
            terms.extend((2*c, cond+((i, 1-(majority >> i & 1)),))
                         for c, cond in interpolate(subset, val, length))
    return terms


def scores():
    count = 0
    for mask in range(1, 256):
        points = [x for x in range(8) if mask >> x & 1]
        k = (len(points)-1).bit_length()
        basis = {}
        for a in points:
            terms = interpolate(points, {x: Q(x == a) for x in points}, 3)
            assert sum(abs(c) for c, _ in terms) <= 7**k
            assert max(len(cond) for _, cond in terms) <= k
            basis[a] = [sum(c for c, cond in terms if all(y >> i & 1 == b for i, b in cond))
                        for y in range(8)]
        for y in range(8):
            assert sum(basis[a][y] for a in points) == 1
            score = len(points)*sum(basis[a][y]**2 * (a ^ y).bit_count() for a in points)
            assert (score == 0 if y in points else score >= 1)
            count += 1
    print("interpolated membership cases", count)


def adaptive(points, values, length, ratio):
    # Each returned test is its vector of signed values on the cube.
    # Balanced children are mixed by taking a product of probability laws.
    if len(points) == 1:
        return [(values[points[0]], (1,)*(1 << length), 0)]
    majority = sum(1 << i for i in range(length)
                   if 2*sum(x >> i & 1 for x in points) > len(points))
    subsets_i = [[x for x in points if (x ^ majority) >> i & 1] for i in range(length)]
    cube = range(1 << length)
    for i, subset in enumerate(subsets_i):
        if ratio*len(subset) >= len(points):
            rest = [x for x in points if x not in subset]
            halves = [adaptive(pts, values, length, ratio) for pts in [rest, subset]]
            sums = [sum(abs(c) for c, _, _ in part) for part in halves]
            budget = max(sums)
            if not budget:
                return []
            laws = [[(abs(c)/budget, tuple(v if c >= 0 else -v for v in vals), h)
                     for c, vals, h in part if c] for part in halves]
            for j, law in enumerate(laws):
                if sums[j] < budget:
                    law.append((1-sums[j]/budget, (0,)*len(cube), 0))
            return [(budget*p*q, tuple((b if (x ^ majority) >> i & 1 else a)[x]
                                       for x in cube), 1+max(h, k))
                    for (p, a, h), (q, b, k) in product(*laws)]
    base = values.get(majority, values[points[0]])
    terms = [(base, (1,)*len(cube), 0)]
    for i, subset in enumerate(subsets_i):
        if subset:
            val = {x: (values[x]-base)/(2*(x ^ majority).bit_count()) for x in subset}
            for c, vals, h in adaptive(subset, val, length, ratio):
                terms.append((2*c, tuple(vals[y] if (y ^ majority) >> i & 1 else 0
                                         for y in cube), h+1))
    return terms


def balanced():
    checked = 0
    for mask in range(1, 256):
        pts = [x for x in range(8) if mask >> x & 1]
        for ratio in (2, 3, 5):
            r = 0
            while ratio**(r+1) <= len(pts):
                r += 1
            sums = [Q(0)]*8
            for a in pts:
                terms = adaptive(pts, {y: Q(y == a) for y in pts}, 3, ratio)
                assert sum(abs(c) for c, _, _ in terms) <= 7**r
                assert all(ratio**h <= len(pts)*(ratio-1)**h for _, _, h in terms)
                for x in range(8):
                    val = sum(c*test[x] for c, test, _ in terms)
                    if x in pts:
                        assert val == (x == a)
                    sums[x] += val
            assert sums == [1]*8
            checked += 1
    print("balanced and imbalanced extension cases", checked)


def placement():
    # Four slots, two real symbols, four labels. Exact averaging over
    # all injections and all filler words for each character.
    from itertools import permutations
    rows = list(permutations(range(4), 2))
    samples = []
    for x, y in product(range(2), repeat=2):
        outcomes = []
        for i, j in rows:
            rest = [h for h in range(4) if h not in (i, j)]
            for a, b in product(range(4), repeat=2):
                labels = {i: x, j: y, rest[0]: a, rest[1]: b}
                outcomes.append(sum(label << (2*t) for t, label in labels.items()))
        distinct = sum(len({z >> (2*t) & 3 for t in range(4)}) == 4 for z in outcomes)
        assert Q(distinct, len(outcomes)) == (Q(1, 8) if x != y else 0)
        samples.append(outcomes)
    for mask in range(256):
        width = sum(bool(mask >> (2*t) & 3) for t in range(4))
        vals = [Q(sum((-1)**((mask & x).bit_count()) for x in sample), len(sample))
                for sample in samples]
        assert max(map(abs, vals)) <= Q(1, 2**width)
        if width < 2:
            assert vals[0]+vals[3] == vals[1]+vals[2]
        if width > 2:
            assert not any(vals)
    print("character and placement checks", 256*len(samples))


def layer_weights():
    count = 0
    for w in range(7, 15):
        length, b = 1 << w, 2*w
        step = 8*b
        u = isqrt((length-b)//step)
        layers = list(range(b+1))+[b+step*i*i for i in range(1, u+1)]
        def denominator(s):
            return prod(s-r for r in layers if r != s)
        weights = {s: Q(denominator(0), denominator(s)) for s in layers}
        assert all((weights[s] > 0) == (s % 2 == 0) for s in range(b+1))
        assert sum(abs(a) for s, a in weights.items() if s > b) < Q(1, length**5)
        for p in range(len(layers)-1):
            for j in range(p+1):
                # Exchangeability reduces every prescription to these two counts.
                assert sum(a * comb(s, j) * comb(length-s, p-j) for s, a in weights.items()) == 0
                count += 1
    print("signed layer prescriptions", count)


def switches():
    # For each choice of one other switch as a neighbour, test all
    # private readouts on each activation set and each of its subsets.
    n = 5
    count = 0
    for neighbours in product(*[[j for j in range(n) if j != i] for i in range(n)]):
        for active in range(1 << n):
            private = [i for i, j in enumerate(neighbours)
                       if active >> i & 1 and not active >> j & 1]
            frequencies = {}
            for x in subsets(active):
                y = tuple((x >> i & 1) ^ (x >> j & 1) for i, j in enumerate(neighbours))
                assert all(y[i] == (x >> i & 1) for i in private)
                frequencies[y] = frequencies.get(y, 0)+1
            assert max(frequencies.values()) <= 1 << (active.bit_count()-len(private))
            count += 1
    print("private switch cases", count)


def cuts():
    # Use nonuniform coordinate sets at different slots, with a common
    # selected coordinate. Check the second moment before and after toggling.
    masks = [3, 5, 7, 1, 5]
    pairs = list(combinations(range(len(masks)), 2))
    total = 0
    for toggle in (False, True):
        weights = []
        for x in product(*(subsets(mask) for mask in masks)):
            value = 0
            for i, j in pairs:
                shared = masks[i] & masks[j] & ~int(toggle)
                if not (x[i] ^ x[j]) & shared:
                    value += 1 << shared.bit_count()
            weights.append(value)
        assert sum(weights) == len(weights)*len(pairs)
        predicted = sum((1 << (masks[i] & masks[j] & ~int(toggle)).bit_count())-1
                        for i, j in pairs)
        assert sum((a-len(pairs))**2 for a in weights) == len(weights)*predicted
        total += len(weights)
    # Every small admissible pair of masks. Disjoint design has untouched
    # second slot. The split design shares bit zero.
    comparisons = 0
    for a in range(1, 8, 2):
        for b in (0, 1, 3, 5, 7):
            for u in range(8):
                for bit in (0, 1):
                    aims = (u ^ bit, u)
                    fixed_B = (u & ~a, u & ~b)
                    full = tuple((aims[j] & side) | fixed_B[j] for j, side in enumerate((a, b)))
                    assert full == aims
                    assert (full[0] == full[1]) == (bit == 0)
                    comparisons += 1
    print("cut mixture assignments, context comparisons", total, comparisons)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    gadget()
    prefix()
    activity()
    coupling()
    scores()
    balanced()
    placement()
    layer_weights()
    switches()
    cuts()
