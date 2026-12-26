"""Finite geometry and spectral checks for access.md. Uses the standard library."""
from itertools import product
from fractions import Fraction


def centers(b):
    base = tuple((x + 2) % 4 for x in b)
    return (base,) + tuple(base[:i] + (x,) + base[i + 1:] for i, x in enumerate(b))


def color(z):
    t = 0
    for i, x in enumerate(z, 1):
        if x >= 2:
            t ^= i
    return tuple(x % 2 for x in z), t


def fits(z, b, i, l):
    return (all((z[k] - b[k]) % 2 == 0 for k in {i, l})
            and sum(z[k] == b[k] for k in {i, l}) <= 1)


def check(r):
    words = list(product(range(4), repeat=r))
    slots = range(r)
    cliques = {b: centers(b) for b in words}
    total = 0
    for j in slots:
        assert len({cliques[a][j + 1] for a in words}) == len(words)
    for b, own in cliques.items():
        colors = {color(z) for z in own}
        assert len(colors) == r + 1
        allowed = {z for z in words if all(fits(z, b, i, l)
                                             for i, l in product(slots, repeat=2))}
        assert allowed == set(own)
        for i in slots:
            assert [z for z in own if z[i] == b[i]] == [own[i + 1]]
        for a, j in product(words, slots):
            if (a[j] - b[j]) % 2 != 1 or any((a[i] - b[i]) % 4 == 2 for i in slots):
                continue
            total += 1
            extra = cliques[a][j + 1]
            assert color(extra) not in colors
            assert all(z[j] != a[j] for z in own)
            assert extra[j] == a[j]
            assert all(extra[i] != b[i] for i in slots)
    assert total == len(words) * r * 2 * 3 ** (r - 1)
    for q in product((0, Fraction(1, 2), 1), repeat=r):
        values = []
        for j in slots:
            a = q[j] - 1
            for i in slots:
                if i != j:
                    a *= q[i]
            values.append(a * a)
        assert sum(values) <= 1
    print(f"slots {r}, owners {len(words)}, compatible triples {total}")


if __name__ == "__main__":
    for length in range(1, 5):
        check(length)
