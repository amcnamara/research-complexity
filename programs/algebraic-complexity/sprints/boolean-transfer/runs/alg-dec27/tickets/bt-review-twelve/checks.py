"""Independent elimination, product count and truth-table checks for the selector layer."""
from random import Random
from itertools import product
from collections import Counter


def bits(a):
    while a:
        x = a & -a
        yield x
        a ^= x


def toggle(s, x):
    s.symmetric_difference_update([x])


def multiply(u, v):
    # Boolean reduction is applied at each binary AND.
    result = set()
    for x, y in product(u, v):
        toggle(result, x | y)
    return result


def target(sizes):
    # Coordinates are contiguous halves within each block, then selectors.
    n = 4*sum(sizes)
    terms = {((1 << len(sizes))-1) << n}
    off = 0
    for a in sizes:
        x = ((1 << (2*a))-1) << off
        terms = {w | z for w, z in product(terms, (x, x << (2*a)))}
        off += 4*a
    return terms


def construct(sizes):
    # Initialise each product with its first wire. Charge only binary ANDs.
    offset = cost = 0
    outputs = []
    for a in sizes:
        pair = set()
        for _ in range(2):
            y = {1 << offset}
            for j in range(1, 2*a):
                y = multiply(y, {1 << (offset+j)})
                cost += 1
            pair ^= y
            offset += 2*a
        outputs.append(pair)
    outputs += [{1 << (offset+i)} for i in range(len(sizes))]
    ans = outputs[0]
    for v in outputs[1:]:
        ans = multiply(ans, v)
        cost += 1
    assert cost == 4*sum(sizes)-1
    assert ans == target(sizes)


def restrict_top(poly, form):
    """Set a nonzero linear form to zero. Terms of lower degree are ignored."""
    pivot = form & -form
    out = set()
    for term in poly:
        if term & pivot:
            for v in bits(form & ~term):
                toggle(out, (term ^ pivot) | v)
        else:
            toggle(out, term)
    return out


def rank_one_partials(poly, n):
    basis = {}
    for j in range(n):
        u = 1 << j
        row = sum(1 << (w ^ u) for w in poly if w & u)
        while row:
            bit = row.bit_length()
            if bit in basis:
                row ^= basis[bit]
            else:
                basis[bit] = row
                break
    return len(basis)


def restrictions(sizes):
    n = 4*sum(sizes)
    selectors = len(sizes)
    top = target(sizes)
    counts = Counter()
    for form in range(1, 1 << (n+selectors)):
        result = restrict_top(top, form)
        if form & ((1 << n)-1):
            counts[rank_one_partials(result, n+selectors)] += 1
            assert result == restrict_top(top, form & ((1 << n)-1))
        else:
            assert not result
    return counts


def selector_control():
    # A two-bit truth table is affine iff its four entries XOR to zero.
    affine = [i for i in range(16) if i.bit_count() % 2 == 0]
    pairs = 0
    for p, q in product(range(16), repeat=2):
        # A nonaffine earlier selector value and the affine forms span
        # all two-bit functions, so every selector-only result is then free.
        free = affine if p in affine and q in affine else range(16)
        # Both ports involve data. Their data parts may coincide.
        for equal in [False, True]:
            if not equal:
                assert p in affine or q in affine or p ^ q in affine
            else:
                assert any(((p ^ x) & (q ^ x)) in free for x in affine)
        # Only the first port involves data.
        assert any(((p ^ x) & q) in free for x in affine)
        pairs += 1
    return pairs


def partitions(n, low=1):
    if n == 0:
        yield ()
    for i in range(low, n+1):
        for rest in partitions(n-i, i):
            yield (i,)+rest


def table_check(sizes, rng):
    """Use actual translations of truth tables, then extract all coefficients."""
    m = sum(sizes)
    b = len(sizes)
    n = 4*m + b
    length = 1 << n
    full = (1 << length) - 1
    # Bit i in a point is zero on alternating runs of length 2**i.
    low = [full // ((1 << (1 << i)) + 1) for i in range(n)]

    def transform(values):
        # The subset transform is its own inverse in characteristic two.
        for i, zero in enumerate(low):
            values ^= (values & zero) << (1 << i)
        return values

    # First data letter in each block and all selectors.
    cut = list(range(4*m, n))
    offset = 0
    for size in sizes:
        cut.append(offset)
        offset += 4*size
    expected = (1 << n)-1
    for i in cut[b:]:
        expected ^= 1 << i
    assert expected.bit_count() == 4*m
    top = sum(1 << s for s in target(sizes))
    high = sum(1 << s for s in range(length) if s.bit_count() >= 4*m)
    lower = [s for s in range(length) if s.bit_count() < 2*m+b]
    just_below = [s for s in lower if s.bit_count() == 2*m+b-1]
    errors = [0, sum(1 << s for s in just_below)]
    if m == 2:
        errors.extend(1 << s for s in lower)
    for _ in range(10):
        errors.append(sum(1 << s for s in rng.sample(lower, min(180, len(lower)))))
    for e in errors:
        f = transform(top ^ e)
        v = f
        for i in cut:
            step = 1 << i
            shifted = ((v & low[i]) << step) | ((v >> step) & low[i])
            v ^= shifted
        assert transform(f & v) & high == 1 << expected
    return len(errors)


def gate_checks():
    # Sum over the two guesses z (base wire) and d (change) from Projection.lean.
    # Each continuation on the new wire can be any one-bit truth table.
    count = 0
    for a, b, p, q in product(range(2), repeat=4):
        for u, v in product(range(4), repeat=2):
            left, right = a*b, (a ^ p)*(b ^ q)
            expected = (u >> left) & (v >> right) & 1
            out = 0
            for z, d in product(range(2), repeat=2):
                if p or q:
                    valid = (d == (p*b ^ q*a ^ p*q)) and (z == d*(a if p else b))
                else:
                    valid = d == 0 and z == a*b
                assert valid == (z == left and z ^ d == right)
                if valid:
                    out ^= (u >> z) & (v >> (z ^ d)) & 1
            assert out == expected
            count += 1
    return count


def run():
    rng = Random(359)
    tables = total = 0
    for m in range(2, 10):
        for sizes in partitions(m):
            construct(sizes)
            if m <= 3:
                tables += table_check(sizes, rng)
            total += 1
    print("direct constructions", total)
    print("gate and continuation cases", gate_checks())
    print("paired truth tables", tables)
    for sizes in [(1, 1), (2,)]:
        dist = restrictions(sizes)
        print("block sizes and derivative ranks", sizes, sorted(dist.items()))
        if len(sizes) == 2:
            assert min(dist) > 6
    print("two-selector offset pairs", selector_control())


if __name__ == '__main__':
    run()
