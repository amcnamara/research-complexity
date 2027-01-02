"""Exact local checks for the scalar normal form and the two neighbors."""
from itertools import product, combinations
from fractions import Fraction


def folded(bits):
    value, data = 0, []
    for j, bit in enumerate(reversed(bits)):
        radius = (1 << j) + value
        data.append(2 * radius)
        value = (2 * bit - 1) * radius
    return value, data[::-1]


def coded(bits):
    return (bits[0],) + tuple(int(a == b) for a, b in zip(bits, bits[1:]))


def scalar_checks():
    count = 0
    for m in range(1, 9):
        words = list(product(range(2), repeat=m))
        gray = list(map(coded, words))
        values = list(map(folded, gray))
        for x, (u, a) in enumerate(values):
            assert u == 2 * x + 1 - (1 << m)
            for y, (v, b) in enumerate(values):
                prev = total = 0
                for i, (p, q) in enumerate(zip(words[x], words[y])):
                    here = p ^ q
                    changed = gray[x][i] ^ gray[y][i]
                    assert changed == prev ^ here
                    if changed:
                        assert 2 <= a[i] <= 2 << m and 2 <= b[i] <= 2 << m
                        total += i + 2 * (m - i) * prev
                        total += m * ((a[i] - 1) * b[i] + b[i] - 1)
                    prev = here
                assert total == m * (u - v) ** 2 - (x ^ y).bit_count()
                count += 1
    return count


def decoded_checks():
    # All two-edge names at w=2. Only nonnegative rows and unequal arrays.
    w, d = 2, 2
    m = (w + 1) * d
    base = 1 << w
    names = []
    for a, b, c, f in product(range(base), repeat=4):
        z = a - b, c - f
        u = (z[0] + base) * (2 * base) + z[1] + base
        bits = tuple((n >> j) & 1 for n in (a, b, c, f) for j in range(w))
        names.append((z, u, bits))
    weights = [s * (1 << j) for s in (2*base, -2*base, 1, -1) for j in range(w)]
    count = 0
    for z, u, x in names:
        if min(z) < 0:
            continue
        for t, v, y in names:
            if z == t:
                continue
            if min(t) < 0:
                j = next(i for i in range(d) if t[i] < 0)
                assert ((u ^ v) >> (w + (d-1-j)*(w+1))) & 1
            else:
                assert (u ^ v).bit_count() == sum((a ^ b).bit_count() for a, b in zip(z, t))
            delta = total = 0
            denom = 1 << (2*m)
            for a, b, l in zip(x, y, weights):
                if a == b:
                    continue
                k = l * (a-b)
                delta += k
                left, right = denom//2 - k*u, denom//2 + k*v
                assert min(left, right) >= 0
                total += left + right
            assert delta == u-v
            assert total == sum(a ^ b for a, b in zip(x, y))*denom - delta**2
            count += 1
    return count


def neighbors():
    count = 0
    for length in range(2, 13):
        for p in product(range(2), repeat=length-2):
            z = folded(p + (0, 0))[0]
            pair = sorted(folded(p + suffix)[0] for suffix in [(1, 0), (0, 1)])
            assert pair == [z-2, z+2]
            count += 1
    return count


def cuts():
    # The last two bits may refer to two different edges, or to one edge.
    r = 4
    edges = list(combinations(range(3*r), 2))
    count = 0
    for chosen in [[(0, 1)], [(0, 1), (0, 2)], [(0, 1), (2, 3)]]:
        avoid = {a for a, _ in chosen}
        keep = {b for _, b in chosen}
        data = {e: 0 for e in edges}
        pool = sorted(set(range(3*r))-avoid-keep)
        for w, b in enumerate(combinations(pool, r-len(keep)), 1):
            for e in combinations(sorted(set(b) | keep), 2):
                data[e] += w
        for e in chosen:
            assert data[e] == 0
            for delta in range(9):
                test = data.copy()
                test[e] += 1 << delta
                loss = Fraction(sum(test.values()), r*(r-1)//2)
                loss -= Fraction(sum(u for a, u in test.items() if e[1] in a), r-1)
                assert loss < 0
                test[e] -= 2 << delta
                assert test[e] < 0
                count += 2
    return count


if __name__ == "__main__":
    print("Scalar pairs", scalar_checks())
    print("Decoded pairs", decoded_checks())
    print("Neighbor pairs", neighbors())
    print("Forbidden flips", cuts())
