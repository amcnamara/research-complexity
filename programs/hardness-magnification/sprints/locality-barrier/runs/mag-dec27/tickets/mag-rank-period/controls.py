"""Finite incidence, contamination and gate accounting controls for period.md."""
from itertools import combinations
from math import comb
from random import Random

# These small structural parameters are independent of the asymptotic MCSP slice.
n, k, t = 14, 3, 2
p = t+1
size = 1 << n
L = 1 << (n//2)
mask = (1 << L)-1
full = (1 << size)-1
S = [i for i in range(size) if i.bit_count() <= 5]
P = [i for i in range(L) if i.bit_count() <= 4]
sample = sum(1 << i for i in S)
stripes = [full//((1 << (2 << i))-1)*((1 << (1 << i))-1) for i in range(n)]


def translate(word, d):
    """Translation acts by swapping consecutive bit runs."""
    while d:
        step = d & -d
        low = stripes[step.bit_length()-1]
        word = ((word & low) << step) | ((word >> step) & low)
        d ^= step
    return word


def coset_table(word):
    span = {0}
    for d in S:
        if ((word ^ translate(word, d)) & sample).bit_count() <= 2*t and d not in span:
            span |= {x ^ d for x in span}
    assert len(span) >= size >> k
    # Use one index per coset. Only equality of coset names is used.
    labels = {}
    candidate = 0
    for i in range(size):
        if i in labels:
            continue
        cell = {i ^ h for h in span}
        labels.update(dict.fromkeys(cell, i))
        bits = sum(1 << x for x in cell)
        points = bits & sample
        assert points.bit_count() > 4*t
        if (points & word).bit_count()*2 > points.bit_count():
            candidate |= bits
    return candidate, [labels[u*L] for u in range(L)], size//len(span)


def splitters():
    rng = Random(271408)
    parts = []
    for _ in range(1+p*(n//2)):
        permutation = list(range(L))
        rng.shuffle(permutation)
        parts.append([sum(1 << i for i in permutation[j:j+8]) for j in range(0, L, 8)])
    labels = [[next(j for j, bucket in enumerate(part) if bucket >> i & 1)
               for i in range(L)] for part in parts]
    for a, b, c in combinations(range(L), 3):
        assert any(row[a] != row[b] and row[b] != row[c] and row[c] != row[a]
                   for row in labels)
    return parts


def check_count(word, center, high, partitions):
    def block(w, i):
        return (w >> (L*i)) & mask
    clean = [i for i in P if block(word, i) == block(center, i)]
    observed = 0
    for u in range(L):
        good = [i for i in clean if high[i] == high[u]]
        assert good and all(block(word, a) == block(center, u) for a in good)
        diff = block(word, u) ^ block(word, good[0])
        if diff:
            counts = [sum(bool(diff & bucket) for bucket in part) for part in partitions]
            assert min(p, max(counts)) == min(p, diff.bit_count())
            observed += min(p, max(counts))
    assert (observed <= t) == ((word ^ center).bit_count() <= t)
    return observed


def nonlinear():
    # A codimension at most four flat has at least ten free coordinates.
    # Free words of weight <=1 yield hits of total weight <=5.
    assert 1+(n-k-1) > 4*t
    assert 1+(n//2-k) > t
    parts = splitters()
    forms = [(1 << i) | (9 << (7+i)) for i in range(k)]
    linear = [sum((((z & f).bit_count() % 2) << j) for j, f in enumerate(forms))
              for z in range(size)]
    # Both samples and sample-pair endpoints miss all of this weight slice.
    hidden = sum(1 << z for z in range(size)
                 if z.bit_count() > 10 and (z//L).bit_count() > 4)
    assert all((hidden & translate(sample, d)) == 0 for d in S)
    cases = [
        ((1 << 0) | (1 << (9*L)), 2),  # two dirty representatives of one type
        ((1 << 0) | (1 << 1), 2),      # two errors together, on the accepted boundary
        (7 << (127*L+125), 3),          # three errors together at unsampled positions
        (hidden, None),                 # many errors invisible to all inference gates
    ]
    widths = []
    for need in (7, 3):
        original = sum(1 << z for z, code in enumerate(linear) if code & need == need)
        for noise, target in cases:
            word = original ^ noise
            center, types, width = coset_table(word)
            assert center == original and width == 1 << need.bit_count()
            assert types[0] == types[9]
            total = check_count(word, center, types, parts)
            if target is None:
                assert total > t
            else:
                assert total == target
            widths.append((width, total))
    print(len(S), "full samples,", len(P), "candidate blocks,", comb(L, 3),
          "separated triples,", hidden.bit_count(), "invisible edits")
    print("quotient size and clipped error total", widths)


def costs():
    # n = 2^b makes the floors in the assigned t and k exact.
    for b in (10, 16, 31, 64, 127, 256):
        arity = 1 << b
        cap = arity**2
        edits = arity*b//8
        dim = (cap*b//16).bit_length()-1
        table = 1 << dim
        m = 1 << (b.bit_length()-1)
        chunks = (arity+b-1)//b
        table_cost = dim+4*arity*dim+2*m+(1 << m)+4*(table//m)
        edit_cost = 2+arity+chunks*(2 << b)+edits*chunks+4
        assert table_cost + edit_cost <= cap
        points = 64*(2*table)*((arity+1)*(dim+1)+edits+1)
        r = 2*(edits+1)+1
        q = 1 << (((arity*b)**4-1).bit_length())
        assert (q*(edits+1)**2).bit_length()*2 < arity//2
        assert points.bit_length()*2 < arity//2
        print("log2 n", b, "inner fraction", round((table_cost+edit_cost)/cap, 6),
              "D R0 / q", round(points*r/q, 6))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    nonlinear()
    costs()
