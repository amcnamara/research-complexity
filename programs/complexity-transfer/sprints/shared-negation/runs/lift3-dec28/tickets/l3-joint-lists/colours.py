"""Adverse tests for the count table in counts.md, on 8 independent edges."""
from itertools import product

# Small fixed weights separate all allowable vectors for one total.
# Test collisions modulo the color count below, not the existence proof.
g, u, size = 4, 2, 2
n = g * size
weights = (1, 2, 3, 4)
groups = [range(i * size, i * size + size) for i in range(g)]


def colour(caps, names):
    return sum(a * b for a, b in zip(weights, caps)) % names


def admissible(pins, H, names):
    # Explicit prefix transitions with full paths kept as a check.
    paths = {(0, 0, ())}
    for w, low in zip(weights, pins):
        paths = {(t + c, (z + w*c) % names, p + (c,))
                 for t, z, p in paths for c in range(low, size + 1)
                 if t + c <= H}
    records = [(z, p) for t, z, p in paths if t == H]
    assert records and all(z == colour(p, names) for z, p in records)
    return records


def evaluate(word):
    # -1 denotes open. Bits of a retained set encode permitted values.
    rank = word.count(-1) // u
    H = n - u*rank
    pins = [sum(word[e] >= 0 for e in group) for group in groups]
    # At slack at most one, two vectors differ by a unit transfer.
    records = admissible(pins, H, g)
    assert len(dict(records)) == len(records)
    lists = {}
    for z, caps in records:
        kept = []
        for e, value in enumerate(word):
            i = e // size
            others = sum(word[k] < 0 for k in groups[i] if k != e)
            zero = value != 1
            one = value != 0 and others >= size - caps[i]
            bits = int(zero) + 2*int(one)
            assert bits and (value < 0 or bits == 1 << value)
            kept.append(bits)
        assert kept.count(3) <= u
        lists[z] = kept
    return rank, lists


def check():
    cases = {word: evaluate(word) for word in product((-1, 0, 1), repeat=n)}
    transitions = lives = 0
    for word, (r, lists) in cases.items():
        lives += len(lists)
        for e, v in enumerate(word):
            if v == -1:
                continue
            r2, above = cases[word[:e] + (-1,) + word[e+1:]]
            if r2 != r:
                continue
            transitions += 1
            for z, retained in lists.items():
                assert z in above
                assert all(a & ~b == 0 for a, b in zip(retained, above[z]))
    bad = admissible([1, 0, 0, 0], 2, g - 1)
    assert len(set(z for z, _ in bad)) < len(bad)
    print(len(cases), "words", lives, "live", transitions,
          "equal-rank refinements, smaller color range collides")


if __name__ == "__main__":
    check()
