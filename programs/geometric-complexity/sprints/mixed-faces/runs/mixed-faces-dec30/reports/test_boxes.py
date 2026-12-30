"""Check the correlated-box and support arguments with small exact finite sets."""
from itertools import product
from math import prod


def rectangles():
    # Two labels, two sides and one bit on each side.
    all_sets = range(1, 16)
    boxes = []
    for left, right in product(all_sets, repeat=2):
        mask = sum(1 << (4*i+j) for i, j in product(range(4), repeat=2)
                   if left >> i & 1 and right >> j & 1)
        volume = mask.bit_count()
        assert volume == left.bit_count()*right.bit_count()
        assert 144 % volume == 0
        boxes.append((mask, volume, 144//volume))
    # alpha = 1/2. Score squared times a fixed factor is an integer.
    subs = {b: [(u, v) for u, v, _ in boxes if u & b == u] for b, _, _ in boxes}
    proper = checks = 0
    for s in range(1, 1 << 16):
        best = max(((s & b).bit_count()**2 * weight, v, b)
                   for b, v, weight in boxes)
        _, vol, b = best
        proper += vol < 16
        n = (s & b).bit_count()
        assert s.bit_count()**2 <= 16*vol and n > 0
        for u, v in subs[b]:
            assert (s & u).bit_count()**2 * vol <= v*n*n
            checks += 1
    print("boxes", len(boxes), "events", (1 << 16)-1,
          "proper choices", proper, "conditional bounds", checks)


def restricted_hits():
    # All supports on a one-bit product. Restricted row density times
    # the two side densities equals the unrestricted mass inside the box.
    checks = 0
    for a, b, row in product(range(1, 4), range(1, 4), range(16)):
        left = [i for i in range(2) if a >> i & 1]
        right = [j for j in range(2) if b >> j & 1]
        used = {(i, j) for i, j in product(left, right) if row >> (2*i+j) & 1}
        u = len({i for i, _ in used})
        v = len({j for _, j in used})
        assert (u+v)**2 >= 4*len(used)
        assert len(left)*len(right) >= 2*(len(left)+len(right)-2)
        checks += 1
    print("support checks", checks)


def exposed():
    # Nonmixed positions are X_{j1} and Y_{j1}. For the first k labels
    # add the segment from 0 to (1,1) on that pair. Include the mixed
    # unit cube. Maximize each perturbed price first on these factors.
    p, m, k = 3, 2, 2
    words = list(product((0, 1), repeat=m))
    choices = list(product((0, 1), words))
    signs = ((1, -2), (-3, 4))
    cube = tuple(product((0, 1), repeat=m*m))
    dot = lambda v: sum(x*y for x, y in zip(v, sum(signs, ())))
    # Use 32 times the unperturbed price, then the signed reading.
    maximizers = {}
    tied = 0
    for t in product(choices, repeat=p):
        def slope(side, q):
            adjustment = sum(q[i]*(signs[i][0] if side == 0 else signs[0][i])
                             for i in range(m))
            return 32*(2*q[0]-1)-adjustment
        w = [slope(side, q) for side, q in t[:k]]
        vertices = [(sum(d*c for d, c in zip(v, w))+dot(z), v, z)
                    for v, z in product(product((0, 1), repeat=k), cube)]
        value, v, z = max(vertices)
        assert sum(score == value for score, _, _ in vertices) == 1
        assert v == tuple(q[0] for _, q in t[:k])
        assert z == (1, 0, 0, 1)
        maximizers[v] = maximizers.get(v, 0)+1
        for j, x, y in product(range(p), words, words):
            side, q = t[j]
            loss = sum(a != b for a, b in zip((x, y)[side], q))
            reading = tuple(x[a]*y[b] - (q[a]*y[b] if side == 0 else x[a]*q[b])
                            for a, b in product(range(m), repeat=2))
            delta = dot(reading)
            assert 32*loss >= abs(delta)
            assert (32*loss == delta) == (loss == 0)
            tied += loss == 0
    assert len(maximizers) == 2**k
    assert set(maximizers.values()) == {len(choices)**p // 2**k}
    assert tied == prod([len(choices)**p, p, 2**m])
    print("tests", len(choices)**p, "translates", len(maximizers),
          "winning incidences", tied)


if __name__ == "__main__":
    rectangles()
    restricted_hits()
    exposed()
