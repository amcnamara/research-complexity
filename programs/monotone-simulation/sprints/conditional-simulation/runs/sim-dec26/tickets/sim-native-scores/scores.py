"""Finite checks for the simultaneous score. Standard library only."""
from collections import Counter
from itertools import permutations, product
from math import comb


def empty_bound(pi):
    """Smallest R with h |A| |Q| <= R on avoided rectangles."""
    b, s = len(pi[0]), len(pi)
    bound = 0
    h = 1
    while h < s:
        for mask in range(1, 1 << b):
            rows = [i for i in range(b) if mask >> i & 1]
            cols = {row[i] for row in pi[-h:] for i in rows}
            bound = max(bound, h * len(rows) * (b - len(cols)))
        h *= 2
    return bound


def band_count(pi, tight, bound, stats):
    """Use indices rather than absolute counts. A missing tight index is -1."""
    s = len(pi)
    h = 1
    while h < s:
        A = [p for p, j in enumerate(tight) if j >= 0 and h < s-j <= 2*h]
        m = len(A)
        if m:
            stats["bands"] += 1
            freq = Counter(pi[tight[p]][p] for p in A)
            assert all(row[p] not in freq for row in pi[-h:] for p in A)
            assert h*m*len(freq) <= bound
            pairs = [(p, u) for p in A for u in A
                     if p != u and pi[tight[p]][p] == pi[tight[u]][u]]
            assert all(tight[p] != tight[u] for p, u in pairs)
            total = sum(f*(f-1) for f in freq.values())
            assert total == len(pairs)
            stats["pairs"] += total
            if h*m*m >= 2*bound:
                stats["dense"] += 1
                assert h*m**3 <= 2*bound*total
        h *= 2


def schedules(b, s):
    """First permutation normalized by renaming columns. Repetitions allowed."""
    stats = Counter()
    perms = list(permutations(range(b)))
    for rest in product(perms, repeat=s-1):
        pi = (perms[0],) + rest
        R = empty_bound(pi)
        stats["schedules"] += 1
        inverse = [tuple(row.index(q) for q in range(b)) for row in pi]
        assert R == empty_bound(inverse)
        patterns = set()
        # Every right count category. A left block can be tight just at
        # its highest forced index or can lie higher. Include every subset.
        for right in product(range(-1, s), repeat=b):
            forced = [max((j for j, row in enumerate(pi) if right[row[p]] < j),
                          default=-1) for p in range(b)]
            for tight in product(*[(-1, f) if f >= 0 else (-1,) for f in forced]):
                patterns.add(tight)
        stats["lists"] += len(patterns)
        for tight in patterns:
            band_count(pi, tight, R, stats)
        # Full deficient-set law at rate 1/s, weighted by s**b.
        mass, active = 0, 0
        hit = Counter()
        for mask in range(1 << b):
            prob = (s-1)**(b-mask.bit_count())
            mass += prob
            for p in range(b):
                j = max((j for j, row in enumerate(pi) if mask >> row[p] & 1),
                        default=-1)
                assert all(j >= l or not (mask >> row[p] & 1)
                           for l, row in enumerate(pi))
                if j >= 0:
                    active += prob
                    hit[p, j] += prob
        assert mass == s**b and max(hit.values()) * s <= mass
        assert active == sum(mass-(s-1)**d*s**(b-d)
                             for d in (len({row[p] for row in pi}) for p in range(b)))
    return dict(sorted(stats.items()))


def count(n, lo, hi):
    return sum(comb(n, j) for j in range(max(0, lo), min(n, hi)+1))


def patterns(s):
    """Exact rational pattern inequalities for ordinary and deficient blocks."""
    b, m = 4*s*s, 2*s*s
    top = m-3*s-1
    prior = count(b, 0, top)
    center = count(b, m-s, m+s)
    atom = comb(b, m)
    cases = 0
    for length in range(b+1):
        n = b-length
        for ones in range(length+1):
            kinds = count(n, m-s-ones, m+s-ones)
            assert (kinds << length)*(n+1) <= center*(b+1)
            low = count(n, 0, top-ones)
            assert (low << length) <= prior + length*atom
            cases += 1
    return cases


def windows():
    """Direct marked-bit law after fixes. Check means, variances and tails."""
    cases = 0
    for b in (6, 10, 16, 20):
        for n in range(1, b+1):
            for ones in range(n+1):
                for z in range(b-n+1):
                    rank = z+ones
                    for a in (1, 3, b):  # t = 1/a, flip probability 1/(2a)
                        den = 2*a
                        poly = [1]
                        for i in range(n):
                            d, u = (1, den-1) if i < ones else (den-1, 1)
                            poly = [d*y+u*x for y, x in zip(poly+[0], [0]+poly)]
                        mean = (den-2)*rank + 2*z + n
                        centered = [(den*(i+z)-mean, coeff)
                                    for i, coeff in enumerate(poly)]
                        assert sum(poly) == den**n
                        assert sum(y*f for y, f in centered) == 0
                        assert sum(y*y*f for y, f in centered) == n*(den-1)*den**n
                        bad = sum(f for y, f in centered if y*y > 8*b*den)
                        assert 8*bad <= den**n
                        cases += 1
    return cases


if __name__ == "__main__":
    for dims in [(3, 4), (3, 5), (4, 3)]:
        print(dims, schedules(*dims))
    print("pattern bounds", sum(patterns(s) for s in range(2, 7)))
    print("noisy windows", windows())
