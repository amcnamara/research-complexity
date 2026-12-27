"""Finite tests for the price proofs. No minimum circuit sizes are computed."""
from collections import Counter
from itertools import combinations, product
from math import prod


def intervals():
    cases = 0
    for size in (8, 16, 32, 64):
        for a in range(size//2+1):
            for v in range(1, size//2+1):
                for r, b in product((1, 2, 4), (2, 4, 6)):
                    p = r*(v//r)
                    repeated = r*(min(a, p)//r)
                    u = r*b*(min(2*a, v)//(r*b))
                    w = r*((v-u)//r)
                    assert repeated <= a and p <= size-a and repeated <= p
                    assert u//2 <= a and u//2+w <= size-a
                    assert v-r < u+w <= v and min(2*a, v)-r*b < u <= min(2*a, v)
                    cases += 1
    print("interval checks", cases)


def packing():
    # With B=4,d=3 there are eight dictionary entries per block index.
    b, d, g = 4, 3, 3
    examples = gaps = 0
    library = set()
    for i, j in product(range(g), repeat=2):
        for lo in range(b):
            for length in range(1, d+1):
                r = min(length, b-lo)
                if r < length and j <= i:
                    continue
                piece = tuple(range(i*b+lo, i*b+lo+r)) + tuple(range(j*b, j*b+length-r))
                library.add(piece)
    for dictionary in (set(range(8)), {0, 3, 7, 8, 9, 10, 13, 15}):
        for word in range(1 << (g*b)):
            hits = 0
            unhit = []
            row = 0
            for j in range(g):
                val = (word >> (b*j)) & ((1 << b) - 1)
                if val in dictionary:
                    row |= val << (b*j)
                    hits += 1
                else:
                    unhit.extend(range(j*b, j*b+b))
            parts = hits
            for pos in range(0, len(unhit), d):
                piece = tuple(unhit[pos:pos+d])
                assert piece in library
                gaps += piece[-1]-piece[0] >= len(piece)
                row |= sum(word & (1 << i) for i in piece)
                parts += 1
            assert word == row
            assert parts*d <= b*g-hits*(b-d)+d-1
            examples += 1
    assert gaps > 0
    print("row masks", examples, "pieces skipping intermediate hits", gaps)


def supports():
    # A constant value is represented by absence. All other entries carry
    # symbolic names, with the same common names in the two halves.
    f, g, b, r = 4, 4, 6, 4
    shared = [0, 15, 1, 14]
    private = [a for a in range(16) if a not in shared]
    assert len(shared) == f and len(private) == g*b//2
    u, w = r*g*b, r*f
    at = {}
    m = 1+2+4+2
    for t, i, c, j in product(range(2), range(r), range(16), range(4)):
        address = f"{t}{i:02b}{c:04b}{j:02b}"
        if address[-2:] != address[1]*2:
            continue
        at[address] = (("w", i, c) if c in shared else (t, i, c))
    assert len(set(at.values())) == w+u
    for k, bit in product(range(m), "01"):
        visible = {name for address, name in at.items() if address[k] == bit}
        assert len(visible) == (w+u//2 if k == 0 else (w+u)//2)
        assert sum(label[0] == "w" for label in visible) == (w if k == 0 else w//2)
    print("single-coordinate restrictions", 2*m, "independent data", w+u)


def affine():
    # All affine images of two bits into four. Images on every distinct pair
    # are exactly independent. Check an injective witness for every 4/12 and
    # 8/8 split, with a two-block support.
    pairs = list(combinations(range(4), 2))
    hist = {pair: Counter() for pair in pairs}
    inj = []
    for a, b, c in product(range(16), repeat=3):
        x = (c, a ^ c, b ^ c, a ^ b ^ c)
        for i, j in pairs:
            hist[i, j][x[i], x[j]] += 1
        if len(set(x)) == 4:
            inj.append(x)
    for h in hist.values():
        assert len(h) == 256 and set(h.values()) == {16}
    checked = 0
    for a in (4, 8):
        for side in combinations(range(16), a):
            assert any(all((x[i] in side) != (x[i+1] in side) for i in (0, 2))
                       for x in inj)
            checked += 1
    print("affine assignments", 16**3, "injections", len(inj), "splits", checked)


def truncations():
    n = 0
    for k in range(1, 7):
        for scale in (2, 3, 8):
            for hits in product([0, 1], repeat=k):
                d = [scale*h for h in hits]
                terms = [sum(prod(d[j] if j in cols else 1-d[j] for j in range(k))
                             for cols in combinations(range(k), i)) for i in range(k+1)]
                assert sum(terms) == 1
                for t in range(1, k+1):
                    if sum(hits) < t:
                        assert sum(terms[:t]) == 1
                        n += 1
    print("exact truncation checks", n)


def offer(strings):
    groups = sorted(([s[1:] for s in strings if s[0] == ch], ch)
                    for ch in (0, 1))
    groups.sort(key=lambda pair: len(pair[0]), reverse=True)
    r = max((1, 2), key=lambda z: z*len(groups[z-1][0]))
    assert 2*len(strings) <= 3*r*len(groups[r-1][0])
    return {ch: rest for rest, ch in groups[:r]}


def products():
    # Exhaust the possible nonempty projections in three two-bit blocks.
    # For each product and local dictionary explicitly find a pair by
    # successive fiber choices, checking the per-step bound even on returns
    # to a singleton or strongly correlated suffixes.
    words = list(product((0, 1), repeat=3))
    families = [[s for i, s in enumerate(words) if mask >> i & 1] for mask in range(1, 256)]
    patterns = list(product((0, 1), repeat=2))
    dic = [{p for j, p in enumerate(patterns) if m >> j & 1} for m in range(16)]
    total = 0
    offers = {}
    def take(s):
        key = tuple(s)
        if key not in offers:
            offers[key] = offer(s)
        return offers[key]
    for x, y in product(families, repeat=2):
        for dictionary in dic:
            a, b = x, y
            scale = 1
            for _ in range(3):
                left, right = take(a), take(b)
                best = next(((u, v) for u, v in product(left, right) if (u, v) in dictionary),
                            (next(iter(left)), next(iter(right))))
                scale *= len(left)*len(right)
                if best not in dictionary:
                    assert all(pair not in dictionary for pair in product(left, right))
                a, b = left[best[0]], right[best[1]]
            assert len(a) == len(b) == 1
            assert len(x)*len(y)*2**6 <= 3**6 * scale
            total += 1
    print("products with successive fiber choices", total)


if __name__ == "__main__":
    intervals()
    packing()
    supports()
    affine()
    truncations()
    products()
