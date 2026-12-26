"""Exact finite tests of quarter.md. Run with python3 -B -W error."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from random import Random

counts = Counter()
CELLS = range(16)


def check_pairs():
    """Pair positions opposite on a circle with 256 positions."""
    wanted = {i: 3 ** (4 - i.bit_count()) for i in CELLS}
    slots = [i for i in CELLS for _ in range(wanted[i])]
    assert len(slots) == 256 and max(wanted.values()) == 81
    pairs = Counter(zip(slots[:128], slots[128:], strict=True))
    got = Counter()
    for (a, b), w in pairs.items():
        assert a != b
        got[a] += w
        got[b] += w
    assert got == wanted
    counts["pairs used"] = len(pairs)
    for a, b in combinations(CELLS, 2):
        d = a ^ b
        pivot = d & -d
        rows = [bit | (pivot if bit & d else 0)
                for bit in (1, 2, 4, 8) if bit != pivot]
        allowed = {i for i in CELLS
                   if all(((i ^ a) & row).bit_count() % 2 == 0 for row in rows)}
        assert allowed == {a, b}
        counts["pair fibers"] += 1


def cost(cells, weights, brute=False):
    """Least nonnegative coefficient passing all signed tests, and trim check.

    For fixed c and k ignored cells, delete the k heaviest other cells.
    The ratio on a cap interval is constant plus a multiple of 1/t.
    Thus check every positive breakpoint and include zero as a floor.
    """
    atoms = defaultdict(list)
    for c, w in zip(cells, weights, strict=True):
        if w:
            atoms[c].append(w)
    masses = [sum(atoms[i]) for i in CELLS]
    best = Fraction()
    for c in CELLS:
        row = sorted(atoms[c])
        if not row:
            continue
        others = sorted((masses[i] for i in CELLS if i != c), reverse=True)
        h, k = min((Fraction(sum(others[j:]), 3-j), j) for j in range(3))
        assert max(others[k:]) <= h
        neg = Fraction(sum(p*p for p in others[k:]), 3-k)
        if brute:
            # Check the choice of T without relying on the sort.
            pool = [i for i in CELLS if i != c]
            b = sum(others)
            assert h == min(Fraction(b - sum(masses[i] for i in T), 3-k)
                            for k in range(3) for T in combinations(pool, k))
            counts["exhaustive T choices"] += 121
        low = 0
        for j, t in enumerate(row):
            if j == 0 or row[j-1] != t:
                a = low + (len(row)-j)*t
                if a > h:
                    assert (a-h)**2 <= a*a-neg
                    best = max(best, (a-h)/t)
                counts["cap breakpoints"] += 1
            low += t

    # Greedy balance by cell mass, then by fractional atom count.
    left = set(CELLS)
    while True:
        u = Fraction(sum(masses[i] for i in left), 4-(len(CELLS)-len(left)))
        i = max(left, key=masses.__getitem__)
        if masses[i] <= u:
            break
        left.remove(i)
        assert len(left) >= 13
    assert sum(min(p, u) for p in masses) == 4*u
    removed = set(CELLS) - left
    for i in removed:
        delta = masses[i] - u
        assert delta > 0
        used = Fraction()
        for t in sorted(atoms[i], reverse=True):
            taken = min(delta, t)
            used += Fraction(taken, t)
            delta -= taken
            if not delta:
                break
        assert delta == 0 and used <= best
        assert sum(min(t, w) for w in atoms[i])-u == used*t
        counts["trimmed cells"] += 1
        counts["fractional last atoms"] += int(used.denominator > 1)
    counts["cost calls"] += 1
    return best


def masks_for(sizes):
    start = 0
    for n in sizes:
        yield ((1 << n) - 1) << start
        start += n


def sample_scores(sizes, rng):
    n = sum(sizes)
    words = range(1 << n)
    yield [0] * len(words)
    yield [-7 * sum(((x & m).bit_count()-s//2)**2
                    for s, m in zip(sizes, masks_for(sizes), strict=True))
           for x in words]
    for _ in range(2):
        fields = [rng.randrange(-4, 5) for _ in range(n)]
        edges = [(i, j, rng.choice((-3, -2, -1, 1, 2, 3)))
                 for i, j in combinations(range(n), 2)]
        yield [sum(b for i, b in enumerate(fields) if (x >> i) & 1)
               + sum(w for i, j, w in edges if (x >> i) & (x >> j) & 1)
               for x in words]


def central(sizes):
    return prod(comb(s, s//2) for s in sizes)


def h2(n):
    return max(1, n-1)


def test_law(sizes, scores):
    n = sum(sizes)
    masks = tuple(masks_for(sizes))
    words = range(1 << n)
    offset = min(scores)
    f = [1 << (s-offset) for s in scores]
    cells = [sum((((x & m).bit_count() & 1) << i) for i, m in enumerate(masks))
             for x in words]
    r = cost(cells, f, brute=True)
    assert r*r <= central(sizes)**2 * h2(n)
    paid = Fraction()
    cut_count = 0
    for d in words:
        if cells[d]:
            continue
        e = (1 << n)-1-d
        a = tuple((m & d).bit_count() for m in masks)
        b = tuple((m & e).bit_count() for m in masks)
        cut_count += central(a)*central(b)
        if n >= 5:
            assert 4*h2(sum(a))*h2(sum(b)) <= h2(n)**2
        pair = [f[x]*f[x ^ d] for x in words]
        assert all(pair[x]*pair[0] == pair[x & d]*pair[x & e] for x in words)
        assert all(cells[x ^ d] == cells[x] == cells[x & d] ^ cells[x & e]
                   for x in words)
        # Costs are scale invariant. The outer product equals pair * pair[0].
        def side_cost(mask, lengths):
            xs = [x for x in words if x & mask == x]
            v = cost([cells[x] for x in xs], [pair[x] for x in xs])
            assert v*v <= central(lengths)**2 * h2(sum(lengths))
            return v

        lhs = cost(cells, pair)
        assert lhs <= 2*side_cost(d, a)*side_cost(e, b)
        paid += lhs
        counts["even cuts"] += 1
    assert r*r <= paid
    assert cut_count == central(sizes)**2
    counts["laws"] += 1


def test_products():
    """Include weights with zero cells, three matches and a sharp factor two."""
    p = (0, 3)
    assert cost(p, (1, 1)) == 1
    assert cost([x ^ y for x in p for y in p], [1]*4) == 2
    for p in combinations(range(4), 3):
        for a in product((1, 3, 8), repeat=3):
            for b in product((1, 5), repeat=3):
                q = [x ^ 13 for x in p]
                cells = [x ^ y for x in p for y in q]
                assert len(set(cells)-{13}) == 3
                w = [x*y for x in a for y in b]
                assert cost(cells, w) <= 2*cost(p, a)*cost(q, b)
                counts["three-match products"] += 1


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    rng = Random(25681)
    check_pairs()
    test_products()
    cases = list(product(range(3), repeat=4))
    cases += [(3, 3, 2, 2), (3, 3, 3, 0), (5, 0, 0, 0), (4, 1, 2, 0),
              (3, 0, 0, 0), (4, 0, 0, 0), (6, 2, 0, 1)]
    for sizes in cases:
        for scores in sample_scores(sizes, rng):
            test_law(sizes, scores)
    for key in sorted(counts):
        print(f"{key} = {counts[key]}")


if __name__ == "__main__":
    main()
