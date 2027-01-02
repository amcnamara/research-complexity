"""Two-pin copy packing. Local checks on r=3, R=9 with shorter fields."""
from itertools import product
from math import comb
from random import Random

from window import pairs, padding, multiplier, decode, reading


r, R = 3, 9
D = comb(3*R, 2)
old = range(3*r)
protected = range(3*r+2)
pins = (15, 16)
neutral = sorted(set(range(3*R))-set(protected)-set(pins))
edges = list(pairs(range(3*R)))
target = D-1-len(protected)-comb(len(protected), 2)


def witness():
    # Integer independence certificate by reduction modulo 101.
    # Take a fixed sample of allowed masks and record distinct leading edges.
    rng = Random(182)
    pivots, masks = {}, []
    for _ in range(1800):
        head = ([rng.choice(pins)] if rng.randrange(2) else list(pins))
        if len(head) == 1 and rng.randrange(4):
            head.append(rng.choice(protected))
        mask = set(head+rng.sample(neutral, R-len(head)))
        row = [int(i in mask and j in mask) for i, j in edges]
        for k in range(D):
            if row[k] == 0:
                continue
            if k not in pivots:
                pivots[k] = row
                masks.append(mask)
                break
            prev, coeff = pivots[k], row[k]
            for j in range(k, D):
                row[j] = (row[j]*prev[k]-prev[j]*coeff) % 101
        if len(masks) == target:
            break
    assert len(masks) == len(pivots) == target
    return masks


def check_face(masks):
    tests = 0
    for j, a in product(range(R+1), range(3)):
        val = j*j+((2*r-1)*a-2*r)*j+r*r*((a-1)*(a-2)//2)
        assert val >= 0
        assert (val == 0) == ((a, j) in [(0, r), (1, 0), (1, 1), (2, 0)])
    queries = [{i for i in old if k >> i & 1} | {9+j for j in range(c)} | set(pins)
               for k, c in product(range(512), range(3))]
    for mask in masks:
        assert len(mask) == R
        for sub in queries:
            assert len(mask & sub) in (1, 2)
            tests += 1
    return tests


def check_bands(masks):
    rng = Random(503)
    d, w = comb(3*r, 2), 4
    mid = w+2*r+(8*d-1).bit_length()+2
    b = (2*D-1).bit_length()
    span = 2*b+5
    grid = 1 << (mid+span)
    plus, minus = multiplier(r)
    E = plus-minus
    fields = [{e: (5, 5) for e in pairs(old)},
              {e: (9+int(e[1] < 3), 9) for e in pairs(old)},
              {e: (rng.randrange(16), rng.randrange(16)) for e in pairs(old)}]
    top = [padding(r, R, f) for f in fields]
    assert any(a < c for a, c in top[-1].values())
    assert all(max(a, c) < 1 << (mid-1) for f in top for a, c in f.values())

    def background(n):
        arr = dict.fromkeys(edges, 0)
        for mask in masks:
            z = rng.randrange(1 << max(n-b, 0))
            for e in pairs(mask):
                arr[e] += z
        cancel = {e: rng.randrange(1 << max(n-1, 0)) for e in edges}
        return arr, cancel

    count = 0
    for low in range(span+1):
        values, names = {}, {}
        for copy in range(4):
            lo, lc = background(low)
            hi, hc = background(span-low)
            for f, src in zip(top, fields):
                raw = {}
                for e, (a, c) in f.items():
                    same = lc[e]+(hc[e] << (low+mid))
                    first = same+lo[e]+(a << low)+(hi[e] << (low+mid))
                    second = same+(c << low)
                    assert 0 <= min(first, second) <= max(first, second) < grid
                    raw[e] = first, second
                arr = decode(raw)
                signed = decode(f)
                for e, v in arr.items():
                    assert v % (1 << low) == lo[e]
                    assert v >> low == signed[e]+(hi[e] << mid)
                assert names.setdefault(tuple(raw.values()), copy) == copy
                assert values.setdefault(tuple(arr.values()), copy) == copy
                for s, t in product(range(2), repeat=2):
                    sub = {i for i in old if rng.randrange(2)}
                    test = sub | set(pins) | set(range(9, 9+1+s-t))
                    before = reading(r, decode(src), sub, s, t)
                    after = reading(R, arr, test)
                    assert after*r*(r-1) == (1 << low)*E*R*(R-1)*before
                    count += 1
    return count


def check_omissions():
    # Exhaust the undirected conflict graphs on five copies.
    n, total = 5, 0
    tags = list(pairs(range(n)))
    for graph in range(1 << len(tags)):
        conflicts = [e for k, e in enumerate(tags) if graph >> k & 1]
        size = max(bits.bit_count() for bits in range(1 << n)
                   if all(not (bits >> i & 1 and bits >> j & 1)
                          for i, j in conflicts))
        assert n*n <= size*(n+2*len(conflicts))
        total += 1
    return total


if __name__ == "__main__":
    family = witness()
    print("Independent backgrounds", len(family), "of", D)
    print("Designated ties", check_face(family))
    print("Band readings", check_bands(family))
    print("Conflict graphs", check_omissions())
