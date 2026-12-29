"""Small finite checks of hashed partial states and exterior compatibility."""
from functools import lru_cache
from itertools import product


def dot(x, y):
    return (x & y).bit_count() & 1


def members(n):
    return tuple(i for i in range(n.bit_length()) if n >> i & 1)


def affine(mask):
    points = set(members(mask))
    origin = min(points)
    for value in tuple(points):
        points |= {x ^ value ^ origin for x in points}
    return points


H = (0, 1, 6, 7)  # Last two coordinates agree on three parallel edges.
KEYS = range(8)   # All single binary functionals, including zero.


@lru_cache(None)
def leaf(mask, shift):
    # Group by parity and short value. Keep the two possibilities
    # for each original coordinate inside each occupied bucket.
    actual = {}
    for h in H:
        values = {dot(x, h ^ shift) for x in members(mask)}
        if len(values) == 1:
            actual[h] = values.pop()
    tables = []
    for k in KEYS:
        cells = {}
        for h, c in actual.items():
            key = dot(k, h), c
            cells.setdefault(key, set()).add(h)
        rows = []
        for (short, c), hs in cells.items():
            offer = tuple({h >> i & 1 for h in hs} for i in range(3))
            rows.append((short, c, offer))
        tables.append(rows)
    return actual, tables


@lru_cache(None)
def merged(a, b):
    # The parent has one state. Require parity one. Equal short
    # values and bitwise consistency overestimate equality.
    return tuple(any(x == y and c != d and all(i & j for i, j in zip(u, v))
                     for x, c, u in A for y, d, v in B) for A, B in zip(a, b))


def freeze(tables):
    return tuple(tuple((k, c, tuple(map(frozenset, sets))) for k, c, sets in t)
                 for t in tables)


def pairs():
    data = {}
    for m, b in product(range(1, 256), (0, 2)):
        exact, tables = leaf(m, b)
        data[m, b] = exact, freeze(tables)
    small = rescued = large = positives = odd = 0
    for m, n in product(range(1, 256), repeat=2):
        compatible = bool(affine(m) & affine(n))
        positives += compatible
        actual = answer = False
        for b in (0, 2):
            left, a = data[m, b]
            right, c = data[n, b]
            witness = any(left[h] != right[h] for h in left.keys() & right.keys())
            seen = merged(a, c)
            assert not witness or all(seen)
            if max(len(left), len(right)) <= 2:
                small += 1
                assert witness == all(seen)
            rescued += any(seen) and not all(seen)
            large += all(seen) and not witness
            actual |= witness
            answer |= all(seen)
            odd += witness
        assert actual == (not compatible)
        assert not actual or answer
    assert rescued
    print("masks", 255**2, "positive", positives, "shifted odd", odd,
          "small tables", small, "rescued", rescued, "outside false alarms", large)


def cuts():
    # K3,3 with variable triples on the left and parity triples on the right.
    stars = [sum(1 << (3*i+j) for j in range(3)) for i in range(3)]
    stars += [sum(1 << (3*i+j) for i in range(3)) for j in range(3)]
    def violations(z):
        # Two independent coordinates on the parity side.
        left = sum(dot(z, v) << i for i, v in enumerate(stars[:3]))
        right = 0
        for j in range(3):
            right |= dot(z, (1 << j) | (8 << j)) << (2*j)
            right |= dot(z, (1 << j) | (64 << j)) << (2*j+1)
        return left | (right << 3)
    image = tuple(map(violations, range(512)))
    g = image.count(0).bit_length()-1
    assert g == 2
    full = len(set(image)).bit_length()-1
    spaces = [range(512), [0]]
    for i in (1, 3, 7, 23, 123, 255, 341):
        spaces.append([z for z in range(512) if dot(z, i) == 0])
        spaces.append([z for z in range(512) if dot(z, i) == dot(z, 511) == 0])
    checked = 0
    for s in range(1, 63):
        boundary = 0
        rows = 0
        for i in members(s):
            boundary ^= stars[i]
            rows |= 1 << i if i < 3 else 3 << (3+2*(i-3))
        for space in spaces:
            loss = full - (len({image[z] for z in space}).bit_length()-1)
            valid = [z for z in space if image[z] & rows == 0]
            live = len({z & boundary for z in valid}).bit_length()-1
            assert 3*(live + loss + 2*g) >= boundary.bit_count()
            # Direct semantic version of the stronger comparison with full cut.
            whole = len({z & boundary for z in range(512) if image[z] & rows == 0})
            assert live + loss + g >= whole.bit_length()-1
            checked += 1
    print("cut and subspace pairs", checked)


if __name__ == "__main__":
    pairs()
    cuts()
