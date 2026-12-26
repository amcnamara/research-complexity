"""Finite checks of both weights, diffuse images, and variation charges."""
from itertools import combinations
from math import comb
from random import Random


def samples():
    # Conditional probability bound for a clique meeting the spare vertices.
    # Treat even the nonedges of the core as present for this safety check.
    V, b = 7, 3
    k = (V+1)//2
    h = k-(b+1)//2
    c = h+b
    edges = list(combinations(range(V), 2))
    data = {e for e in edges if h <= e[0] and e[1] < c}
    fixed = {e for e in edges if e[0] < h and e[1] < c}
    free = [e for e in edges if e[1] >= c]
    J = len(free)
    tests = [(set(combinations(W, 2)), max(W) >= c) for W in combinations(range(V), k)]
    checked = safe = unsafe = 0
    for size in range(7):
        total = comb(J, size)
        risk = 0
        for j in range(1, V-c+1):
            needed = j*(k-j)+comb(j, 2)
            risk += comb(V-c, j)*comb(c, k-j)*comb(J-needed, J-size)
        images = set()
        bad = 0
        for U in combinations(free, size):
            U = set(U)
            if any(out and W <= U | fixed | data for W, out in tests):
                bad += 1
                continue
            for y in range(len(data)+1):
                for T in combinations(data, y):
                    g = frozenset(U | fixed | set(T))
                    assert g not in images
                    images.add(g)
                    assert any(W <= g for W, _ in tests) == (y >= 1)
                    checked += 1
        assert len(images) == (total-bad)*2**len(data)
        assert bad <= risk
        safe += total-bad
        unsafe += bad
    assert safe and unsafe
    print("inner fillers safe,unsafe,all-data cases", safe, unsafe, checked)


def margins():
    count = 0
    for V in range(256, 4097):
        Q = comb(V, 2)
        t = 128*V
        N = comb(t, 2)
        c = t//2 - (V+1)//2
        u = t - c - V
        F = u*(c-1)-c
        B = comb(c, 2)+c*V+c
        assert u >= c and B+F+Q <= N
        for b in (V//128, int(V**0.5)//2):
            f = (V+1)//2 - (b+1)//2
            J = Q - comb(f+b, 2)
            B1 = comb(f, 2) + f*b
            for r in ((Q+2)//3, 2*Q//3):
                for w in ((N+2)//3, 2*N//3):
                    j = w-B-r
                    assert 0 <= j <= F
                    for Z in (0, comb(b, 2)):
                        for offset in (0, comb(b, 2)):
                            C = B1+Z+offset
                            h = r-C
                            for i in (0, comb(b, 2)):
                                assert 16*(h-i) >= J and 3*h <= 2*J
                                assert C+i+h == r+i and B+C+i+h+j == w+i
                                assert C+i+(h-i) == r and B+C+i+(h-i)+j == w
                                count += 1
    print("endpoint checks over both pads", count)


def transport():
    # Arbitrary selectors may depend on both counts, but no fresh rows are
    # chosen while the inner filler count runs through a fixed outer setting.
    rng = Random(50013)
    J, F = 24, 21
    cases = strict = 0
    for C in range(4, 10):
        for i in range(6):
            for a in range(6):
                for _ in range(20):
                    ref = got = charge = 0
                    seen = set()
                    for j in range(F+1):
                        y, z = [[rng.randrange(10) for k in range(J+1)] for _ in range(2)]
                        charge += i*sum(abs(t-u) for t, u in zip(y, y[1:]))
                        charge += a*sum(abs(t-u) for t, u in zip(z, z[1:]))
                        for h in range(J+1):
                            r = C+h
                            w = r+j
                            if 15 <= r <= 25 and 27 <= w <= 35:
                                assert (r, w) not in seen
                                seen.add((r, w))
                                if rng.randrange(2):
                                    ref += y[h-i]-z[h-a]
                                    got += y[h]-z[h]
                    assert len(seen) == 99 and abs(got-ref) <= charge
                    strict += got <= 0 < ref
                    cases += 1
    assert strict
    print("two-count sums, positive reference lost", cases, strict)


if __name__ == "__main__":
    samples()
    margins()
    transport()
