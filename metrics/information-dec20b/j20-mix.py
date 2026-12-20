"""Exact finite checks for j20-mix. Run with python3.13 -B."""
from itertools import permutations, product
from math import prod


def maps(z):
    x, y = z
    return z, (1 - x, 0), (0, 1 - y)


zero, xonly, yonly, bad = (0, 0), (1, 0), (0, 1), (1, 1)
corners = zero, xonly, yonly
pairs = corners + (bad,)
perms = tuple(permutations(range(3)))
ordered = {z: tuple(tuple(maps(z)[j] for j in p) for p in perms) for z in pairs}
for z in corners:
    assert set(ordered[z]) == set(permutations(corners))
assert all(bad in col for col in ordered[bad])


def score(word):
    # First site pinned to 00. Remaining clique uses k=1.
    tail = word[1:]
    mask = sum(x for x, _ in tail)
    cross = sum(x * y for i, (x, _) in enumerate(tail)
                for j, (_, y) in enumerate(tail) if i != j)
    return -sum(word[0]) - 10 * (mask - 1)**2 - sum(y for _, y in tail) + cross


words = tuple(product(pairs, repeat=4))
assert max(map(score, words)) == 0
face = {w for w in words if score(w) == 0}
assert len(face) == 12 and all(bad not in w for w in face)
# Check the expanded score has no interaction exceeding the permitted scopes.
values = [score(tuple((i >> j & 1, i >> (j + 1) & 1)
                      for j in range(0, 8, 2))) for i in range(256)]
for j in range(8):
    for i in range(256):
        if i >> j & 1:
            values[i] -= values[i ^ (1 << j)]
for i, v in enumerate(values):
    if v:
        assert i.bit_count() <= 2 and all((i >> j & 3) != 3 for j in range(0, 8, 2))

weights = {zero: 2, xonly: 3, yonly: 7, bad: 0}
total = 0
for word in words:
    plain = edited = pinned = 0
    for cols in product(*(ordered[z] for z in word)):
        rows = tuple(zip(*cols))
        if all(row in face for row in rows):
            plain += 1
        if all((zero,) + row[1:] in face for row in rows):
            edited += 1
            pinned += word[0] in corners
    # Changing the slots destroys the prohibition at the changed vertex.
    assert plain == 0
    assert edited == 288 * (bad not in word[1:])
    assert pinned == 288 * (bad not in word)
    total += pinned * prod(weights[z] for z in word)
assert total == 288 * 12**4

# Separate indicator tests for every forbidden letter of a three-bit parity law.
triples = tuple(product((0, 1), repeat=3))
invalid = tuple(t for t in triples if sum(t) % 2)
for t in triples:
    for u in invalid:
        bits = int(t[0] == u[0]), int(t[1:] == u[1:])
        assert (bad in maps(bits)) == (t == u)
print("12 maximizers. 256 words x 1296 schedules. 0 unedited hits.")
print("288 per valid word after edits and pins. Biased numerator", total)
print("32 parity obstruction tests passed.")
