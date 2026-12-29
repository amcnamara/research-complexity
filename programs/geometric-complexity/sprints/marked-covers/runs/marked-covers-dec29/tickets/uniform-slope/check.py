"""Check the printed triangulations and recover their boundary periods."""
from collections import Counter
from itertools import combinations
from math import gcd

from cap import layers, powers, tetrahedra


def recover(data, m):
    """Integral circle cocycle from the actual blocks, unaware of q, k or word."""
    z = {}

    def label(block, potential):
        for tet in block:
            for a, b in combinations(tet, 2):
                d = potential[b] - potential[a]
                assert z.setdefault((a, b), d) == d
                assert z.setdefault((b, a), -d) == -d

    def corners(block):
        return {v for _, *face in block for v in face}

    # One positive crossing on the 3 -> 0 seam of the four core slabs.
    disk_rows = [corners(b) for b in data[-1]]
    for i, b in enumerate(data[-1]):
        phi = {v: int(i == 3 and v in disk_rows[0]) for v in disk_rows[i]}
        phi[b[0][0]] = 0
        label(b, phi)
    known = set.union(*disk_rows)

    for layer in reversed(data[:-1]):
        # For each outer vertex choose one inner vertex common to all its
        # incident blocks. Reuse this choice wherever that vertex occurs.
        blocks = [(b, corners(b)) for b in layer]
        allowed = {}
        for _, verts in blocks:
            inside = verts & known
            assert len(inside) == 4
            for v in verts - known:
                allowed[v] = allowed.get(v, inside) & inside
        anchor = {v: min(opts) for v, opts in allowed.items()}

        for block, verts in blocks:
            inside = verts & known
            # Integrate the known cochain over the inner square.
            todo = [min(inside)]
            phi = {todo[0]: 0}
            while todo:
                a = todo.pop()
                for b in inside:
                    if (a, b) in z and b not in phi:
                        phi[b] = phi[a] + z[a, b]
                        todo.append(b)
            assert set(phi) == inside
            phi.update({v: phi[anchor[v]] for v in verts - known})
            phi[block[0][0]] = 0
            # Differences on all six edges of every tetrahedron force the
            # triangle equations and are checked against shared-edge values.
            label(block, phi)
        known = set(anchor)

    assert known == set(range(4 * m))
    longitude = {sum(z[4*i+j, 4*((i+1) % m)+j] for i in range(m)) for j in range(4)}
    meridian = {sum(z[4*i+j, 4*i+(j+1) % 4] for j in range(4)) for i in range(m)}
    assert len(longitude) == len(meridian) == 1
    return longitude.pop(), meridian.pop()


def width_cost(m):
    ans = 0
    while m > 4:
        n = max(4, m // 2)
        ans += 16 * m + 32 * n
        m = n
    return ans


def test_cap(m, q, k, wrong=None):
    word = powers(q, k)
    if wrong == "omit":
        word = powers(q, 0)
    if wrong == "reverse":
        word = word[::-1]
    data = list(layers(m, word))
    expected = (1 - q * k, -q)
    periods = recover(data, m)
    if wrong:
        assert periods != expected
        return periods
    assert periods == expected
    u, v = periods
    assert gcd(u, v) == 1
    assert q*u + (1-q*k)*v == 0 and u - k*v == 1

    tets = [tuple(sorted(t)) for t in tetrahedra(data)]
    assert all(len(set(t)) == 4 for t in tets)
    assert len(set(tets)) == len(tets) == width_cost(m) + 192 * (abs(q)+abs(k)) + 48
    assert len(tets) <= 64 * m + 192 * (abs(q)+abs(k))
    faces = Counter(f for t in tets for f in combinations(t, 3))
    assert set(faces.values()) == {1, 2}
    outside = {f for f, count in faces.items() if count == 1}
    grid = set()
    for i in range(m):
        for j in range(4):
            a, b = 4*i+j, 4*((i+1) % m)+j
            c, d = 4*((i+1) % m)+(j+1) % 4, 4*i+(j+1) % 4
            grid.add(tuple(sorted((a, b, d))))
            grid.add(tuple(sorted((b, c, d))))
    assert outside == grid and len(outside) == 8 * m
    edges = {e for f in faces for e in combinations(f, 2)}
    f0 = Counter(v for edge in edges for v in edge)
    f1 = Counter(v for face in faces for v in face)
    star = Counter(v for tet in tets for v in tet)
    assert set(star) == set(range(len(star)))
    for v, count in star.items():
        assert f0[v] - f1[v] + count == (1 if v < 4*m else 2)
        assert count <= 160
    return len(tets), max(star.values()), periods


def euclid(a, b):
    p, r = sorted((abs(a), abs(b)), reverse=True)
    total = 0
    while r:
        total += p // r
        p, r = r, p % r
    return total


def cost_checks():
    for q in range(9, 202):
        for k in range(-503, 504):
            assert euclid(q, 1-q*k) == q + abs(k) - int(k > 0)
    for m in range(4, 100001):
        assert width_cost(m) + 48 <= 64*m
    for a in range(-80, 81):
        for b in range(-80, 81):
            if gcd(a, b) != 1:
                continue
            x, y, steps = a, b, 0
            while x and y:
                sign = 1 if x*y > 0 else -1
                if abs(x) >= abs(y):
                    x -= sign * y
                else:
                    y -= sign * x
                steps += 1
            assert abs(x) + abs(y) == 1 and steps == euclid(a, b)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    cost_checks()
    print("width, signed Euclidean word and lens checks passed")
    for m, q, k in [(4, 0, 0), (5, 9, 1), (6, 9, -1), (7, 11, 0),
                    (8, 16, 9), (9, 17, -10), (11, -9, 4), (15, -5, -9),
                    (31, 60, 93), (64, 64, -192), (129, 131, 129),
                    (257, 9, 2), (4, 256, 0)]:
        size, star, periods = test_cap(m, q, k)
        print(f"m={m} q={q} k={k} tets={size} maxStar={star} periods={periods}")
    for mode in ("omit", "reverse"):
        print(mode, test_cap(9, 11, -5, mode), "rejected; expected (56, -11)")
