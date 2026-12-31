"""Fixed price certificates for the comparison in SPRINT.md. No optimization."""
from itertools import combinations


def test_patches(n):
    # Bit zero is the anchor. Coordinates are encoded as nonempty bit sets.
    singles = tuple(1 << i for i in range(n))
    pairs = tuple(i | j for i, j in combinations(singles, 2))
    coords = singles + pairs
    support = [tuple(c for c in coords if c & z == c) for z in range(1 << n)]
    spoke = (1 | 2, 1 | 4)
    flip = 2 | 4
    exact = wrong = third = 0
    for x in range(0, 1 << n, 2):
        for bad in (False, True):
            signs = {c: (1 if c in support[x] else -1) for c in coords if c & 1 == 0}
            w = {c: s * (4 if c in singles else 2) for c, s in signs.items()}
            if bad:
                w[flip] = -signs[flip]
            q = sum(w[c] for c in support[x])
            positive = sum(t for t in w.values() if t > 0)
            assert positive == q + int(bad)
            w[1] = q
            reps = set()
            for rev in (False, True):
                for i in singles[1:]:
                    w[i | 1] = -positive - 5
                w[spoke[rev]] += 1
                # An added segment changes the exposed representative in this patch.
                assert w[spoke[rev]] > w[spoke[not rev]]
                reps.add(tuple(int(c in support[x]) + 2 * (c == spoke[rev]) for c in coords))
                assert all(w[c] != 0 for c in coords if c != 1)
                assert sum(max(w[c], 0) for c in coords if c != 1) == positive
                assert sum(w[c] for c in support[1]) == sum(w[c] for c in support[x]) == q
                for z in range(1 << n):
                    if z not in (x, 1):
                        assert sum(w[c] for c in support[z]) <= q - 3
                        third += 1
                # At the published comparison only, move the anchor to either side.
                for delta in (-1, 0, 1):
                    signed = max(q + delta, positive)
                    assert (signed - q - max(delta, 0)) == int(bad and delta <= 0)
                if bad:
                    wrong += 1
                else:
                    assert {c for c in coords if c != 1 and w[c] > 0} == set(support[x])
                    exact += 1
            assert len(reps) == 2
            assert len({tuple(v % 2 for v in vec) for vec in reps}) == 1
    return exact, wrong, third


def test_directions(n):
    # The oriented jump has +1 at the anchor and no other positive coordinate.
    singles = tuple(1 << i for i in range(n))
    coords = singles + tuple(i | j for i, j in combinations(singles, 2))
    supports = [{c for c in coords if c & word == c} for word in range(1 << n)]
    found = {(a, b) for a in range(1, 1 << n, 2) for b in range(0, 1 << n, 2)
             if supports[a] - supports[b] == {1}}
    assert found == {(1, b) for b in range(0, 1 << n, 2)}
    return len(found)


def controls():
    for t in range(-10, 11):
        assert max(0, t, 2 * t) == 2 * max(0, t)
    for d in range(1, 9):
        residues = {tuple((v // 3 ** j) % 3 % 2 for j in range(d)) for v in range(3 ** d)}
        assert len(residues) == 2 ** d
    # The published four-cycle matching control has additive incidence vectors.
    for a, b in ((0, 1), (1, 0)):
        labels = (0b1001, 0b0110)
        corners = [labels[i] | (labels[j] << 4) for i in (a, b) for j in (a, b)]
        assert len(set(corners)) == 4
        assert corners[0] ^ corners[1] ^ corners[2] ^ corners[3] == 0
    print("invisible terms and independent four-cycle choices checked")


if __name__ == "__main__":
    counts = [test_patches(n) for n in range(3, 10)]
    print("anchor walls:", sum(test_directions(n) for n in range(3, 10)))
    print("exact, wrong, third-word checks:", tuple(map(sum, zip(*counts))))
    controls()
