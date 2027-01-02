"""Mixed bit changes in two unsigned fields, with exact lattice checks."""

from itertools import product
from math import comb
from rays import lists, power_set, triangles


def encode(base, directions):
    """Reserve an unused bit of the appropriate field for each change."""
    p = n = 0
    residual = base
    for j, direction in enumerate(directions):
        if residual % 2:
            if direction > 0:
                n += 1 << j
                residual += 1
            else:
                p += 1 << j
                residual -= 1
        residual //= 2
    assert residual >= 0
    p += residual << len(directions)
    assert p - n == base
    return p, n


def corners(base, directions):
    p, n = encode(base, directions)
    for j, direction in enumerate(directions):
        if direction:
            assert ((p if direction > 0 else n) >> j) & 1 == 0
    for bits in product((0, 1), repeat=len(directions)):
        a = p + sum(bit << j for j, (bit, v) in enumerate(zip(bits, directions)) if v > 0)
        b = n + sum(bit << j for j, (bit, v) in enumerate(zip(bits, directions)) if v < 0)
        assert a - b == base + sum((bit*v) << j for j, (bit, v) in enumerate(zip(bits, directions)))
        assert max(a, b) < base + 2 ** (len(directions) + 1)
        yield bits, a, b


def check_columns():
    count = 0
    for k in range(1, 6):
        for base in range(2 << k):
            for signs in product((-1, 0, 1), repeat=k):
                # An arbitrary function omitting one column has mixed difference zero.
                skip = (base + sum(signs)) % k
                m = ~(1 << skip)
                total = 0
                for bits, a, b in corners(base, signs):
                    total += (-1)**sum(bits) * (((a & m) + 3)**3 + 7 * (b & m))**2
                    count += 1
                assert total == 0
    return count


def check_lattice():
    # Distinguish d bit positions. Include decoded parity dependencies.
    total = 0
    for d in range(1, 5):
        step = 1 << d
        def f(y):
            return (y % 2) * (y + 2)**(d-1) + 3*y**d
        for signs in product((-1, 1), repeat=d+1):
            for start in range((d+1)*step, (d+2)*step):
                direct = sum((-1)**sum(bits) * f(start + step * sum(v*b for v, b in zip(signs, bits)))
                             for bits in product((0, 1), repeat=d+1))
                expanded = 0
                for copy in product(*(range(step >> j) for j in range(d+1))):
                    y = start + sum((v*a) << j for j, (v, a) in enumerate(zip(signs, copy)))
                    delta = sum((-1)**sum(bits) * f(p-n) for bits, p, n in corners(y, signs))
                    assert delta == 0
                    expanded += delta
                    total += 1
                assert direct == expanded == 0
    return total


def check_directions(r):
    c = triangles(3*r, lists(r))
    a = {mask: triangles(3*r, lists(r, mask)) for mask in power_set(range(r))}
    assert all(abs(t[e]-y) <= 1 for t in a.values() for e, y in c.items())
    count = 0
    for triple in (s for s in a if len(s) == 3):
        for rest in power_set(sorted(set(range(r)) - triple)):
            for e in c:
                assert sum((-1)**len(u) * (a[rest | u][e]-c[e])
                           for u in power_set(sorted(triple))) == 0
            count += 1
    assert count == comb(r, 3) * 2**(r-3)
    return count


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Mixed signed corners", check_columns())
    print("Telescoped cells", check_lattice())
    print("Third differences of whole arrays", sum(check_directions(r) for r in range(3, 8)))
