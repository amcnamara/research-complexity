"""Exact checks of the signed star, including the positive-pin obstruction."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, perm, prod


def atom_table(q):
    """Leaf word -> vector indexed by the center label. Zero means absent."""
    vec = defaultdict(lambda: [0]*(2*q+1))
    for pairs in permutations(range(q)):
        for flips in product((0, 1), repeat=q):
            u = [2*i+1+f for i, f in zip(pairs, flips)]
            v = [2*i+2-f for i, f in zip(pairs, flips)]
            for present in product((0, 1), repeat=q):
                word = tuple(i*z for i, z in zip(u, present))
                signed = prod(3*z-1 for z in present)
                for a, b in zip(u, v):
                    vec[word][a] += signed*(1-2*q)
                    vec[word][b] += signed*(1+2*q)
    den = factorial(q)*2**q*2*q
    assert sum(sum(row) for row in vec.values()) == den
    return vec, den


def boxes(q, rows, den):
    # A nonzero singleton or zero with any other labels.
    masks = [(i,) for i in range(1, 2*q+1)]
    for bits in range(1 << (2*q)):
        masks.append((0,)+tuple(1+i for i in range(2*q) if bits >> i & 1))
    # Precontract q-1 slots. The symmetric leaf law permits sorted masks.
    best = [0]*(q+1)
    tested = 0
    for prefix in combinations_with_replacement(range(len(masks)), q-1):
        remaining = [[0]*(2*q+1) for _ in range(2*q+1)]
        for word, row in rows.items():
            if all(word[i] in masks[m] for i, m in enumerate(prefix)):
                r = remaining[word[-1]]
                for j, w in enumerate(row):
                    r[j] += w
        for j in range(prefix[-1], len(masks)):
            # Any center subset is possible by negative literals alone.
            weights = [sum(remaining[i][l] for i in masks[j]) for l in range(1, 2*q+1)]
            pins = sum(i < 2*q for i in prefix+(j,))
            best[pins] = max(best[pins], sum(max(x, 0) for x in weights),
                             -sum(min(x, 0) for x in weights))
            tested += 1
    assert tested == comb(len(masks)+q-1, q)
    if q == 2:
        assert F(best[2], den) == F(5, 4)
    else:
        assert max(best) == den
        for t in range(1, q+1):
            assert best[t]*perm(q, t) <= (1+t)*den
    print(f"q={q} leaf mask classes={tested} center extrema by pins",
          [str(F(x, den)) for x in best])


def multiply(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def polynomial(q, rows, den):
    counts = [0]*(q+2)
    for word, vec in rows.items():
        for j, val in enumerate(vec):
            counts[len((set(word) | {j})-{0})] += val
    # x^(q+1) times the distinct-label generating polynomial at 1/x
    expected = [1+2*q, -2*q]
    for _ in range(q-1):
        expected = multiply(expected, [2, -1])
    assert [F(i, den) for i in reversed(counts)] == expected+[0]
    return [F(i, den) for i in counts]


def pattern(word):
    labels = {0: 0}
    return tuple(labels.setdefault(i, len(labels)) for i in word)


def delete(rows, den):
    """A three-leaf star on four holes and eight rows. Use the center last."""
    m = 8
    totals = Counter()
    for leaves, vec in rows.items():
        for center, w in enumerate(vec):
            totals[pattern(leaves+(center,))] += w
    def per_word(word):
        pat = pattern(word)
        return F(totals[pat], den*perm(m-1, max(pat)))
    reduced = {w: per_word(w) for w in product(range(m), repeat=4)}
    assert sum(reduced.values()) == 1
    total = 0
    for word in product(range(m+1), repeat=4):
        val = per_word(word)
        if val:
            leaves = [i for i in word[:3] if i]
            assert word[3] and len(leaves) == len(set(leaves))
        for r in range(1, m+1):
            if r not in word:
                assert val == reduced[tuple(i-(i > r) for i in word)]
        total += val
    return total


def check_integral(groups, h, polynomials):
    # Extension by the multiplicity ratio, compared with the integral in v.
    n = h+sum(q+1 for q in groups)
    c = len(groups)
    counts, coeff = [1], [1]
    for q in groups:
        counts = multiply(counts, polynomials[q])
        coeff = multiply(coeff, [1, 2*q])
    for _ in range(h):
        counts = multiply(counts, [-1, 2])
    for _ in range(n-2*c):
        coeff = multiply(coeff, [1, 1])
    for _ in range(n-1):
        coeff = multiply(coeff, [1, -1])
    total = sum(F(2*n, 2*n-p)*w for p, w in enumerate(counts))
    assert total == sum(F(2*n*w, i+1) for i, w in enumerate(coeff))
    print(f"n={n} stars={groups} singletons={h} total={total}")
    return total


if __name__ == "__main__":
    polys = {}
    for q in (2, 3, 4, 5):
        rows, den = atom_table(q)
        if q <= 3:
            boxes(q, rows, den)
        polys[q] = polynomial(q, rows, den)
        if q == 3:
            extended = delete(rows, den)
    assert check_integral([3], 0, polys) == extended
    check_integral([3, 3], 0, polys)
    check_integral([3, 4, 5], 3, polys)
