"""Exact small sampling laws for ports.md and the conditioning step in menu.md."""
from fractions import Fraction
from itertools import product
from math import comb


def sampling():
    q = 11
    letters = range(q)
    pairs = [(x, y) for x, y in product(letters, repeat=2) if x != y]
    options = [tuple(x for x in letters if x != y) for y in letters]
    vectors = list(product(letters, repeat=2))
    ordered = [(x, y) for x, y in product(vectors, repeat=2)
               if x[0] != y[0] and x[1] != y[1]]
    assert len(ordered) == len(pairs)**2

    # The resampling kernel has (q-1)^2 equiprobable completions per seed.
    # Compute failures by a shared-part partition instead of repeating each draw.
    def expansions(x, y, subset):
        return product(*[(y[i],) if subset & (1 << i) else options[x[i]]
                         for i in range(2)])

    def calc(lows, highs, width, lam):
        gamma = Fraction(sum(x in lows and y not in highs for x, y in ordered),
                         len(ordered))
        if lam == 0:
            assert gamma == 0
        terms = [s for s in range(4) if s.bit_count() <= width]
        upper = 2*q**width*lam
        masks = {}
        for a, b in ordered:
            present = []
            for s in terms:
                misses = sum(c not in highs for c in expansions(a, b, s))
                total = (q-1)**(2-s.bit_count())
                if misses*upper.denominator <= total*upper.numerator:
                    present.append(s)
            masks[a, b] = [any(s & t == s for s in present) for t in range(4)]
            assert all(not masks[a, b][t] or masks[a, b][t | i]
                       for t in range(4) for i in (1, 2))
        bound = (gamma/lam if lam else 0) + Fraction(4, q)**width + len(terms)*upper
        worst = Fraction()
        counts = []
        for t in range(4):
            def key(a, b):
                return tuple(b[i] if t & (1 << i) else a[i] for i in range(2))

            stats = {x: [0, 0, 0] for x in vectors}
            for x, y in ordered:
                cell = stats[key(x, y)]
                cell[0] += int(x in lows)
                cell[1] += int(y not in highs)
                cell[2] += 1
            assert all(m == (q-1)**2 for _, _, m in stats.values())
            lo = hi = 0
            for a, b in ordered:
                if masks[a, b][t]:
                    hi += stats[key(a, b)][1]
                else:
                    lo += stats[key(a, b)][0]
            probability = Fraction(lo+hi, len(ordered)*(q-1)**2)
            assert probability <= bound
            if gamma == 0:
                assert hi == 0
            worst = max(worst, probability)
            counts.append((lo, hi))
        return gamma, worst, counts

    lows = {(0, 0)}
    highs = {y for y in vectors if y[0] and y[1]}
    exact = calc(lows, highs, 1, 0)
    full = calc(lows, highs, 2, 0)
    fault = calc(lows, highs-{(1, 1)}, 1, Fraction(1, 512))
    assert exact[1] > 0 and full[1] == 0
    assert fault[0] == Fraction(1, len(ordered)) and fault[1] > 0
    assert any(hi for _, hi in fault[2])
    print("ordered seeds", len(ordered), "pairs of completions per outer word",
          len(ordered)*(q-1)**2, "maximum errors", exact[1], full[1], fault[1])
    print("planted order error", fault[0], "failure counts", fault[2])


def density():
    q = 11
    grid = list(product(range(q), repeat=2))

    def group(a):
        return int(a > 0) + int(a > 2)

    parts = fixed = 0
    for mask, width in product(range(512), (1, 2)):
        pool = {x for x in grid if mask & (1 << (3*group(x[0])+group(x[1])))}
        while len(pool)*q**width > 4**width*q**2:
            free = {0, 1}
            part = pool.copy()
            while free:
                size, i, a = max((sum(x[i] == a for x in part), i, a)
                                 for i in free for a in range(q))
                if 4*size <= len(part):
                    break
                part = {x for x in part if x[i] == a}
                free.remove(i)
            assert len(part) and 2-len(free) <= width
            for y in grid:
                assert 2*sum(all(x[i] != y[i] for i in free) for x in part) >= len(part)
            pool -= part
            parts += 1
            fixed += len(free) != 2
    assert fixed
    print("density partitions", 1024, "retained pieces", parts,
          "pieces with fixed letters", fixed)


def conditioning():
    # All events on the 6 ordered pairs, with each letter used as common part.
    space = [(i, j) for i, j in product(range(3), repeat=2) if i != j]
    count = gaps = 0
    for fixed in (0, 1):
        fibers = [sum(1 << i for i, pair in enumerate(space) if pair[fixed] == v)
                  for v in range(3)]
        for event, wrong in product(range(64), repeat=2):
            joint = sum((wrong & f).bit_count()*(event & f).bit_count() for f in fibers)
            # Left has denominator 6^2, right has denominator 6*2.
            a = (event & wrong).bit_count()
            assert a*a <= 3*joint
            count += 1
            gaps += 2*a > joint
    assert gaps
    print("conditional second moments", count, "direct-comparison failures", gaps)


def cells():
    tested = 0
    for size in (4, 6, 8):
        for fixed in range(size):
            other = [j for j in range(size) if j != fixed]
            for query in range(1 << size):
                if query.bit_count() >= size//2:
                    hits = sum(not (query & (1 << j)) for j in other)
                else:
                    hits = sum(bool(query & (1 << j)) for j in other)
                assert hits <= size//2
                tested += 1
    for d in range(2, 31):
        q, m = 4*d**6, d**3
        assert m*q == 4*d**9
        for r in (1, d):
            assert 4*d**2*m*r <= q
            for w in (1, 2, 3):
                volume = sum(comb(m*r, i) for i in range(w+1))
                assert volume <= (m*r+1)**w
    print("hidden-cell tests", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    sampling()
    density()
    conditioning()
    cells()
