"""Check lifted local identities as formal polynomials and by truth table.
Compress whole-link counts by adjacent-pair types, including rounded sizes.
"""
from collections import Counter
from functools import cache
from itertools import product

V = -1


def subsets(mask):
    j = mask
    while j:
        yield j
        j = (j-1) & mask
    yield 0


@cache
def table(shape):
    # width two is a final comparison. Width four is a switch.
    r = shape.count(V)
    size = 1 << (2*r)
    half = len(shape)//2
    expanded = Counter()
    expected = Counter()
    powers = Counter()
    values = []
    side_count = 0
    var = 0
    for i, entry in enumerate(shape):
        sign = 1 if i < half else -1
        if entry == V:
            a, b = 1 << (2*var), 2 << (2*var)
            expected[a] += sign
            expected[b] += sign
            expected[a | b] -= 2*sign
            var += 1
        else:
            expected[0] += sign*entry
    for mask in range(size):
        raw = iter(((mask >> i) ^ (mask >> (i+1))) & 1 for i in range(0, 2*r, 2))
        bits = [next(raw) if e == V else e for e in shape]
        diff = sum(bits[:half])-sum(bits[half:])
        values.append(diff)
        if diff:
            powers[abs(diff)] += 1
            # Sequential removal of barred factors by x+xbar-1.
            # With h bars, stage i has up to 2^i side terms.
            zeros = size-1-mask
            side_count += (1 << zeros.bit_count())-1
            for add in subsets(zeros):
                expanded[mask | add] += diff*(-1)**add.bit_count()
    assert expanded == expected
    assert powers and set(powers) <= {1, 2}
    assert sum(powers.values()) <= (8 if half == 1 else 160)
    # Convert polynomial coefficients back to values on all assignments.
    zeta = [expanded[i] for i in range(size)]
    for i in range(2*r):
        for j in range(size):
            if j & (1 << i):
                zeta[j] += zeta[j ^ (1 << i)]
    assert zeta == values
    return powers, side_count


def shapes(n, link, M, depth):
    # 0-based links. First row inputs are ones, activities, zeros.
    fixed = (2*n+1 if link == 0 else n) if link < n else 0
    live = 2*n if link else 0
    out = Counter()
    pending = None
    for length, kind in [(fixed, 1), (live, V), (M-fixed-live, 0)]:
        if pending is not None and length:
            out[pending, kind, V, V] += 1
            pending = None
            length -= 1
        out[kind, kind, V, V] += length//2
        if length % 2:
            pending = kind
    assert pending is None and sum(out.values()) == M//2
    out[V, V, V, V] += (depth-1)*(M//2)
    if link == n:
        out[V, 1] += n
        out[V, 0] += M-n
    else:
        out[V, V] += 4*n
        out[V, 0] += M-4*n
    return out


def counts(n, repeats):
    m = (8*n-1).bit_length()
    M = 1 << m
    depth = repeats*(2*m-1)
    variables = 2*(2*n*n+(n+1)*depth*M)
    counts = Counter()
    for link, times in ((0, 1), (1, n-1), (n, 1)):
        kinds = shapes(n, link, M, depth)
        assert sum(kinds.values()) == depth*(M//2)+M
        for kind, count in kinds.items():
            counts[kind] += count*times
    clauses = side = 0
    for shape, mult in counts.items():
        coeff, correction = table(shape)
        clauses += sum(coeff.values())*mult
        side += correction*mult
    assert side <= 255*clauses
    assert 8*n <= M < 16*n
    assert table((V,)*4)[0] == {1: 128, 2: 32}
    print("n", n, "banks", repeats, "M", M, "variables", variables,
          "clauses", clauses, "side budget before collection", side)


def small():
    # At n=1 enumerate all 2^16 end words of a row transition, not
    # just passes and swaps. Carry endpoint sums as sets.
    width = 8
    masks = (1, 2, 4, 2, 1)
    words = list(product((0, 1), repeat=width))
    for gap in set(masks):
        pairs = [(j, j ^ gap) for j in range(width) if not j & gap]
        for a, b in product(words, repeat=2):
            got = sum(a[i]+a[j]-b[i]-b[j] for i, j in pairs)
            assert got == sum(a)-sum(b)
    # The transition identity implies that every path to an ending
    # vector has the same sum. Combine arbitrary endings and activities.
    for x, y in product((0, 1), repeat=2):
        right = (x, x, y, y, 0, 0, 0, 0)
        target = (1, 0, 0, 0, 0, 0, 0, 0)
        first = {3-sum(w)+sum(a-b for a, b in zip(w, right)) for w in words}
        last = {x+y-sum(w)+sum(a-b for a, b in zip(w, target)) for w in words}
        assert {i+2*j for i in first for j in last} == {1}
    print("tiny chain, one bank", "raw bits", 2+2*width*len(masks),
          "lifted bits", 2*(2+2*width*len(masks)), "constant", 1)


if __name__ == "__main__":
    for first, second in product((V, 0, 1), repeat=2):
        table((first, second, V, V))
    for second in (V, 0, 1):
        table((V, second))
    print("oriented tables", table.cache_info().currsize)
    small()
    for n in (1, 2, 3):
        counts(n, 2)
    for n in (1, 2**24, 2**24+1, 64*64*4097):
        counts(n, 512)
