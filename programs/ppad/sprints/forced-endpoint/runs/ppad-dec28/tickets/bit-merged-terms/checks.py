"""Finite checks of the two literal projections and the parity price."""
from fractions import Fraction as F
from itertools import product

BITS = (0, 1)


def words(n):
    return product(BITS, repeat=n)


def table_path(n):
    for a in words(n):
        def succ(x):
            p, z = (1,) + x[:n], (0,) + x[n:]
            return p[:-1] + tuple(p[i] & (z[i] ^ a[i]) for i in range(n))

        def pred(y):
            p = y[:n] + (0,)
            return (tuple(p[i] & p[i+1] for i in range(n))
                    + tuple(p[i+1] & y[n+i] for i in range(n)))

        path = [(0,) * (2*n)]
        for _ in range(n):
            path.append(succ(path[-1]))
        expected = set(zip(path[:-1], path[1:], strict=True))
        assert len(set(path)) == n+1
        assert pred(path[0]) == path[0] and path[-1][-1] == sum(a) % 2
        assert {(x, succ(x)) for x in words(2*n) if pred(succ(x)) == x} == expected


def layout(d, b):
    """Place output first and align the M addressable bit names at M."""
    m = 1 << d
    n = m+1+2*b
    indices = iter(i for i in range(3*n) if i != 0 and not m <= i < 2*m)
    p = [next(indices) for _ in range(n)]
    z = list(range(m, 2*m)) + [next(indices) for _ in range(n-m-1)] + [0]
    t = [next(indices) for _ in range(n)]
    assert sorted(p + z + t) == list(range(3*n))
    return p, z, t


def description(d, addresses):
    """Rows use a tuple of input names and the truth table in lexical order."""
    p, z, t = layout(d, len(addresses))
    n, m = len(p), 1 << d
    zero, one = ((), (0,)), ((), (1,))
    copy = lambda j: ((j,), (0, 1))
    both = lambda j, k: ((j, k), (0, 0, 0, 1))
    diff = lambda j, k: ((j, k), (0, 1, 1, 0))
    s, r = [zero] * (3*n), [zero] * (3*n)
    for i in range(n):
        s[p[i]] = copy(p[i-1]) if i else one
        if i < m:
            s[z[i]] = s[p[i]] if i.bit_count() % 2 else zero
        elif i > m:
            j, add = divmod(i-m-1, 2)
            if add:
                s[z[i]] = diff(z[i-1], t[i-1])
            else:
                s[z[i]] = copy(z[i-1])
                s[t[i]] = both(p[i-1], z[addresses[j]])
        if i+1 < n:
            for j in (p[i], z[i], t[i]):
                r[j] = both(j, p[i+1])
    return s, r


def apply(rows, x):
    def output(names, table):
        k = 0
        for name in names:
            k = 2*k + x[name]
        return table[k]

    return tuple(output(*row) for row in rows)


def packed(d, b, exhaustive=False):
    p, z, t = layout(d, b)
    m, n = 1 << d, len(p)
    s0, r0 = description(d, (0,)*b)
    for a in product(range(m), repeat=b):
        s, r = description(d, a)
        assert r == r0
        assert all(len(names) <= 2 and len(table) == 1 << len(names)
                   and len(names) == len(set(names)) for names, table in s+r)
        assert [v for _, v in s] == [v for _, v in s0]
        # Exactly the designated d low bits of one address per read can vary.
        restored = s.copy()
        for j in range(b):
            h = t[m+1+2*j]
            (left, ptr), truth = s[h]
            assert ptr == m+a[j]
            restored[h] = ((left, m), truth)
        assert restored == s0
        blank = (0,) * (3*n)
        assert apply(r, blank) == blank
        path = [blank]
        for k in range(n):
            nxt = apply(s, path[-1])
            assert apply(r, nxt) == path[-1]
            assert tuple(nxt[h] for h in p) == (1,)*(k+1)+(0,)*(n-k-1)
            path.append(nxt)
        assert path[-1][0] == sum(i.bit_count() for i in a) % 2
        assert apply(r, apply(s, path[-1])) != path[-1]
        tails = set(path[:-1])
        if exhaustive:
            controls = words(3*n)
        else:
            # Include incorrect progress, address data and empty-stage payloads.
            controls = (x[:i] + (1-x[i],) + x[i+1:] for x in path for i in range(3*n))
        for x in controls:
            assert (apply(r, apply(s, x)) == x) == (x in tails)
    print("wiring", d, b, 3*n, "bits", "all" if exhaustive else "path and neighbours")


def mask_dual(n):
    half = 1 << (n-1)
    prices = {x: F(1) if sum(x) % 2 else F(1, half)-1 for x in words(n)}
    for mask in product((-1, 0, 1), repeat=n):
        val = sum(w for x, w in prices.items() if all(
            bit == -1 or bit == y for bit, y in zip(mask, x, strict=True)))
        assert abs(val) <= 1
    for error in (F(0), F(1, 5), F(1, 2)):
        got = sum(w * (1-error if sum(x) % 2 else error) for x, w in prices.items())
        assert got == (1-2*error) * half + error


def tiny_link():
    # Two alternating rows with the second one rewired, then red comparisons.
    # Count pure and mixed words including unconstrained illegal switches.
    counts = [0, 0, 0]
    for x, y, z in product(words(4), words(4), words(2)):
        red = (x[0]+x[1] != 1 or x[2]+x[3] != 0 or
               y != (z[0], z[0], z[1], z[1]))
        blue = x[0]+x[2] != y[0]+y[1] or x[1]+x[3] != y[2]+y[3]
        assert red or blue
        if red and blue:
            counts[2] += 1
        else:
            counts[int(red)] += 1
            assert int(red) == (1 + sum(x) + sum(y)) % 2
    assert all(counts)
    print("small two-row control, blue/red/mixed", counts)


if __name__ == "__main__":
    for length in range(1, 7):
        table_path(length)
        mask_dual(length)
    print("table projection and signed masks through length six")
    packed(1, 1, exhaustive=True)
    packed(1, 2)
    packed(2, 2)
    packed(3, 2)
    tiny_link()
