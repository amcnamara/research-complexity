"""Finite checks of the selector boundary and the orientation capacity."""
from itertools import combinations, product


def check():
    orientation_cases = 0
    for p in range(1, 7):
        edges = list(combinations(range(p), 2))
        for mask in range(1 << len(edges)):
            out = [0] * p
            for i, (j, k) in enumerate(edges):
                out[k if mask >> i & 1 else j] += 1
            assert sum(1 << (p - d - 1) for d in out) <= (1 << p) - 1
            orientation_cases += 1
    pairs = 0
    for p, t, m in [(1, 2, 2), (3, 3, 3), (5, 2, 3)]:
        marks = [(h, k, j, s) for h, k, j, s in product(
            range(t), range(m), range(p), range(1 << p)) if not (s >> j & 1)]
        assert len(marks) == p * t * m * (1 << (p - 1))
        for h, k, j, s in marks:
            for u, v, l, _ in marks:
                bit = s >> l & 1
                x, y = int(h == u), int(k == v)
                c = (x - bit) * (y - bit)
                assert c == x * y + bit * (1 - x - y)
                assert c == int((x, y) == (1 - bit, 1 - bit))
                if j == l:
                    assert c == int((h, k) == (u, v))
                pairs += 1
    print(orientation_cases, 'orientations,', pairs, 'crossed entries')


if __name__ == '__main__':
    check()
