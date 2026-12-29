"""Finite arithmetic, map and transfer checks on toy inputs. No search for circuits."""
from itertools import combinations, product


def H(v):
    return 2*(v+1).bit_length()+1


def length(n, g, s):
    w = (n+1+g+s).bit_length()
    return H(n)+H(g)+H(s)+(g+s)*(4+2*w)+(2*n+2)*w


def arithmetic():
    last = instances = 0
    for d in list(range(90)) + [1000, 10**4, 10**6]:
        p = d+11
        W = 32
        while 2**W < (64*p)**6:
            W += 2
        B = 2**W
        start, s = 3*B//8+d, B//16-1
        M = length(start, start, s)
        assert M > last and B <= M <= 8*B*W
        last = M
        D = (M+2)**3
        r = D.bit_length()
        assert 3*W <= r <= 5*W and s >= (p+1)*r+2
        for a, k, t in product(sorted({2, p, p//2}), range(0, p+1, max(1, p//100)),
                               [1, 2, 3, p//2, p]):
            if t.bit_length() > a:
                continue
            j, f = divmod(k-a, W+1)
            n = start - j*((W+2)//2)
            g = start + j*(W//2)
            b = n-a-r
            assert b >= 2 and f < r and k+b+r-f == g
            assert (n+1+g+s).bit_length() == W
            assert length(n, g, s) == M
            assert H(g+s) == H(g) and H(s-1) < H(s)
            assert length(n, g+1, s-1) < M < length(n, g+s+1, 0)
            u = D//(t << f)
            L = u if u % 2 else u-1
            J = L << f
            assert t*J <= D < (t+1)*J
            assert p+1 <= J < 1 << r
            instances += 1
    print("arithmetic", instances, "first/last d", 0, d)


def splits():
    total = 0
    for n in range(1, 30):
        # Direct scan across all header changes on both sides of the total.
        for s in (1, 3, 7, 15):
            for g in range(s, 62):
                if H(g+s) != H(g):
                    continue
                M = length(n, g, s)
                for gg in range(g+1, g+s+2):
                    for ss in range(s+1):
                        assert length(n, gg, ss) != M
                        total += 1
    print("larger prefix checks", total)


def copies():
    count = 0
    for r in range(1, 10):
        for J in range(1, 1 << r):
            low = J & -J
            f = low.bit_length()-1
            L = J >> f
            assert L % 2
            for e in range(1 << r):
                value = not (e >> f & 1)
                for bit in range(f+1, r):
                    neg = not (e >> bit & 1)
                    value = (neg or value) if J >> bit & 1 else (neg and value)
                assert value == (e < J)
            for bit in range(r):
                if bit < f:
                    assert all((e < J) == ((e ^ (1 << bit)) < J) for e in range(1 << r))
                else:
                    if J >> bit & 1:
                        a, b = J ^ (1 << bit), J
                    else:
                        a = (L-1) << f
                        b = a | (1 << bit)
                    assert a < J <= b and a ^ b == 1 << bit
            count += 1
    print("comparison thresholds", count)


def ordinary():
    cases = 0
    for m in range(1, 9):
        for data in product([False, True], repeat=m):
            def R(w):
                u, v, x = w
                return (u, v) != (1, 0) or data[x]

            def S(w):
                return 1, R(w), w[-1]

            def P(w):
                return w[0], 0, w[-1]

            zero = (0, 0, 0)
            assert P(zero) == zero != S(zero)
            for w in product(range(2), range(2), range(m)):
                actual = P(S(w)) != w or (w != zero and S(P(w)) != w)
                assert actual == R(w)
                cases += 1
    print("map recompositions", cases)


def clean():
    count = 0
    for size, copies in product(range(2, 5), range(1, 5)):
        for t in range(1, size):
            fixed = set(product(range(copies), range(t)))
            spare = sorted(set(product(range(copies), range(size))) - fixed)
            assert len(fixed) == t*copies
            for more in range(copies):
                for extra in combinations(spare, more):
                    invalid = fixed | set(extra)
                    assert any(all(((i,x) in invalid) == (x < t) for x in range(size))
                               for i in range(copies))
                    count += 1
            # The very next possible count can contaminate every copy.
            extra = {(i,t) for i in range(copies)}
            assert all((i,t) in fixed | extra for i in range(copies))
    print("sparse enlargements", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    arithmetic()
    splits()
    copies()
    ordinary()
    clean()
