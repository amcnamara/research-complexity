"""Check header arithmetic, both ceilings, and the copy implication."""
from itertools import combinations, product
from audit import H, length
from decode import bound


def arithmetic():
    cases = last = 0
    for d in list(range(100)) + [1000, 10**4, 10**6, 10**12]:
        P = d+11
        W = 33
        while 2**W < (64*P)**6:
            W += 2
        T = 2**W
        base = 3*T//8+d
        M = length(base, base, 0)
        assert M > last and T <= M <= 8*T*W
        last = M
        D = (M+2)**3
        r = D.bit_length()
        l = 1+bound(base, base+2*P, D)
        assert 3*W <= r <= 5*W
        assert P*l <= 500*P*(P+W)*W <= T//64
        modulus = 2*W+2
        inverse = pow(W+2, -1, modulus)
        for a, k, shift in product(sorted({2, P, P//2}), range(0, P+1, max(1, P//60)),
                                    range((P+1).bit_length())):
            s = (1 << shift)-1
            assert 0 <= s <= P
            f = (k+s-a-1+shift*inverse) % modulus
            delta = k+s-a-1-f
            offset, rem = divmod(-((W+2)*delta+shift), modulus)
            assert rem == 0 and f < r
            n, q = base+offset, base+offset+delta
            g = q-s
            assert max(abs(x-3*T//8) for x in (n, q, g)) <= 6*P+4*W+6 <= T//64
            assert (n+1+q).bit_length() == W and H(g) == H(base) == H(q) == H(n)
            assert length(n, g, s) == M and H(q//2) >= H(g)-2
            if s:
                assert length(n, g+1, s-1) < M
            assert length(n, q+1, 0) > M
            b = n-a-r
            assert b >= 2+l*P and l > bound(n, q, D)
            assert g == k+b+r-f-1 and q == g+s
            for t in (1, 2, P//2, P):
                if t.bit_length() > a:
                    continue
                v = D//(t << f)
                J = (v-(v % 2 == 0)) << f
                assert t*J <= D < (t+1)*J
                cases += 1
    print("common length rows", cases)


def ceilings():
    count = 0
    for n in range(1, 30):
        # Compute all unrestricted prefix and total maxima, grouping
        # alternate splits even if the address or any header changes.
        maxima = {}
        for q in range(128):
            for g in range(q+1):
                M = length(n, g, q-g)
                old_g, old_q = maxima.get(M, (0, 0))
                maxima[M] = max(old_g, g), max(old_q, q)
        for g in range(2, 70):
            for s in (0, 1, 3, 7, 15, 31):
                if H(g+s) == H(g):
                    assert maxima[length(n, g, s)] == (g, g+s)
                    count += 1
    print("all toy alternate splits", count)


def slices():
    count = mixed = 0
    # Three copies, one retained padding bit and two data bits.
    # Add at most two exceptions anywhere. Try both forced polarities.
    points = set(product(range(3), range(2), range(4)))
    for Z in ({0, 1}, {1, 2, 3}):
        base = {(e, 1, x) for e in range(3) for x in Z}
        for U in ({min(Z)}, Z):
            for c in (0, 1):
                if U == Z and not c:
                    continue
                plus = min(U)
                minus = min(set(range(4))-Z)
                probes = {(e, p, x) for e in range(3) for p, x in [(0, plus), (1, minus)]}
                for t in range(3):
                    for extra in combinations(sorted(points-base-probes), t):
                        bad = base | set(extra)
                        for signs in product((0, 1), repeat=t):
                            C = {w: c ^ int(w in base and w[2] in U) for w in points}
                            C.update(zip(extra, signs))
                            assert len(bad) < 3*(len(Z)+1)
                            assert any(all(((e, p, x) in bad) == (p and x in Z) and
                                           C[e, p, x] == (c ^ (p and x in U))
                                           for p, x in product(range(2), range(4)))
                                       for e in range(3))
                            count += 1
                            for change in sorted(points-bad-probes):
                                C[change] ^= 1
                                if U != Z:
                                    for e in range(3):
                                        assert {C[e, 1, x] ^ ((e, 1, x) not in bad)
                                                for x in Z} == {0, 1}
                                        for h in (C, {w: int(w not in bad) for w in points}):
                                            assert h[e, 1, plus] != h[e, 0, plus]
                                            assert h[e, 1, plus] != h[e, 1, minus]
                                C[change] ^= 1
                                mixed += 1
    print("copy checks", count, "mixed edits", mixed)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    arithmetic()
    ceilings()
    slices()
