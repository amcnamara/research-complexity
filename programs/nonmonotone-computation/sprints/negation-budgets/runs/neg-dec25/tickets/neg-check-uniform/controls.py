"""Adverse examples for the uniform CHECK. Run at repository root without -O."""
from io import BytesIO
from itertools import islice, product
from math import isqrt
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from replay import extract


def crossing_masks(n, edges):
    """An odd union of components is exactly an odd cut with no selected crossing."""
    # Use the complement to omit the last vertex.
    for part in range(1 << (2*n-1)):
        if part.bit_count() % 2:
            yield sum(1 << i for i, (x, y) in enumerate(edges)
                      if ((part >> x) ^ (part >> (n+y))) & 1)


def shear(letter, z, x, y):
    # Explicit formulas, also on composite tori.
    nx, ny = [(x, y), (x+y, y), (x+y+1, y), (x, y+x), (x, y+x+1),
              (x-y, y), (x-y-1, y), (x, y-x), (x, y-x-1)][letter]
    return nx % z, ny % z


def moves(pal):
    tests = 0
    for z in (1, 2, 3, 4, 6):
        for h in range(4):
            for letters in product(range(9), repeat=h):
                word = sum(letter * 9**j for j, letter in enumerate(letters))
                for x, y in product(range(z), repeat=2):
                    a, b = x, y
                    for letter in letters:
                        a, b = shear(letter, z, a, b)
                    assert pal.move(word, h, z, x, y) == (a, b)
                    for letter in reversed(letters):
                        inv = (letter + 4 if letter <= 4 else letter - 4) if letter else 0
                        a, b = shear(inv, z, a, b)
                    assert (a, b) == (x, y)
                    tests += 1
    # The state permutation (0 1) is not a translation mod 3. Different
    # starting states can use different ports to realize the same shuffle.
    s, h, z = 3, 2, 4
    swap = (1, 0, 2)
    assert len({(a - i) % s for i, a in enumerate(swap)}) > 1
    for word in range(9**h):
        for pt in range(z*z):
            image = pal.move(word, h, z, *divmod(pt, z))
            for a in range(s):
                shift = (swap[a] - a) % s
                assert pal.image(s, h, z, s*pt+a, s*word+shift) == (
                    (z*image[0] + image[1]) * s + swap[a])
    return tests


def project(pal):
    """Use the first nontrivial block with two states and two colors."""
    spec = (2, 0, 1)
    assert spec not in pal.layout(95) and spec in pal.layout(96)
    split = list(pal.split_edges(*spec))
    assert len(set(split)) == len(split) == 12
    assert (6, 12) == pal.counts(*spec)
    cuts = set(crossing_masks(6, split))
    base = list(product(range(2), repeat=2))
    original = set(crossing_masks(2, base))
    # Turn on the internal paths. All sixteen unsplit subgraphs must
    # give the same EVEN result as the split subgraph, including isolates.
    for mask in range(16):
        lifted = 0
        for i, (x, y) in enumerate(split):
            if 2 in (x % 3, y % 3) or mask >> base.index((x//3, y//3)) & 1:
                lifted |= 1 << i
        assert all(c & lifted for c in cuts) == all(c & mask for c in original)
    # Enumerate matchings without using the color rule.
    support = 0
    for edges in range(1 << len(split)):
        if edges.bit_count() != 6:
            continue
        if all(len({pair[side] for i, pair in enumerate(split) if edges >> i & 1}) == 6
               for side in range(2)):
            assert all(c & edges for c in cuts)
            for i in range(len(split)):
                if edges >> i & 1:
                    assert not all(c & (edges ^ (1 << i)) for c in cuts)
            support |= edges
    assert support == (1 << len(split)) - 1
    return split


def stream(src, pairs, edges, width, bits, masks):
    """Evaluate every record on a packed set of assignments. Check all nodes."""
    m = len(edges)
    n = m + 1
    shape = src.Shape(n, m, 1, width, bits)
    cuts = set(crossing_masks(pairs, edges))
    valid = [all(x & c for c in cuts) for x in range(1 << m)]
    full = (1 << len(masks)) - 1
    def packed(fn):
        return sum(int(fn(x)) << i for i, x in enumerate(masks))

    wires = [packed(lambda x: (x >> i) & 1) for i in range(n)]
    answers = []
    with patch.object(src, "seed_pairs", lambda e: pairs), \
         patch.object(src, "core_edges", lambda e, t: iter(edges)):
        for op, *args in src.compiled(shape):
            assert all(0 <= i < len(wires) for i in args)
            if op == "not":
                (j,) = args
                answers.append(wires[j])
                out = full ^ wires[j]
            elif op in ("one", "zero"):
                assert not args
                out = full if op == "one" else 0
            else:
                assert op in ("and", "or")
                i, j = args
                out = wires[i] & wires[j] if op == "and" else wires[i] | wires[j]
            wires.append(out)
        assert len(wires) - n == src.count(shape)
    # Derive the last wire of every node by enumerating erasure strings,
    # including those with leading zeros, and recomputing the clipped predicate.
    v = 2 * pairs
    signed = v * (4*v*v + 6*v + 1)
    end = n + 2
    core = (1 << m) - 1
    nodes = 0
    for lower in range(0, (1 << bits)*width, width):
        for depth in reversed(range(width+1)):
            for erased in product(range(m), repeat=depth):
                keep = core
                for j in erased:
                    keep &= ~(1 << j)
                end += 2*m*m + (1 if depth == width else signed + 2)
                def want(x):
                    y = x & keep
                    k = y.bit_count()
                    return k >= lower + width - depth or (k >= lower and valid[y])
                assert wires[end-1] == packed(want)
                nodes += 1
    assert len(answers) == bits
    for j, answer in enumerate(reversed(answers)):
        assert answer == packed(lambda x: ((x & core).bit_count() // width >> j) & 1)
    assert wires[-1] == packed(lambda x: (x >> m) and valid[x & core])
    return len(masks), nodes, len(wires) - n


def price(src, pal):
    nchecks = 0
    for q in range(10, 17):
        k = 1 << q
        gap = 8*(q+1)
        first = (k // gap + 1)*gap
        for l in (k, first, 2*k-1):
            for side in (-1, 0, 1):
                n = (1 << l) + side
                shape = src.schedule(n)
                ell = l - int(side < 0)
                p = 0
                while 1 << (p+1) <= ell:
                    p += 1
                nchecks += 1
                if p < 10:
                    assert shape is None
                    continue
                b, t, d = 4**p, 6*2**p-5, ell//(8*p+8)
                m = b*d - ((b*d-1) % t) - 1
                e = m // t
                assert (shape.bits, shape.width, shape.e, shape.copies) == (2*p, d, e, t)
                assert m < b*d <= m+t
                # Independently compute the number of pairs. Each link path
                # removes three pairs per internal gap relative to K2 fillers.
                pairs = e
                for s in range(1, e.bit_length()+1):
                    for h in range(e.bit_length()+1):
                        r = s*9**h
                        area = e // ((1 << (s+h+1))*s*(5*r-4))
                        z = isqrt(area)
                        pairs -= 3*(r-1)*s*z*z
                v = 2*t*pairs
                assert 0 < v == shape.vertices <= 2*m
                value = 2*m*m + 1
                for _ in range(d):
                    value = m*value + 2*m*m + v*(4*v*v+6*v+1) + 2
                charge = 2 + b*value + 2*m*m + (4*b-4+2*p) + 2*b + n-m
                assert src.count(shape) == charge <= 2*n
                if side == 0 and l == k:
                    # Probe the actual compiler with wire numbers beyond machine ints.
                    assert list(islice(src.gates(n), 6)) == [
                        ("zero",), ("one",), ("and", n, n+1), ("or", n+2, n),
                        ("and", n, n), ("or", n+4, n)]
                    if q == 10:
                        first_copy = list(pal.seed_edges(e))
                        prefix = list(islice(src.graph(n), 2*e))
                        assert len(set(first_copy)) == e
                        assert prefix == first_copy + [(u+pairs, v+pairs) for u,v in first_copy]
    assert src.unary_length(BytesIO(b"1"*131073 + b"\n")) == 131073
    return nchecks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with tempfile.TemporaryDirectory() as tmp:
        extract(Path(tmp))
        sys.path.insert(0, tmp)
        import palette
        import source
        print("word-point cases", moves(palette))
        split = project(palette)
        print("all 16 projections and 12 edge witnesses passed")
        print("rows, clip nodes, records (two-state split)",
              stream(source, 6, split, 1, 4, range(1 << 13)))
        print("rows, clip nodes, records (repeated erasures)",
              stream(source, 2, list(product(range(2), repeat=2)), 4, 1, range(1 << 5)))
        print("boundary prices", price(source, palette))
