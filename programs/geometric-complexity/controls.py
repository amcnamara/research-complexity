"""Small exact controls for CONTROL.md. Uses only the standard library."""

from itertools import combinations, product


def check_scores(n):
    vertices = list(product((0, 1), repeat=n))
    images = set()
    for mask in vertices:
        if not any(mask):
            continue
        active = [i for i in range(n) if mask[i]]
        pairs = list(combinations(active, 2))
        scores = []
        pinned = []
        for x in vertices:
            t = sum(x[i] for i in active)
            penalty = 2 * sum(x[i] * x[j] for i, j in pairs)
            value = t - penalty
            assert 1 - value == (1 - t) ** 2
            scores.append(value)
            if not mask[-1]:
                score = sum(x[i] * x[-1] for i in active) - penalty
                assert score == value if x[-1] else score <= 0
                pinned.append(score)
        assert max(scores) == 1
        if pinned:
            assert max(pinned) == 1

        # Evaluate the linear image of every cube corner on the singles.
        def image(z):
            return tuple((n + 1) * bit - sum(z) for bit in z)

        values = [sum(image(z)[i] for i in active) for z in vertices]
        assert values.count(max(values)) == 1
        assert vertices[values.index(max(values))] == mask
        images.add(image(mask))
    assert len(images) == 2**n - 1


def check_disks():
    faces = [(0, 1, 2), (0, 3, 6), (3, 4, 6), (0, 4, 6)]
    costs = {}
    for bits in product((0, 1), repeat=len(faces)):
        boundary = set()
        for chosen, face in zip(bits, faces):
            if chosen:
                boundary.symmetric_difference_update(combinations(face, 2))
        costs.setdefault(frozenset(boundary), []).append(sum(bits))
    for cycle, expected in [((0, 1, 2), 1), ((0, 3, 4), 3)]:
        assert costs[frozenset(combinations(cycle, 2))] == [expected]


def check_loop_actions():
    """Example 2.4 in Bartel and Dokchitser at p = 2, as described in GLN.md."""
    # Label the group by two-bit words and its three nontrivial characters by masks.
    def translate(g, i):
        return i ^ g if i < 4 else i

    def cosets(g, i):
        mask = 1 + i // 2
        return i ^ ((mask & g).bit_count() % 2)

    for action, common in [(translate, 2), (cosets, 0)]:
        for g in range(4):
            for h in range(4):
                for i in range(6):
                    assert action(g ^ h, i) == action(g, action(h, i))
            assert sorted(action(g, i) for i in range(6)) == list(range(6))
            assert sum(action(g, i) == i for i in range(6)) == (6 if not g else 2)
        assert sum(all(action(g, i) == i for g in (1, 2)) for i in range(6)) == common


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    for size in range(1, 8):
        check_scores(size)
    check_disks()
    check_loop_actions()
    print("Scores and cube images passed for n = 1..7. Disk costs and loop actions passed.")
