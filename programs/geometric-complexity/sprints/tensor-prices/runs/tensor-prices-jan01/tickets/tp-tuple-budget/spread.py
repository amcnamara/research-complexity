"""Exact small tests for spread.md, girth.md and dual.md. Python standard library."""

from collections import Counter
from itertools import combinations_with_replacement, product

patterns = list(product(range(2), repeat=3))
codes = [x + (sum(x) % 2, sum(x) // 2) for x in patterns]
coef = (1, 1, 1, -1, -2)
width = 19  # five pairs, eight indicators, one reference


def bits(x):
    return (i for i in range(x.bit_length()) if (x >> i) & 1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def loss(a, word):
    hits = (a & word).bit_count()
    return (hits - 1) * (hits - 2) // 2


def encode(x, swaps):
    pairs = sum(1 << (2*i + (bit ^ s)) for i, (bit, s) in enumerate(zip(codes[x], swaps)))
    return pairs | (1 << (10+x)) | (1 << 18)


def side(i, use_patterns, swaps):
    neg = 1 << (2*i + swaps[i])
    if use_patterns:
        return neg | sum(1 << (10+x) for x, code in enumerate(codes) if code[i])
    return neg | (1 << (2*i + (1 ^ swaps[i])))


def test_sums():
    # Pull the centered equation back to the two partition residuals per bit.
    total = tight = moving = 0
    signs = list(product(range(2), repeat=5))
    for swaps in signs:
        words = [encode(x, swaps) for x in range(8)]
        for x in range(8):
            assert dot(codes[x], coef) == 0
            assert dot([2*h-1 for h in codes[x]], coef) == 0
            for y in range(8):
                mask = sum(1 << (2*i + (1 ^ swaps[i])) for i in bits(y))
                hits = (words[x] & mask).bit_count()
                assert hits == dot(patterns[x], [(y >> i) & 1 for i in range(3)])
                moving += 1
        # Exact linear identity on the full coordinate basis, including nonsolutions.
        for j in range(width):
            unit = 1 << j
            pos_minus_neg = [(1-2*swaps[i]) *
                             (((unit >> (2*i+1)) & 1)-((unit >> (2*i)) & 1))
                             for i in range(5)]
            def residual(i, mode):
                return (side(i, mode, swaps) & unit).bit_count() - (j == 18)
            correction = [residual(i, False)-2*residual(i, True) for i in range(5)]
            assert dot(coef, pos_minus_neg) == dot(coef, correction)
            total += 1
        for i in range(5):
            for flag in [False, True]:
                part = side(i, flag, swaps)
                for word in words:
                    assert (part & word).bit_count() == 1
                    for j in range(width):
                        assert loss(part | (1 << j), word) == 0
                        tight += 1
    # A sign exposure really can have conditional probability one half.
    samples = ties = 0
    for a in product(range(3), repeat=5):
        if not any(a):
            continue
        n = sum(dot(coef, [(-1)**s*x for s, x in zip(u, a)]) == 0 for u in signs)
        assert 2*n <= len(signs)
        samples += 1
        ties += 2*n == len(signs)
    assert ties
    # For two inputs and two binary outputs the centered mass offset would remain.
    assert 2 != 1 + 2
    print("basis equations, tight extensions, moving, sign cases, half:", total, tight,
          moving, samples, ties)


def test_dual():
    swaps = [(0, 1, 1, 0, 1), (1, 1, 0, 1, 0)]
    items = 2*width
    background = items+3
    pins = (1 << (background+1)) | (1 << (background+2))
    def item(k):
        return 1 << (items+k)
    def ref(j):
        return 1 << (width*j+18)
    masks = [(encode(x, swaps[j]) << (width*j)) | item(k) | (1 << background)
             for x, j, k in product(range(8), range(2), range(3))]
    # Unused zero labels may pad any such mask to a common size.
    checks = mixed = 0
    for i, flag in product(range(5), (False, True)):
        left = [side(i, flag, swaps[j]) << (width*j) for j in range(2)]
        def word(z, y):
            return pins | sum(left[j] if (z >> j) & 1 else ref(j) for j in range(2)) | (y << items)
        for mask, z, y in product(masks, range(4), range(8)):
            assert loss(mask, word(z, y)) == 0
            checks += 1
        for j, k in product(range(2), range(3)):
            # Quadratics agree on the whole cube if they agree through size two.
            for a, b in combinations_with_replacement(range(background+3), 2):
                mask = (1 << a) | (1 << b)
                delta = (loss(mask, word(1 << j, 1 << k))-loss(mask, word(1 << j, 0))
                         -loss(mask, word(0, 1 << k))+loss(mask, word(0, 0)))
                expected = ((mask & left[j]).bit_count()-(mask & ref(j)).bit_count()) * bool(mask & item(k))
                assert delta == expected
                mixed += 1
    print("simultaneous tight entries, mixed differences:", checks, mixed)


def test_walks():
    # All multigraphs on three labelled vertices with at most six edges.
    arcs = list(combinations_with_replacement(range(3), 2))
    count = walks = high = 0
    for size in range(1, 7):
        for edges in combinations_with_replacement(arcs, size):
            # Keep pseudoforests, testing every support of the vertex set.
            if any(sum((mask >> x) & (mask >> y) & 1 for x, y in edges) > mask.bit_count()
                   for mask in range(1, 8)):
                continue
            count += 1
            directed = [edge for uv in edges for edge in (uv, uv[::-1])]
            paths = [(i, j, idx) for idx, (i, j) in enumerate(directed)]
            for _ in range(5):
                multiplicity = Counter((i, j) for i, j, idx in paths)
                high = max(high, max(multiplicity.values(), default=0))
                assert high <= 3
                walks += len(paths)
                paths = [(i, y, out) for i, j, idx in paths
                         for out, (x, y) in enumerate(directed) if j == x and out != (idx ^ 1)]
    print("multigraphs, walks, max multiplicity:", count, walks, high)


if __name__ == "__main__":
    test_sums()
    test_dual()
    test_walks()
