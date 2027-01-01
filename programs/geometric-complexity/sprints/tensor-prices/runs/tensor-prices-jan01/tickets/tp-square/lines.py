"""Exact checks on the normalized tags, exterior comparisons and parity control."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def energy(xs):
    return sum(x * x for x in xs)


def tags(word):
    """Scalar messages per tree, 3-4-5 joins. Duplicates remove square roots."""
    coords = [F(1)] + [F(1 - 2 * b) for b in word]
    expected = 1 + len(word)
    outputs = {}
    for j in (0, 1):
        for flip in range(-1, len(word)):
            stack = []
            for i, bit in enumerate(word):
                z, other = [(F(3, 5), F(4, 5)), (F(4, 5), F(3, 5))][
                    (bit ^ (flip == i) ^ j) & 1
                ]
                # 1 - z^4 = other^2 (1 + z^2)
                err = [other, other * z]
                stack.append((z, err))
            while stack:
                z, err = stack.pop()
                p = z * z
                assert energy(err) + p * p == 1
                # One list of norm squared 1 and one of norm squared 2.
                coords.extend([p, *err, z, z, 1 - p, *err])
                expected += 3
                if not stack:
                    outputs[j, flip] = z
                    break
                left, e_left = stack.pop()
                # Expose the left child before contracting it with the right.
                u = left * left
                coords.extend([u, *e_left, left, left, 1 - u, *e_left])
                expected += 3
                x = left * z
                parent, lost = F(3, 5) * x, F(4, 5) * x
                err = [*e_left, *(u * e for e in err), lost * x, lost * parent]
                stack.append((parent, err))
    assert energy(coords) == expected
    return coords, expected, outputs


def cuts():
    n = 4
    tab = {x: tags(x) for x in product((0, 1), repeat=n)}
    assert len({len(v[0]) for v in tab.values()}) == 1
    assert len({v[1] for v in tab.values()}) == 1
    comparisons = assignments = 0
    for x, (tag, scale, z) in tab.items():
        assert sum(energy([z[j, -1] * t for t in tag]) for j in (0, 1)) == (
            scale * sum(z[j, -1] ** 2 for j in (0, 1))
        )
        # Exterior, row, pin. Every word supplies the actual pinned bits.
        for roles in product("ERP", repeat=n):
            if "R" not in roles:
                continue
            assignments += 1
            for flip in [-1] + [i for i in range(n) if roles[i] == "E"]:
                y = tuple(b ^ (flip == i) for i, b in enumerate(x))
                zy = tab[y][2]
                for i, j in product((0, 1), repeat=2):
                    a, b = -3 * z[i, -1], -3 * zy[j, -1]
                    cross = a * z[j, flip]
                    same = a * z[i, -1]
                    assert cross * a == same * b
                    assert cross * a != same * (b + 1)
                    comparisons += 1
    return len(tag), assignments, comparisons


def parity_control():
    # A full column rank modulo a prime certifies full rank over the rationals.
    n, p = 8, 1009
    sets = [s for k in range(3) for s in combinations(range(n), k)]
    pivots = {}
    for x in product((0, 1), repeat=n):
        row = [
            pow(b, sum(x), p) * prod(x[i] for i in subset) % p
            for b in (1, 2, 4) for subset in sets
        ]
        for j, val in enumerate(row):
            if not val:
                continue
            if j not in pivots:
                pivots[j] = [a * pow(val, -1, p) % p for a in row]
                break
            for k in range(j, len(row)):
                row[k] = (row[k] - val * pivots[j][k]) % p
    assert len(pivots) == 3 * len(sets)
    return len(pivots)


if __name__ == "__main__":
    print("Coordinates, assignments, comparisons:", cuts())
    print("Parity control rank:", parity_control())
