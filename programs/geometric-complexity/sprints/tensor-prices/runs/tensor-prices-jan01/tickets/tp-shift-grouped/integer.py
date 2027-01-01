"""Check actual unequal lists for (45) with exact integer arithmetic."""
from functools import lru_cache
from itertools import product
from line import encode


def check(n):
    l = n.bit_length()-1
    widths = ((n-l+1)//2, (n-l)//2, l)
    a, b, c = sizes = tuple(1 << k for k in widths)
    p = 2 << c
    m = 1 << n
    entries = list(product(*(range(k) for k in sizes)))

    def position(x):
        word = tuple((v >> j) & 1 for v, k in zip(x, widths)
                     for j in reversed(range(k)))
        return encode(word)[0]

    index = {x: position(x) for x in entries}
    assert sorted(index.values()) == list(range(m))

    def yes(x):
        return index[x].bit_count() % 2

    @lru_cache(None)
    def fold(i, j):
        t = 1
        u, v = [0]*c, [0]*c
        for k in reversed(range(c)):
            if yes((i, j, k)):
                u[k] = t
            else:
                v[k] = t
            t = (p >> (k+1)) + u[k] - v[k]
        return t, u, v

    def base(i, j):
        return p*p*(i ^ j).bit_count()

    def vector(x):
        i, j, k = x
        z, u, v = fold(i, j)
        if yes(x):
            out = [int(t == i) for t in range(a)]
            for t in range(b):
                h = fold(i, t)[0]
                out.extend(base(j, t)-(z-w)**2+(h-w)**2 for w in (0, p))
            for t in range(c):
                out.extend((4*p*(u[t]-(t == k)), 4*p*v[t], p*(t == k)))
        else:
            out = [p*(base(t, i)-(fold(t, j)[0]-z)**2) for t in range(a)]
            for t in range(b):
                out.extend(((t == j)*(p-z), (t == j)*z))
            for t in range(c):
                out.extend((v[t], u[t], 4*v[t]+base(t, k)-4))
        assert len(out) == a+2*b+3*c and min(out) >= 0
        return out

    data = {x: vector(x) for x in entries}
    rows = [x for x in entries if yes(x)]
    cols = [x for x in entries if not yes(x)]
    assert len(rows) == len(cols) == m//2
    values = set()
    for x, y in product(rows, cols):
        price = sum(r*s for r, s in zip(data[x], data[y], strict=True))
        h = sum((i ^ j).bit_count() for i, j in zip(x, y))
        q = (index[x]-index[y])**2
        assert price == p**3*h-4*p
        # Add the scale correction and (43), clearing all denominators.
        assert q >= h and 4*m*m >= p*p
        assert m*m*price + p*(4*m*m-p*p) + p**3*m*m*(q-h) == p**3*(m*m*q-1)
        values.add(q)
    for q, r in product(values, repeat=2):
        assert ((2*m*m*q-1)*(2*m*m*r-1) ==
                2*m*m*((m*m*q-1)*r + q*(m*m*r-1)) + 1)
    return len(rows)*len(cols), len(values)**2


if __name__ == "__main__":
    totals = list(zip(*(check(n) for n in range(3, 10))))
    print(dict(entries=sum(totals[0]), squares=sum(totals[1])))
