"""Tree parity automaton and matching witnesses, exact integer checks."""
from itertools import permutations, product
from random import Random


def inorder(h, r=1):
    if not h:
        return [r]
    return inorder(h-1, 2*r) + [r] + inorder(h-1, 2*r+1)


def accepts(word):
    layer = [(True, None, word[j:j+2]) for j in range(0, len(word), 2)]
    while len(layer) > 1:
        above = []
        for (ok, l, p), (other, r, z) in zip(layer[::2], layer[1::2]):
            check = all(row is None or row[1] == row[0] ^ p[0] for row in [l,r])
            above.append((ok and other and check, p, z))
        layer = above
    ok, root, end = layer[0]
    return ok and root[1] == 0 and end == (0, 0)


def encode(x, h):
    pairs = [(x[j], x[j] ^ x[j//2] if j != 1 else 0) for j in inorder(h)]
    return tuple(a for p in pairs+[(0, 0)] for a in p)


valid = {encode(dict(enumerate(x, 1)), 2) for x in product(range(2), repeat=7)}
assert len(valid) == 128
for word in product(range(2), repeat=16):
    assert accepts(word) == (word in valid)


def witness(pos, h, root=1):
    if h <= 2:
        return (min(pos[root], pos[2*root]), [(root, 2*root)])
    children = sorted(witness(pos, h-2, 4*root+k) for k in range(3))
    t, pairs = children[1]
    # Pick endpoint in the prefix of the earlier subtree and a suffix
    # endpoint of the later subtree. Neither ancestor path enters the middle.
    a = min(children[0][1][0], key=pos.get)
    b = max(children[2][1][0], key=pos.get)
    assert pos[a] <= t < pos[b]
    while pos[a] <= t < pos[b]:
        if a > b:
            v, a = a, a//2
        else:
            v, b = b, b//2
    return t, pairs+[(v//2, v)]


def check(order, h):
    pos = {v: i for i, v in enumerate(order)}
    t, pairs = witness(pos, h)
    assert len(pairs) == (h+1)//2
    assert len({x for p in pairs for x in p}) == 2*len(pairs)
    for a, b in pairs:
        assert a == b//2 and (pos[a] <= t) != (pos[b] <= t)


for order in permutations(range(1, 8)):
    check(order, 2)
rng = Random(20261220)
for h in range(3, 11):
    order = list(range(1, 2**(h+1)))
    for _ in range(100):
        rng.shuffle(order)
        check(order, h)
print("65536 words, 128 accepted, 5040 small orders and 800 larger orders")
