"""Adverse family for the specified full-catalogue checkpoint schedule."""
from functools import cache


def counts(m, q):
    return (8*m*m-6*m+1-8*m*q+5*q+2*q*q, 8*m-4*q-3)


def records_check():
    # Direct per-row count by assignment of names and truth tables.
    for m in range(4, 12):
        for q in range(1, m):
            seen = [0]*(q+2)
            names = [()] + [(i,) for i in range(m)]
            names.extend((i,j) for i in range(m) for j in range(m) if i != j)
            for g in names:
                for tab in range(1 << (1 << len(g))):
                    hist = []
                    for j in range(q+1):
                        a = 0
                        for i in g:
                            a = 2*a+(i < j)
                        hist.append((tab >> a) & 1)
                    if hist == sorted(hist):
                        seen[hist.count(0)] += 1
            A, B = counts(m,q)
            assert seen == [A]+[B]*q+[A]


def schedule(m, H):
    @cache
    def C(j):
        A, B = counts(m, j-1)
        return pow(A, m-j+1) * pow(B, j-1)

    points = [0,1]
    while True:
        a = points[-1]
        if C(H) << m > C(a):
            return points
        lo, hi = a, H
        while hi-lo > 1:
            j = (hi+lo)//2
            if C(j) << m <= C(a):
                hi = j
            else:
                lo = j
        points.append(hi)


def example(m):
    H = m//4
    points = schedule(m, H)
    J = points[2]
    if J <= 30 or any(k % J in (0,1) for k in points[3:]):
        print("collision or short jump", m, points)
        return
    # Use as many periods as fit in m/4 for small tests. The proof can
    # instead use fewer periods for the same catalogue and first jump.
    steps = H//J
    H = steps*J
    bases = list(range(0, H, J))
    assert 1+H+11*steps <= m
    clock = ((1 << H)-1) << 1

    def T(i):
        return ((1 << min(i, H))-1) << 1

    def S(a):
        # Guarded clock, with the first two positions handled separately.
        return 2 | ((a << 1) & ((a << 2) | 4) & clock)

    def P(a):
        k = (a & clock).bit_length()-1
        assert a & clock == T(max(0,k))  # only these clocks used in the check
        out = (a & clock) >> 1 & clock
        for s, u in enumerate(bases):
            t = H+1+11*s
            for r, offset in enumerate((2,3,J-1,8,16,24)):
                # Singleton j, equivalent on a thermometer to t_j AND NOT t_(j+1).
                out |= int(k == u+offset) << (t+r)
            block = a >> t
            out |= int(bool(block & 6)) << (t+6)
            out |= ((block >> 6 ^ block >> 7) & 1) << (t+7)
            out |= int(bool(block & 24)) << (t+8)
            out |= (block >> 5 & 1) << (t+9)
            out |= int(bool(block >> 8 & 3)) << (t+10)
        return out

    assert P(0) == 0 and P(S(0)) == 0 and S(0) != 0
    # There is exactly one mutual pair per clock step since all head
    # auxiliaries vanish. Check every one and count all sinks.
    edges = {(P(T(i)), T(i)) for i in range(1,H+1)}
    assert len(edges) == H and all(S(a)==b and P(b)==a for a,b in edges)
    sinks = {b for a,b in edges}-{a for a,b in edges}
    assert len(sinks) == 6*steps+1
    for s, u in enumerate(bases):
        assert all(S(T(k)) == T(k+1) for k in range(u,u+J))
        assert P(T(u+1)) == T(u)
        assert P(T(u+2)) != T(u+1)
        for i in points[3:]:
            if u+i <= H:
                a = T(u+i)
                if P(a) == T(u+i-1):
                    for _ in range(i):
                        a = P(a)
                    assert a != T(u)
        assert P(T(H)) != T(H)
        hist = {J:T(u+J)}
        for k in reversed(range(J)):
            hist[k] = P(hist[k+1])
            assert (hist[k] & clock) == T(u+k)
        assert hist[J-1] == T(u+J-1) and hist[0] == T(u)
        y = H+11+11*s
        union = 0
        for k in (5,13,21):
            assert ((hist[k-1] ^ hist[k]) >> y) & 1
            diff = hist[k-2] ^ hist[k-1]
            assert diff and not (diff & union)
            union |= diff
    print("verified", m, "indices", points, "sinks", len(sinks), "forced restarts", steps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    records_check()
    for width in (256,512,1024,2048,4096,8192,16384):
        example(width)
