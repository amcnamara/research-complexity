"""Verify the exact score-restricted value and the failed orbit averaging."""

from collections import Counter, defaultdict
from fractions import Fraction

from five import SIGNED, FULL, arrows, check, score_type


BY_SCORE = {
    '01234': 76, '01333': 228, '02233': -57, '11224': -57,
    '11233': 18, '12223': 9, '22222': 36,
}
STAR = [(0, j) for j in range(1, 5)]
TRIANGLE = [(0, 1), (1, 2), (2, 0)]
SAME = TRIANGLE + [(0, 3), (0, 4)]
FACES = [
    (83, STAR),
    (32, STAR + [(1, j) for j in range(2, 5)]),
    (16, STAR + [(j, 1) for j in range(2, 5)]),
    (16, TRIANGLE),
    (32, TRIANGLE + [(0, 3)]),
    (168, SAME),
    (132, TRIANGLE + [(0, 3), (1, 4)]),
    (32, TRIANGLE + [(i, j) for i in range(3) for j in (3, 4)]),
]


def verify():
    sizes = Counter()
    projected = Counter()
    columns = defaultdict(Counter)
    table = {}
    for x in range(FULL + 1):
        graph = arrows(x)
        kind = score_type(graph)
        score = kind[:5]
        table[kind] = BY_SCORE.get(score, 0)
        sizes[score] += 1
        projected[score] += SIGNED.get(kind, 0)
        for j, (_, face) in enumerate(FACES):
            if graph.issuperset(face):
                columns[score][j] += 1
    assert sum(v for v, _ in FACES) == 511
    for score, size in sorted(sizes.items()):
        counts = [columns[score][i] for i in range(len(FACES))]
        print(score, size, *counts)
        assert sum(v * c for (v, _), c in zip(FACES, counts)) == 19 * size
    for j in range(len(FACES)):
        assert sum(columns[s][j] * BY_SCORE.get(s, 0) for s in sizes) == 456
    bad = sum(Fraction(projected[s] * columns[s][5], 24 * sizes[s]) for s in sizes)
    assert bad == Fraction(7, 6)
    print('mean within each score, same triangle vertex beats both outsiders', bad)
    check(table, 456, Fraction(511, 19))


if __name__ == '__main__':
    verify()
