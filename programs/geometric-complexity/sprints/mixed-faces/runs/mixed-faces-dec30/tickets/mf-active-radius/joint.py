"""Integer replay for joint violations. Only Python's standard library."""
from itertools import product, combinations


def bits(n):
    return list(product(range(2), repeat=n))


def reynolds(m, rows, cols, x, y, g):
    # Return A,B and U+U' as sums over all unused fair bits.
    out = [0]*4
    for (a, b), value in g.items():
        left = {a[i] ^ v for i, v in zip(rows, x)}
        right = {b[i] ^ v for i, v in zip(cols, y)}
        if len(left) == len(right) == 1:
            out[2*left.pop()+right.pop()] += value
    return out[0], out[3], out[1]+out[2]


def difference(m, r, s):
    words = bits(m)
    g = {(x, y): (31*x.count(1) + 5*y.count(1)
                  + 13*sum(a*b for a, b in zip(x, reversed(y)))) % 17
         for x, y in product(words, repeat=2)}
    scale = 2**(2*m-r-s)
    d2, dp2, n = 0, 0, 0
    for I, J in product(combinations(range(m), r), combinations(range(m), s)):
        for x, y in product(bits(r), bits(s)):
            A, B, U2 = reynolds(m, I, J, x, y, g)
            D2 = A+B-U2
            d2 += D2**2
            dp2 += max(D2, 0)**2
            n += 1
    assert d2 == 2*dp2
    assert dp2*m*m*4**m <= 2*r*s*n*(2*scale)**2*sum(z*z for z in g.values())
    return n


def patterns(k, matching):
    # Full k by k square or k independent edges. Two labels.
    edges = [(i, j) for i, j in product(range(k), repeat=2)
             if not matching or i == j]
    nc = k if matching else 1
    n = 0
    for left, right, masks, extra in product(bits(k), bits(k), bits(2*nc), bits(2)):
        for label in range(2):
            def lb(i):
                return masks[label*nc + (i if matching else 0)] ^ extra[label]
            x = [v ^ lb(i) for i, v in enumerate(left)]
            y = [v ^ lb(i) for i, v in enumerate(right)]
            for a, b in edges:
                u = 1-x[a]
                e = left[a] ^ right[b]

                def hit(l, r):
                    return int((x[a] ^ l, y[b] ^ r) == (u, u ^ e))

                assert 2*hit(0, 0)+hit(0, 1)+hit(1, 0)-hit(0, 0)-hit(1, 1) == -1
                n += 1
    return n


def padded(c, m, n):
    # All binary conditional words on an n by n tile, both labels at weight
    # 1/2. Half means elsewhere. Maximize over the entire pooled product
    # box entrywise for every test of the two labels, including mixed sides.
    assert n*n+m*n <= (2*c*m-m)*(m-n)
    words = [tuple(2*a for a in t)+(1,)*(m-n) for t in bits(n)]
    data = []
    for x, y in product(words, repeat=2):
        pred = []
        for side, q in product([0, 1], bits(m)):
            loss = sum(abs(2*t-v) for t, v in zip(q, y if side else x))
            reading = [q[j]*x[i] if side else q[i]*y[j]
                       for i, j in product(range(m), repeat=2)]
            pred.append((loss, reading))
        data.append((x, y, pred))
    count = 0
    for (x, y, left), (v, w, right) in product(data, repeat=2):
        box = []
        for a, b in product(range(m), repeat=2):
            X, Y = x[a]+v[a], y[b]+w[b]  # units of 1/4
            if a < n and b < n:
                box.append((max(0, X+Y-4), min(X, Y)))
            else:
                assert (X+Y) % 2 == 0
                box.append(((X+Y)//2-1,)*2)
        for (a, u), (b, z) in product(left, right):
            worst = sum(max(hi-i-j, i+j-lo)
                        for (lo, hi), i, j in zip(box, u, z))
            assert worst <= c*m*(a+b)
            count += 1
    return count


if __name__ == "__main__":
    print("difference samples",
          sum(difference(m, r, s) for m in range(1, 5)
              for r, s in product(range(1, m+1), repeat=2)))
    print("signed cell evaluations",
          sum(patterns(k, matching) for k in [1, 2, 3] for matching in [True, False]))
    print("padded tests", sum(padded(*z) for z in [(1, 3, 1), (2, 4, 2), (1, 5, 2)]))
