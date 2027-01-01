"""Integer controls for the finite menu bound and the chain dictionary ceiling."""
from itertools import combinations, product
from math import comb


def simplex(r, h):
    # Payload indices occupy the low bits, group-code indices the high bits.
    d = 0
    while comb(d, d//2) < r:
        d += 1
    code = [sum(1 << t for t in c) for c in combinations(range(d), d//2)][:r]
    n = r*h
    labels = {}
    for i in range(r):
        for s in range(1, 1 << h):
            mask = (code[i] << h) | ((1 << h)-1-s)
            # Pull the zero slacks back to the ordinary simplex vertices.
            image = sum(1 << j for j in range(n)
                        if (code[j//h] & code[i]) == code[i]
                        and not ((mask >> (j % h)) & 1))
            assert image == s << (i*h)
            assert mask not in labels
            labels[mask] = i, image, (-1)**(s.bit_count()-1)
    assert (1 + ((1 << h)-1))**r == 1 << n
    faces = local = 0
    for g in range(1, 1 << n):
        # On a simplex, joins are unions. The coefficient of a join in
        # 1 minus the product of the deficits is the alternating face sign.
        values = [0]*r
        signs = []
        for i, image, sign in labels.values():
            if image & g == image:
                values[i] += sign
                if image == g & (((1 << h)-1) << (i*h)):
                    signs.append(sign)
        assert 1 in values
        assert values == [int(bool((g >> (i*h)) & ((1 << h)-1))) for i in range(r)]
        factor = (-1)**(len(signs)-1)
        for sign in signs:
            factor *= sign
        assert factor == (-1)**(g.bit_count()-1)
        faces += 1
    # g is the exact negative coordinate set on the affine hyperplane.
    # Each pattern avoiding the local vertex occurs arbitrarily close to it.
    for j in range(n):
        for g in range(1 << n):
            if (g >> j) & 1:
                continue
            got = sum(sign for i, image, sign in labels.values()
                      if i == j//h and (g & image) == g)
            assert got == int(g == 0)
            local += 1
    return faces, local


def chains():
    total = 0
    for p in range(2, 6):
        for q in range(p, 6):
            for step in range(1, p+1):
                messages = set()
                for tags in product(range(1, p+1), repeat=q):
                    tested = tuple(tuple(t <= j for t in tags) for j in range(step, p, step))
                    offsets = tuple((t-1) % step for t in tags)
                    decoded = tuple(step * sum(not row[i] for row in tested) + offsets[i] + 1
                                    for i in range(q))
                    assert decoded == tags
                    messages.add((tested, offsets))
                    total += 1
                assert len(messages) == p**q
    return total


if __name__ == "__main__":
    tests = [simplex(r, h) for r in range(1, 6) for h in range(1, 6) if 2 <= r*h <= 12]
    print("simplex controls", len(tests), "faces", sum(t[0] for t in tests),
          "local sign patterns", sum(t[1] for t in tests))
    print("tag messages", chains())
