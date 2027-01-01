"""Integer control on the pyramid in witness_vertices.py with Q a unit box.
Use the product of the simplex and box as the original positive lift.
"""
from itertools import product
from witness_vertices import add, mul, score, total


def check(h):
    n = h + 2
    zero = (0,) * n
    v, w, *unit = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    rays = unit + [add(add(v, w), mul(-1, e)) for e in unit]
    cols = [zero, v, w] + rays
    # L = U = 2, M = 8. The simplex K is [0,2w].
    first = [[add(mul(8*j, d), mul(4*j*j-8*j, v)) for j in range(4)] for d in rays]
    second = [[add(p, mul(2, add(d, mul(j-1, v)))) for j, p in enumerate(poly)]
              for d, poly in zip(rays, first, strict=True)]
    count = 0
    for bits in product((0, 1), repeat=h):
        u = (-1, 0) + tuple(-t for t in bits)
        starts, ends = [], []
        for d, a, b in zip(rays, first, second, strict=True):
            m = 1 + score(u, d)
            val = score(u, a[m])
            for j in range(4):
                assert val - score(u, a[j]) == 4*(m-j)**2
                assert val - score(u, b[j]) == 4*(m-j)**2 - 2*(m-j)
            starts.append(a[m])
            ends.append(b[m])
        z = total(starts, zero)
        for q in product((0, 1), repeat=n):
            if score(u, q) != 0:
                continue
            for i, x in enumerate(cols):
                s = -score(u, x)
                assert s in (0, 1)
                if not s:
                    assert score(u, add(x, q)) == 0
                else:
                    moved = list(starts)
                    if i >= 3:
                        moved[i-3] = ends[i-3]
                    y = add(mul(2, v), total(moved, zero))
                    assert score(u, z) - score(u, y) == 2
                    assert add(mul(2, q), add(z, y)) == mul(2, add(add(x, q), z))
                count += 1
    return count


if __name__ == "__main__":
    print("translated columns", sum(check(h) for h in range(1, 6)))
