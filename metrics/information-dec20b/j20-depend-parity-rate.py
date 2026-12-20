"""Integer checks of the two-replica bound for uniform even triples."""

from itertools import combinations, product
from random import Random


def letters(x, n):
    return tuple((x >> (3 * i)) & 7 for i in range(n))


def dense(n, rng, strength):
    """Unnormalized square-root weights. Every pair interaction is nonzero."""
    d = 3 * n
    terms = [1 << i for i in range(d)]
    terms += [(1 << i) | (1 << j) for i, j in combinations(range(d), 2)]
    coeffs = [rng.choice([-1, 1]) * rng.randint(1, strength) for _ in terms]
    values = [sum(c for c, t in zip(coeffs, terms) if x & t == t)
              for x in range(1 << d)]
    lo = min(values)
    return [1 << (v - lo) for v in values]


def check(n, w, legal, face=False):
    z = sum(a*a for a in w)
    l2 = sum(w[x] for x in legal)**2
    assert 0 < z and l2 <= 3**n * z
    if face:
        assert l2 == 3**n * z
    total_h = total_p = 0
    for s in legal:
        d = s.bit_count() // 2
        pair = [a*w[x ^ s] for x, a in enumerate(w)]
        for x, a in enumerate(pair):
            assert a*pair[0] == pair[x & ~s]*pair[x & s]
        h = sum(pair[x] for x in legal)
        p = sum(a*a for a in pair)
        assert h*h <= p * 2**d * 3**(n-d)
        if face:
            assert h*h == p * 2**d * 3**(n-d)
        total_h += h
        total_p += p
    assert total_h == l2 and total_p <= z*z
    if face:
        assert total_p == z*z


def four_rows(n, legal):
    """All even input quadruples with XOR zero, with ordered repetitions."""
    bits = range(3*n)
    monomials = [1 << i for i in bits]
    monomials += [(1 << i) | (1 << j) for i, j in combinations(bits, 2)]

    def vector(rows):
        return tuple(sum((x & t) == t for x in rows) for t in monomials)

    for x, y, z in product(legal, repeat=3):
        rows = (x, y, z, x ^ y ^ z)
        mask = (x ^ y) | (x ^ z)
        new = tuple(t ^ mask for t in rows)
        assert vector(rows) == vector(new)
        rainbow = any(len(set(col)) == 4 for col in zip(*(letters(t, n) for t in rows)))
        assert all((t not in legal) == rainbow for t in new)


def main():
    rng = Random(732041)
    laws = masks = factorizations = four = 0
    for n in range(1, 5):
        grid = [letters(x, n) for x in range(8**n)]
        legal = {x for x, row in enumerate(grid) if all(t in (0, 3, 5, 6) for t in row)}
        assert len(legal) == 4**n
        if n <= 2:
            four_rows(n, legal)
            four += len(legal)**3
        face = [int(all(t.bit_count() == 2 for t in row)) for row in grid]
        near = [1 << (12 * sum(4 - (t.bit_count() - 2)**2 for t in row))
                for row in grid]
        for shift in sorted(legal):
            assert sum(face[x ^ shift] for x in legal) == 3**n
        for w in (face, near, dense(n, rng, 2), dense(n, rng, 31)):
            check(n, w, legal, face=w is face)
            laws += 1
            masks += len(legal)
            factorizations += len(legal)*len(grid)
    print(f"{laws} laws, {masks} masks, {factorizations} factorizations, {four} quadruples")


if __name__ == "__main__":
    main()
