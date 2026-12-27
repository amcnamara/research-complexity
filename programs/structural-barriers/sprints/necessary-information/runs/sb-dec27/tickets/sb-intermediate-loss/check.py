"""Exact controls for proof.md. Run python3 -B check.py. No third-party imports."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial, prod


def small_lift():
    """Two copies per vertex of the radius-one, two-dimensional cube.

    For each base edge in lexicographic order the next bit chooses either
    the identity or the transposition of the two copies. Use the first
    lift with no repeated pair.
    """
    base = [[v for v in range(4) if (v ^ c).bit_count() <= 1] for c in range(4)]
    for mask in range(1 << 12):
        slots = [{2*v + (a ^ ((mask >> (3*c + i)) & 1)) for i, v in enumerate(ball)}
                 for c, ball in enumerate(base) for a in range(2)]
        if all(len(s & t) <= 1 for s, t in combinations(slots, 2)):
            assert mask == 154
            assert all(len(s) == 3 for s in slots)
            assert Counter(u for s in slots for u in s) == {u: 3 for u in range(8)}
            return slots
    raise AssertionError("no linear lift")


def degrees(slots, js):
    return [sum(u in slots[j] for j in js) for u in range(len(slots))]


def neighborhoods(slots):
    """Check (5) including all cases with nonzero exceptional degree."""
    h = len(slots)
    misses = [max(sum(s.isdisjoint(a) for s in slots) for a in combinations(range(h), k))
              for k in range(h+1)]
    assert misses == [8, 5, 3, 2, 1, 1, 0, 0, 0]
    checks = tight = positive = 0
    for size in range(h+1):
        for js in combinations(range(h), size):
            d = degrees(slots, js)
            assert sum(d) == 3*size
            for k in range(1, h):
                rare = [t for t in d if size > misses[k] + k*t]
                assert len(rare) < k
                tight += len(rare) == k-1 and k > 1
                positive += any(rare)
                checks += 1
    assert tight > 0 and positive > 0
    print("M_k for 1..8:", misses[1:])
    print("row tests, tight for k>1, positive exceptional degree:", checks, tight, positive)
    return misses


def joint(slots, misses):
    """All permutations, one pair of tables, no supplier information.

    Send bits 5,6,7 and use a common reader on the omitted indices.
    On the first omitted entry in slot order answer 0, on the rest 1.
    The tables 00000000 and 11111000 in increasing index order pass
    together with one mistake each precisely for at most two omissions.
    """
    h, L, k, b = 8, 5, 2, 1
    M = misses[k]
    assert L > 2*b*k
    refined = defaultdict(list)
    coarse = defaultdict(list)
    hist = Counter()
    for pos in permutations(range(h)):  # inverse position of each index
        disputed_rows = set(pos[:L])
        hit = [len(s & disputed_rows) for s in slots]
        g = tuple(j for j, t in enumerate(hit) if max(max(t-1, 0), int(t > 0)) <= b)
        assert all((j in g) == (t <= 2*b) for j, t in enumerate(hit))
        d = degrees(slots, g)
        total = sum(d[pos[i]] for i in range(L))
        assert total == sum(hit[j] for j in g) <= 2*b*len(g)
        # J_i = g for each of the five omitted positions, empty otherwise.
        tags = tuple(i for i in range(L) if len(g) > M + k*d[pos[i]])
        assert (L-2*b*k)*len(g) <= h*M + h*len(tags)
        if tags:
            assert len(tags) == 1 and d[pos[tags[0]]] == 1
        hist[len(g), len(tags)] += 1
        coarse[g].append(pos)
        refined[g, tags].append(pos)
    assert hist == {(6, 1): 24*factorial(5)*factorial(3),
                    (7, 0): 32*factorial(5)*factorial(3)}
    # Quantify the failure of treating a small positive degree as avoidance.
    violations = 0
    for g, cell in coarse.items():
        for i in range(L):
            supp = {pos[i] for pos in cell}
            if len(supp) >= k and len(g) > M:
                assert any(supp & slots[j] for j in g)
                violations += 1
    assert violations > 0
    sizes = []
    marked = 0
    for (g, tags), cell in refined.items():
        sizes.append(len(cell))
        marked += len(cell)*len(tags)
        supp = list(map(set, zip(*cell)))
        assert all(len(supp[i]) < k for i in tags)
        assert len(cell) <= prod(map(len, supp)) <= k**len(tags)*h**(h-len(tags))
    n = factorial(h)
    assert sum(sizes) == n and len(sizes) <= 8**h
    # Exponentiate (7) before applying the factorial estimate. Here k divides h.
    assert (h//k)**marked * n**n <= (h**h * len(sizes))**n
    print("words by (flags, marks):", dict(sorted(hist.items())))
    print("coarse labels, false avoidance tests, refined labels:", len(coarse),
          violations, len(refined))

def local_pruning():
    """How many of L disputes can a common group keep?

    On the chosen supplier cell the slot uses exactly 2b disagreements.
    Every 2b-subset has the same number of extensions to permutations.
    """
    for r in range(6):
        keep = sum(set(p).isdisjoint(range(r)) for p in combinations(range(5), 2))
        assert keep == comb(5-r, 2)
        assert (2*keep >= comb(5, 2)) == (r <= 1)
    h = 256**8
    D = 163
    L = h//2
    for b in (1, 4, 10):
        assert 2*b <= D <= h-L and 2*b <= L
        total = comb(L, 2*b)
        lo, hi = 0, L
        while lo+1 < hi:
            r = (lo+hi)//2
            if 2*comb(L-r, 2*b) >= total:
                lo = r
            else:
                hi = r
        assert 2*comb(L-lo, 2*b) >= total > 2*comb(L-hi, 2*b)
        assert L//(4*b) <= lo and 2*b*lo*10 < 7*L
        print(f"m=2, b={b}: largest common avoided group keeping half {lo}/{L}")


def actual_core():
    """Exact counts for m=2 with every matching and every allowed switch.

    A lifted slot uses one row at every neighboring base vertex, and the
    transpose has the same property. Count by base vertex, then scale by N.
    """
    m = 2
    n = 2**(m**3)
    h = n**8
    N, t = n**7-2*n**2, 2*n**3
    assert n*N + t == h
    base = [{v for v in range(n) if (v ^ c).bit_count() <= m*m} for c in range(n)]
    D = len(base[0])
    assert D == 163 and all(len(s) == D for s in base)
    # Number the rows by their indices and use the identity word. The
    # two tables differ on all copies of vertices with low three bits 111.
    delta = {v for v in range(n) if v & 7 == 7}
    hit = [len(s & delta) for s in base]
    assert Counter(hit) == {6: 32, 16: 96, 26: 96, 31: 32}
    # Send the complement. Guess half the omitted answers as 1 in row
    # order, rounded down. All remainder slots see no omitted indices.
    assert h - len(delta)*N == h - (h-t)//8
    counts = {}
    for b in (0, 1, m*m, D//16):
        g = [c for c, a in enumerate(hit) if (a+1)//2 <= b]
        d = degrees(base, g)
        mult = {d[u] for u in delta}
        assert len(mult) == 1
        total = sum(d[u] for u in delta)*N
        assert total == sum(hit[c] for c in g)*N <= 2*b*(len(g)*N+t)
        counts[b] = (len(g), mult.pop())
    assert counts == {0: (0, 0), 1: (0, 0), 4: (32, 6), 10: (128, 54)}
    print("m=2 allowance -> (flagged core centers, degree of a disputed row):", counts)
    # The one-coordinate cut is very far from averaging over all slots.
    assert Counter(degrees(base, [c for c in range(n) if c % 2 == 0])) == {64: 128, 99: 128}
    for m in range(2, 11):
        d, r = m**3, m**2
        D = sum(comb(d, a) for a in range(r+1))
        cross = sum(comb(d-1, a) for a in range(r))
        assert d*cross == sum(a*comb(d, a) for a in range(r+1))
        assert m*cross <= D
        if m >= 5:
            assert F(1, 2) - F(cross, D) > F(1, 4)


def scales():
    """One large parameter, with exact upper bounds throughout.

    Use m=2^20, n=2^(m^3), cap n and any h >= n^8.
    Choose k=ceil(h/2^m) in (1). Set a=0.7 > ln 2 > 1/2.
    """
    m = 2**20
    b = m**2
    a = F(7, 10)
    assert sum(a**i/factorial(i) for i in range(5)) > 2
    # z0 bounds 1/n and 1/h. Also 2^-m <= z0^2, k/h <= 2^(1-m).
    z0 = F(1, 2**64)
    assert m**3 > m >= 128
    # The old term 2h beta/k_old is at least 8b/(m-1).
    assert F(8*b, m-1) > 1
    # ln(h/k) >= (m-1)ln 2 means the weakened miss fraction is >= 1/2.
    # Keep M_0 in the exponent instead. ln(gamma k/h) >= m-1-m ln 2.
    repairs = 4*z0**4 + 3*z0**5
    miss = repairs + (2*a + a*z0)/(m-1-m*a)
    assert miss < F(5, 10**6)
    beta = miss + 2*(1+3*a)/(m-1)
    z = 4*b*z0**2 + F(9, 2)*beta
    assert z < F(1, 16384)
    # H_2(2^-14) <= (14+2)/2^14 and log_2(9/2) < 3.
    rate = 1 - F(16, 16384) - 3*z0
    assert rate > F(999, 1000)
    print("m=2^20, b=m^2: M/h < 0.000005, z < 1/16384, q/h > 0.999")


if __name__ == "__main__":
    slots = small_lift()
    joint(slots, neighborhoods(slots))
    local_pruning()
    actual_core()
    scales()
