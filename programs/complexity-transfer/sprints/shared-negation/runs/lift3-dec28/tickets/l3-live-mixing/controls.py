"""Small exact checks for live.md, settings.md, inside.md and faces.md."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b


def influences():
    # Every monotone function on four variables, on every face, at three biases.
    n = 4
    cube = range(1 << n)
    edges = [(x, x | b) for x in cube for b in bits(15 ^ x)]
    count = 0
    for table in range(1 << len(cube)):
        f = [(table >> x) & 1 for x in cube]
        if any(f[x] > f[y] for x, y in edges):
            continue
        count += 1
        for fixed in cube:
            free = tuple(bits(15 ^ fixed))
            u = len(free)
            for at in cube:
                if at & fixed != at:
                    continue
                points = [(x, (x ^ at).bit_count()) for x in cube if x & fixed == at]
                for num in (1, 2, 3):
                    mass = piv = value = mixed = 0
                    for x, h in points:
                        p = num**h * (4 - num)**(u - h)
                        mass += p
                        piv += p * sum(f[x] != f[x ^ b] for b in free)
                        value += p * f[x]
                        mixed += p * h * f[x]
                    assert mass == 4**u
                    assert piv * num * (4-num) == 16*mixed - 4*u*num*value
                    assert 4*piv*piv*num*(4-num) <= 16*u*mass*mass
    assert count == 168
    print("Monotone tables, faces, biases", count, 3**n, 3)


def layer_edges():
    for n in range(1, 129):
        total = 0
        for j in range(n):
            count = comb(n, j) * (n-j)
            uniform_step = Fraction(1, count * n)
            incidence = sum(Fraction(1, n * (n+1) * comb(n, i)) for i in (j, j+1))
            assert uniform_step == incidence
            total += count * uniform_step
        assert total == 1
    print("Full-bias unoriented edge laws through dimension", n)


# Actual inputs of five NOTs. Only positive operations and earlier complements.
parents = (0, 0, 1, 3, 12)
indices = tuple(range(len(parents)))


def clamp(i, w, x):
    a, b, c, d = (int(bool(x & (1 << j))) for j in range(4))
    r, s, t, u, _ = (int(not w & (1 << j)) for j in indices)
    return (a & b, c | (b & d), (r & c) | d, (r | s) & (a | b),
            (u & a) | (t & b) | (c & d))[i]


def word(x):
    w = 0
    for i in indices:
        w |= clamp(i, w, x) << i
    return w


def orders():
    return [o for o in permutations(indices)
            if all(not (parents[i] & sum(1 << j for j in o[h:]))
                   for h, i in enumerate(o))]


def signature(o, pair):
    a, b = pair
    i = next(j for j in o if (a ^ b) & (1 << j))
    assert not a & (1 << i) and b & (1 << i)
    assert a & parents[i] == b & parents[i]
    return i, a & parents[i]


def refinement():
    records = set()
    changed = trials = 0
    for order in permutations((1, 2, 4, 8)):
        xs = [sum(order[:i]) for i in range(5)]
        ws = list(map(word, xs))
        seen = set()
        for a, b in zip(ws, ws[1:]):
            if a != b:
                records.add((a, b))
                now = {signature(o, (a, b)) for o in orders()}
                assert not seen & now
                seen.update(now)
        for l, r in combinations(range(5), 2):
            if ws[l] == ws[r]:
                assert len(set(ws[l:r+1])) == 1
                continue
            for start, end, inc in ((l, r, 1), (r, l, -1)):
                j = next(j for j in range(start, end, inc) if ws[j+inc] != ws[start])
                h = min(j, j+inc)
                for o in orders():
                    i, setting = signature(o, (ws[h], ws[h+1]))
                    changed += i != signature(o, (ws[l], ws[r]))[0]
                    assert ws[start] & parents[i] == setting
                    assert clamp(i, ws[start], xs[l]) < clamp(i, ws[start], xs[r])
                    trials += 1
    assert changed > 0
    print("First exits checked, changes of first digit", trials, changed)
    return sorted(records)


def subset_test(pairs):
    # Test every possible set of unavailable records against direct enumeration.
    k = len(indices)
    full = (1 << k) - 1
    limit = len(pairs)
    oracle = [[signature(o, p) for p in pairs] for o in orders()]
    # Each item gives all membership lists for one transition, including empty ones.
    steps = defaultdict(list)
    for state in range(full):
        if any(state >> i & 1 and parents[i] & ~state for i in indices):
            continue
        for i in indices:
            if state >> i & 1 or parents[i] & ~state:
                continue
            groups = []
            for tau in range(full + 1):
                if tau & ~parents[i]:
                    continue
                groups.append(sum(1 << r for r, (a, b) in enumerate(pairs)
                                  if not ((a ^ b) & state) and (a ^ b) >> i & 1
                                  and a & parents[i] == tau))
            steps[state].append((state | (1 << i), groups))
    for bad in range(1 << limit):
        optimum = min(len({v for j, v in enumerate(sig) if not (bad >> j & 1)})
                      for sig in oracle)
        E = [[False] * (limit+1) for _ in range(full+1)]
        E[0] = [True] * (limit+1)
        for state in range(full):
            for dest, groups in steps[state]:
                absent = sum(not (g & ~bad) for g in groups)
                small = [len(groups) <= absent+h for h in range(limit+1)]
                for q in range(limit+1):
                    E[dest][q] |= any(E[state][q-h] and small[h] for h in range(q+1))
        assert E[full] == [optimum <= q for q in range(limit+1)]
    print("Records, legal orders, availability patterns", limit, len(oracle), 1 << limit)


def selector():
    # Compare every pair of group endpoints with the same selected bin by
    # bounding the span of the raw totals inside each bin.
    checks = 0
    for sizes in ((1, 3, 7), (2, 2, 5, 6), (1, 1), (2, 3, 7, 8)):
        for h, r in product(range(1, 8), range(2, 8)):
            v = sum(a // h for a in sizes)
            width = (v + r) // r
            radius = h * (width + len(sizes))
            by_bin = defaultdict(set)
            for counts in product(*(range(a+1) for a in sizes)):
                x = sum(counts)
                b = sum(a // h for a in counts) // width
                start = b * h * width
                assert b < r and start <= x < start+radius
                remainder = sum(x >= start+u for u in range(1, radius+1))
                assert start+remainder == x
                by_bin[b].add(x)
                checks += 1
            assert all(max(xs) - min(xs) < radius for xs in by_bin.values())
            assert radius*r <= sum(sizes) + h*r*(2+len(sizes))
    print("Group count reconstructions", checks)


def triangular():
    # Structural propagation on (18). A positive number names a live wire,
    # zero denotes false and -1 denotes true. Record the original AND names.
    checks = 0
    for pattern in product((-1, 0, 1), repeat=5):
        ports = [v for b in pattern for v in (1, b, 1, 1)]
        total = ports.count(1)
        first, last = (total+2)//3, 2*total//3
        paths = {0: set(), -1: set()}
        and_names = {}

        def gate(x, y, is_and):
            blocker, neutral = (0, -1) if is_and else (-1, 0)
            if blocker in (x, y):
                return blocker
            if neutral in (x, y):
                return x if y == neutral else y
            w = len(paths)
            paths[w] = paths[x] | paths[y] | {x, y}
            return w

        row = [-1]
        free = fixed = 0
        for i, bit in enumerate(ports, 1):
            if bit == 1:
                x = len(paths)
                paths[x] = set()
                free += 1
            else:
                x = bit
                fixed += bit == -1
            row.append(0)
            new = [-1]
            for j in range(1, i+1):
                t = gate(x, row[j-1], True)
                if bit == 1 and 2 <= j-fixed <= free-1:
                    assert t > 0 and t != x and t != row[j-1]
                    and_names[free, j-fixed] = t
                new.append(gate(row[j], t, False))
            row = new
        for q in range(first, last+1):
            used = paths[row[fixed+q]]
            for r in range(1, total+1):
                if total <= 12*(total-r) <= 2*total:
                    for j in range(q-(total-r), q+1):
                        assert and_names[r, j] in used
                        checks += 1
    print("Surviving threshold AND checks", checks)


def earlier_settings():
    # Test (19) on every legal NOT order of the five-NOT circuit above.
    checked = 0
    for o in orders():
        for perm in permutations((1, 2, 4, 8)):
            x, paid = 0, set()
            for bit in perm:
                y = x | bit
                if word(x) != word(y):
                    i, _ = signature(o, (word(x), word(y)))
                    preceding = sum(1 << j for j in o[:o.index(i)])
                    settings = {(i, w) for w in range(1 << len(indices))
                                if not w & ~preceding and clamp(i, w, x) < clamp(i, w, y)}
                    assert (i, word(x) & preceding) in settings and not paid & settings
                    paid.update(settings)
                x = y
            assert len(paid) < 1 << len(o)
            checked += 1
    print("Earlier settings on joint orders", checked)


def unique_rise():
    # Actual binary search with the complemented outputs alone replaced.
    # Every pair of distinct leaf indices covers arbitrary right padding.
    checks = 0
    for k in range(1, 8):
        def digit(x, supplied):
            active = [0]
            for h in range(len(supplied)+1):
                width = 1 << (k-h-1)
                value = any(x >= u+width for u in active)
                if h == len(supplied):
                    return value
                active = ([u+width for u in active] if value else []) + (
                    active if supplied[h] else [])

        for x, y in combinations(range(1 << k), 2):
            level = k - (x ^ y).bit_length()
            true = tuple(1 - ((x >> (k-1-j)) & 1) for j in range(level))
            rises = [s for s in product((0, 1), repeat=level) if digit(x, s) < digit(y, s)]
            assert rises == [true]
            checks += 1
    print("Unique earlier settings of selector leaf pairs", checks)


if __name__ == "__main__":
    influences()
    layer_edges()
    # A record affects the oracle and the legal transitions only through
    # its first signature in each order. Retain one per distinct profile.
    records = refinement()
    profiles = {tuple(signature(o, p) for o in orders()): p for p in records}
    print("Actual vector pairs before deduplication", len(records))
    subset_test(list(profiles.values()))
    selector()
    triangular()
    earlier_settings()
    unique_rise()
