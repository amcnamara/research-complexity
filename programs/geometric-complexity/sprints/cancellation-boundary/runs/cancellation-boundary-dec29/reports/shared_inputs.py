"""Exact checks for the shared-input handoff, using only prescribed records."""
from fractions import Fraction
from itertools import combinations, product


def point(bits):
    return (*bits, *(i*j for i, j in combinations(bits, 2)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def chart(p, r, q, m, n):
    # First force x4=x1. Then force x3=x2 and insert a transverse selector.
    # Input columns are 1, 2, 3, 4, 12, 13, 14, 23, 24, 34.
    return (p-m, -n, -n-p, -m, q, 0, 2*m, 2*n+p+r, 0, 0)


def observe(w):
    a = (w[0]+2*w[6]+3, w[0]+3*w[6]+2*w[3]+3, w[1]+w[3]-1)
    b = (w[1]-2*w[3]+4, w[2]+w[3])
    # The first two winning inputs have different slopes before restriction.
    assert a[0] == a[1] > a[2] and b[0] > b[1]
    return max(a)+w[2], max(b)


def transverse():
    probes = records = skipped = 0
    for n in (16, 32):
        m = 8*n
        answers = set()
        for i, j, k in product(range(-4, 5), repeat=3):
            p, r, q = (Fraction(x, 2) for x in (i, j, k))
            w = chart(p, r, q, m, n)
            answers.add(observe(w))
            probes += 1
            # Invertible change x'_i=x_i+x_(i-1) on the full display.
            moved = list(w)
            for h in range(len(w)-2, -1, -1):
                moved[h] -= moved[h+1]
            for a, b, c, d in product(range(2), repeat=4):
                x = point((a, b, c, d))
                y = [x[0]] + [x[h]+x[h-1] for h in range(1, len(x))]
                score = dot(w, x)
                assert score == dot(moved, y)
                gap = p*a+r*b+q*a*b-score
                if c == b and d == a:
                    assert gap == 0
                else:
                    assert gap > 0
                    skipped += 1
                records += 1
        assert answers == {(3*m+3-n, 2*m+4-n)}
    return probes, records, skipped


def shared_middle():
    # Several signed routes to both outputs, with direct bypasses.
    cases = 0
    for x, y, a in product(range(-6, 7), repeat=3):
        h = max(2*x-y, x+y, 1-3*x+y)
        j = max(-x+4*y-3*h, 2*y+7, 5*x-h)
        h0 = 2*x-y
        first = max(0, -x+2*y, 1-5*x+2*y)
        j0 = -x+4*y-3*h0
        second = max(-3*first, 2*y+7-j0, 5*x-h0-j0-first)
        assert (h, j) == (h0+first, j0+second)
        assert (h+j+a)-(h+j) == (h0+first+j0+second+a)-(h0+first+j0+second) == a
        cases += 1
    return cases


def control():
    samples = ties = 0
    for p in range(1, 11):
        m = 1 << p
        previous = []
        for j in range(m+1):
            u, v = 3*(2*j-m+1), 3
            # Vertex j on the specified polygon and the two diagonal choices.
            shared = j*u+((m-1)*j-j*j)*v
            assert shared == 3*j*j
            high = max(shared+u, shared+v)
            assert high-shared == max(u, v)
            ties += int(u == v)
            previous.append((shared, high))
            if j >= 2:
                for f, g, h in zip(*previous[-3:], strict=True):
                    assert f-2*g+h >= 6
            samples += 1
    return samples, ties


if __name__ == "__main__":
    print("probes, all records, off-face records:", transverse())
    print("signed reuse and bypass cases:", shared_middle())
    print("matching samples, ties:", control())
