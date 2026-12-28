"""Integer controls for count-spread.md. No compiled CLOCK histories."""
from functools import cache
from itertools import product
from math import comb, prod


@cache
def powers(v, n):
    p = 2*n+2
    m = max(1, max(v))
    a = 1 + sum(x**p for x in v)
    c = 4*(1 + sum(x**(p+1) for x in v))
    assert m*a <= c <= 4*m*a
    return a, c, m


def factor(x, a, c, q):
    # Homogeneous recurrence and independent exact telescoping identity.
    z, u, h, g = c, x*a, 1, 1
    for _ in range(q):
        assert 0 <= u <= z
        h, g = h*(z-u), g*z
        u, z = 4*u*(z-u), z*z
    assert g == c**(2**q-1)
    assert u*g*c == 4**q*x*a*h*z
    assert 0 <= h <= g
    return h, g


@cache
def indicator(x, a, c, n, ell):
    q, t = (ell+7)//2, 2*n+4
    h, g = factor(x, a, c, q)
    m = sum(comb(t, i)*(g-h)**i*h**(t-i) for i in range(t//2+1, t+1))
    return m, g**t


def image(v, n, ell):
    a, c, top = powers(v, n)
    assert len(v) <= 2**(2*n)
    m = [indicator(x, a, c, n, ell) for x in v]
    z = m[0][1]
    assert all(0 <= y <= d == z for y, d in m)
    out = []
    for x, (y, _) in zip(v, m):
        if x << ell >= top:
            want = 1
        elif x << (ell+10) <= top:
            want = 0
        else:
            want = None
        if want is not None:
            assert (abs(y-want*z) << (2*n+4)) <= z
        out.append(want)
    return [y for y, _ in m], z, out


def descent(y, z, want, full=False):
    # Check all possible turns, including the one before divergence.
    n = len(y).bit_length()-1
    assert len(y) == 2**n and sum(want) < len(y)
    assert 4*sum(abs(a-z*b) for a, b in zip(y, want)) <= z
    valid = []
    for i in range(len(y)):
        xs = []
        for j in range(n-1, -1, -1):
            h = 1 << j
            start = i & -(2*h)
            c = sum(y[start:start+h])
            ideal = sum(want[start:start+h])
            x = 2*((2*h-1)*z-2*c) * (-1 if i & h else 1)
            assert (x > 0) == (bool(i & h) == (ideal >= h))
            assert z <= abs(x) <= (4*len(y)-1)*z
            xs.append(x)
        right = min(xs) > 0
        if full:
            def poly(x):
                return prod(x+(z << q) for q in range(n+3))**(2*(n+1))
            p = list(map(poly, xs))
            score = prod(p) - sum(poly(-x)*prod(p[:j])*prod(p[j+1:])
                                  for j, x in enumerate(xs))
            assert (score > 0) == right
        if right:
            valid.append(i)
    assert len(valid) == 1 and not want[valid[0]]


def aggregate():
    cases = empty = scores = 0
    for v in product((0, 1, 2, 3, 4), repeat=4):
        y, z, want = image(v, 2, 2)
        assert want == [int(x > 0) for x in v]
        if sum(want) == 4:
            continue
        full = cases % 40 == 0
        descent(y, z, want, full)
        empty += int(sum(want) == 0)
        scores += 4*int(full)
        cases += 1
    # Two tiny nonzero labels are deliberately treated as absent.
    y, z, want = image((1, 2**80, 2, 2**79), 2, 1)
    assert want == [0, 1, 0, 1]
    descent(y, z, want)
    print("proper supports, empty, full score signs, tiny control", cases, empty, scores, want)


def slots():
    cases = dirty = 0
    for v in product((0, 1), repeat=8):
        pairs = tuple(sum(v[j:j+4])**2-sum(x*x for x in v[j:j+4]) for j in (0, 4))
        y, z, _ = image(v, 2, 3)
        b, w, _ = image(pairs, 2, 3)
        counts = [sum(y[4*t+i]*(w-b[t]) for t in range(2)) for i in range(4)]
        want = [sum(v[4*t+i] for t in range(2) if not pairs[t]) for i in range(4)]
        descent(counts, z*w, want)
        dirty += int(any(pairs))
        cases += 1
    print("two-slot tables, with crowded slots", cases, dirty)


def multiplicities():
    for n in range(12, 72):
        size, slots = 2**n, 2**((3*n+4)//5)
        # Consecutive multiplicities slots+i. The ratio argument also
        # applies after scaling them all by any common positive integer.
        assert slots < size and slots**2 > 4*size+1
        assert 3*(slots-1) > slots
    print("reference failures at consecutive scales", 60)


def signs():
    # Compressed signed fields. (p,m) denotes p positive, m negative terms.
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c+b*d, a*d+b*c

    def sub(x, y):
        return x[0]+y[1], x[1]+y[0]

    cases = 0
    for x, c, q in product(range(11), range(1, 11), range(1, 6)):
        if x > c:
            continue
        u, z, h, g = (x, 0), (c, 0), (1, 0), (1, 0)
        for _ in range(q):
            h, g = mul(h, sub(z, u)), mul(g, z)
            u, z = mul((4, 0), mul(u, sub(z, u))), mul(z, z)
        assert (h[0]-h[1], g[0]-g[1]) == factor(x, 1, c, q)
        cases += 1
    print("signed recurrence controls", cases)


if __name__ == "__main__":
    aggregate()
    slots()
    multiplicities()
    signs()
