"""Controls for correlated block products. Only the explicit tests are evaluated."""
from itertools import product
from math import isqrt
from panels import dot


def products():
    blocks = 4
    ordinary = 3
    positive = zero = bad = 0
    for subset in range(1 << (blocks*ordinary)):
        mask = (1 << ordinary) - 1
        for u, v in product(range(2), repeat=2):
            parity = overlap = 0
            wrong_parity = 0
            for l in range(blocks):
                s = (subset >> (ordinary*l)) & mask
                x, y = [mask, s], [mask, mask ^ s]
                want = int(u*v == 0)
                a = x[u] | (1 << (ordinary+u))
                p = [int(l == 0 and i*v == 0) for i in range(2)]
                b = y[v] | sum((p[i] ^ dot(x[i], y[v])) << (ordinary+i)
                                for i in range(2))
                parity ^= dot(a, b)
                overlap |= int(bool(a & b))
                assert parity == overlap == want
                positive += want
                zero += 1-want
                # Resetting the target in every block fails on even prefixes.
                wrong_parity ^= want
                bad += (wrong_parity != want)
    assert bad
    print("high prefixes", positive, zero, "wrong repeated targets", bad)


def lists():
    count = adjacent = 0
    for g, k, a in ((16, 4, 1), (16, 4, 16), (32, 8, 32)):
        d = 2*k+7
        t = 7
        steps = 1+a*(2*g+1)
        boundary = [j*steps for j in range(t+1)]
        last = boundary[-1]
        # 0 is the first blank. Positions after the terminal blank are buffer.
        early = {0, *range(1, k+1)}
        late = set(range(last, last+g+1))
        base = set(range(1, last+g+1))
        copies = [base - set(boundary[c::2]) for c in range(2)]
        for x, y in zip(boundary, boundary[1:]):
            assert all(not ({x, y} <= use) for use in [early, late, *copies])
            adjacent += 1
        for start in range(1, last+1):
            for length in range(1, k+2):
                need = set(range(start, start+length))
                assert any(need <= use for use in copies)
                assert len({pos % d for pos in need}) == length
                count += 1
    print("covered intervals", count, "disjoint neighboring lists", adjacent)


def size():
    # Exact floor arithmetic at delta=1/2, including the repeated blocks.
    checks = 0
    for ell in (64, 128, 256, 512, 1024):
        P = 1 << ell
        M = 16*P
        for g in (16, isqrt(ell)*2, ell):
            f = isqrt(40*(ell+6)-1)+1
            for k in {4, 4*(min(g-1, (f-1)//2)//4)}:
                for a in {1, g}:
                    h = isqrt(2*M)//a
                    t = P//(1000*k*a*h)
                    B, b = t*h, t*(h-2)
                    r, s = P//(1000*k*a), P//(1000*k)
                    p = (1+k)*B+(1+k//2)*s+(k//2)*r+k
                    length = t*(1+a*h)
                    tail = 1+g+a*r
                    K = M-g-(p+1+length+tail)
                    filler = 2*M-K-(g+2*p+1+length+tail+1)
                    m = M+2*g
                    assert h >= 3 and t >= 2 and k < g and 2*k+1 <= f
                    assert 3*K >= 2*M and 100*(m-K) < P
                    assert 2*(m-K-filler) <= -M
                    assert 8*(1000*k)**3*a*a*r*s*b >= P**3
                    checks += 1
    print("room and AND counts", checks)


if __name__ == "__main__":
    products()
    lists()
    size()
