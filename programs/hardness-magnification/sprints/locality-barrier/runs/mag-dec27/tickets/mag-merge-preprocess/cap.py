"""Finite checks for the three alphabets and the protected contexts."""
from itertools import combinations, product


def contexts():
    steps = 0
    xbits = 4
    terms = list(combinations(range(xbits), 2))
    inputs = list(product(range(1 << xbits), (0, 1), (0, 1), (0, 1), (0, 1), range(4)))
    # The two target contexts differ in a last pair of bits, coded by tag.
    base = {(x, w, y, u, b, t): (y if w else int(
        not y and not u and x == 15 and t in (1, 2) and b))
        for x, w, y, u, b, t in inputs}
    seen = set()
    for code in range(1 << len(terms)):
        f = base.copy()
        for j, term in enumerate(terms):
            if code >> j & 1:
                for mode in [-1, *term, -2]:
                    g = {}
                    for a in inputs:
                        x, w, y, u, b, t = a
                        if mode == -1:
                            y |= u
                        elif mode == -2:
                            u |= w
                        else:
                            u &= (x >> mode) & 1
                        g[a] = f[x, w, y, u, b, t]
                        if not w:
                            assert g[a] == base[a]
                        else:
                            assert g[a] == f[x, w, y, u, 1-b, t]
                    steps += 1
                    f = g
                for x in range(16):
                    assert f[x, 1, 0, 0, 0, 0] == f[x, 1, 0, 1, 0, 0]
        seen.add(tuple(f[x, 1, 0, 0, 0, 0] for x in range(16)))
    assert len(seen) == 64
    print("endpoints, substitutions, assignments each", len(seen), steps, len(inputs))


def letters():
    mixed = cuts = anchors = 0
    for m in range(4, 9):
        span = 1 << m
        regular = [x for x in range(span) if 2 <= x.bit_count() <= m-2]
        for a, b in combinations(regular, 2):
            mixed += 1
            for j in range(m):
                if (a ^ b) >> j & 1:
                    for d in (0, 1):
                        left = [x for x in (a, b) if x >> j & 1 == d]
                        assert len(left) == 1
                        assert 1 <= left[0].bit_count()-d <= m-2
                        cuts += 1
        for v in (0, span-1):
            signs = [v ^ (1 << j) for j in range(m)]
            changes = []
            for j, target in enumerate(signs):
                bits = (span-1) ^ (1 << j)
                row = {x for x in range(span) if (x & bits) == (v & bits)}
                assert row == {target, v}
                changes.append(row)
            for a, b in combinations(changes, 2):
                assert v in (a & b)
                assert (v ^ (span-1)) not in (a | b)
                for j in range(m):
                    assert any((v ^ (1 << j)) not in row for row in (a, b))
                anchors += 1
    print("symbol pairs, cofactor tests, anchored pairs", mixed, cuts, anchors)


if __name__ == "__main__":
    contexts()
    letters()
