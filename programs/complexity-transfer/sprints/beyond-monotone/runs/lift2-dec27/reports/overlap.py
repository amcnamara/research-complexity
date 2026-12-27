"""Exhaustive finite control for the supervisor's overlapping test argument."""
from itertools import product


def experiment(flag):
    # Circulant graph, ordered offsets +1,+2,-1,-2. Charge only the flag leaf.
    n = 128
    leaf = [1, 2, n - 1, n - 2]
    terminal = [i for i in range(4) if i != flag]
    inward = [1 << (1 << (i ^ 2)) for i in range(4)]
    switches = {j: (leaf[i], inward[i], 0)
                for j, i in enumerate(terminal)}
    base = [1] * n
    base[0] = sum(1 << a for a in range(16) if a.bit_count() % 2 == 0)
    base[leaf[flag]] = inward[flag]
    # The real context shared by the three tests is the central even parity word.
    # Distant padding uses smaller, nonaffine words with the same relevant entry.
    pool = {}
    for j, t in product(range(3), range(12)):
        p = 4 + 12*j + t
        q = p + 52
        base[q] = 1 | (1 << 3) | (1 << 5)
        pool[j, t] = p, 1 << (1 << ((j + t) % 4)), q
    terms = [(j, *s) for j, s in switches.items()]
    terms += [(j, *s) for (j, t), s in pool.items()]

    def score(word):
        signed = 0
        for j, p, bit, q in terms:
            signed += (j + 1) * (bool(word[p] & bit) ^ bool(word[q] & (1 << 3)))
        return sum(mask.bit_count() for mask in word), signed

    def enable(word, s):
        p, bit, _ = s
        assert word[p] == 1
        word[p] |= bit

    initial = score(base)
    broken = base.copy()
    _, _, q = pool[0, 0]
    broken[q] = 1
    before = score(broken)
    enable(broken, pool[0, 0])
    assert score(broken)[1] - before[1] == 1  # desired signed change is -1

    by_level = {}
    imbalanced = set()
    collisions = set()
    prior = {}
    for x, u in product(range(8), range(10)):
        word = base.copy()
        for j in range(3):
            if (x >> j) & 1:
                enable(word, switches[j])
        if x.bit_count() == 1:
            imbalanced.add(score(word))
        for j, t in product(range(3), range(3 + u)):
            if t < 3 and (j == t or not ((x >> t) & 1)):
                continue
            enable(word, pool[j, t])
        if x:
            # Alice uses the flag edge and one enabled spoke, zero elsewhere.
            choice = terminal[(x & -x).bit_length() - 1]
            selected = (1 << flag) | (1 << choice)
            row = [1] * n
            row[0] = 1 << selected
            for i in (flag, choice):
                row[leaf[i]] = inward[i]
            assert all(a & b for a, b in zip(row, word))
        else:
            # Bob slopes one on all four spokes, zero elsewhere, all offsets zero.
            for p, w in enumerate(word):
                slope = 15 if not p else 1 << (leaf.index(p) ^ 2) if p in leaf else 0
                assert all((a & slope).bit_count() % 2 == int(p == leaf[flag])
                           for a in range(16) if (w >> a) & 1)
        z = x.bit_count() + u
        f = score(word)
        assert f == (initial[0] + 3*z, initial[1] - 6*z)
        assert f == by_level.setdefault(z, f)
        if z == 2:
            # A single extra test jointly reading two moving leaves spoils this placement.
            collisions.add(f[1] + int(all(word[p] & bit for p, bit, _ in
                                         (switches[0], switches[1]))))
        for xx, uu in [(x, u-1)] + [(x ^ (1 << j), u) for j in range(3) if x >> j & 1]:
            if uu >= 0:
                assert all(not (a & ~b) for a, b in zip(prior[xx, uu], word))
        prior[x, u] = word
    assert len(imbalanced) == 3 and len(collisions) == 2
    assert len(by_level) == 13
    # Shift the address on every physical edge, using the same bit at both ends.
    # For each moving vertex only the designated port may now vary.
    moving = {p: bit for _, p, bit, _ in terms}
    for seed in range(4):
        masks = [0] * n
        for i, j in product(range(n), range(2)):
            if (17*i + 7*j + seed) % 5 < 2:
                masks[i] |= 1 << j
                masks[(i + j + 1) % n] |= 1 << (j + 2)

        def shift(i, w):
            return sum(1 << (a ^ masks[i]) for a in range(16) if (w >> a) & 1)

        hidden = [shift(i, moving.get(i, 1)) for i in range(n)]
        fixed = [shift(i, w) & ~hidden[i] for i, w in enumerate(base)]
        for word in prior.values():
            shifted = [shift(i, w) for i, w in enumerate(word)]
            assert [w & ~h for w, h in zip(shifted, hidden)] == fixed
            assert [shift(i, w) for i, w in enumerate(shifted)] == word
    return len(prior)


if __name__ == "__main__":
    print("Promised words with balanced scores", sum(experiment(f) for f in range(4)))
