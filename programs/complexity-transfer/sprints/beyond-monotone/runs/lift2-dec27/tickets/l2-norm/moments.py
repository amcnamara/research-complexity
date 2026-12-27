"""Integer-only checks of (7)-(9), (13) and a conditional tail example."""
from collections import Counter
from itertools import product
from dense import (n, m, size, full, stars, cuts, odd, bit, subsets, walsh, span,
                   distribution, space, lifts, aligned)


def atom(basis, shift=0, twist=0):
    # Spectrum of a parity times an affine subspace indicator. Scaled by size.
    group = span(basis)
    return {a ^ twist: (1-2*bit(a & shift))*(size // len(group)) for a in group}


def evaluate(items, lift):
    # For r of odd total the last bit is fixed by the other n-1 bits.
    # Complementary shores give opposite signs on all such r.
    by_coset = {}
    for a, coeff in items.items():
        c, s = lift[a]
        if s & (1 << (n-1)):
            s ^= (1 << n)-1
            coeff = -coeff
        by_coset.setdefault(c, [0]*len(odd))[s] += coeff
    return {c: walsh(arr) for c, arr in by_coset.items()}


def discrepancy(d, lift, f, g):
    left, right = evaluate(f, lift), evaluate(g, lift)
    product_coeff = Counter()
    eta = {}
    absolute, signed = Counter(), Counter()
    for a, u in f.items():
        c, s = lift[a]
        for b, w in g.items():
            q = a ^ b
            product_coeff[q] += u*w
            k, t = lift[b]
            target, r = lift[q]
            assert target == c ^ k
            current = s ^ t ^ r
            # Use the shorter of the two possibilities, ties broken by index.
            target_side = min([current, current ^ ((1 << n)-1)],
                              key=lambda x: (x.bit_count(), x))
            assert eta.setdefault((c, k), target_side) == target_side
            assert cuts[target_side] & d == c ^ k ^ target
            if current != target_side:
                absolute[q] += abs(u*w)
                signed[q] += u*w
    actual = evaluate(product_coeff, lift)
    approx = {c: [0]*len(odd) for c in actual}
    for (c, k), side in eta.items():
        for j in range(len(odd)):
            r = j | ((1 - bit(j)) << (n-1))
            approx[c ^ k][j] += (1-2*bit(side & r))*left[c][j]*right[k][j]
    predicted = evaluate(signed, lift)
    counts = Counter()
    for c, values in actual.items():
        err = [x-y for x, y in zip(values, approx[c])]
        assert err == [2*z for z in predicted.get(c, [0]*len(odd))]
        squares = sum(x*x for x in err)
        exact = 4*len(odd)*sum(z*z for q, z in signed.items() if lift[q][0] == c)
        bound = 4*len(odd)*sum(z*z for q, z in absolute.items() if lift[q][0] == c)
        assert squares == exact <= bound
        assert sum(map(abs, err))**2 <= len(odd)*bound
        counts["components"] += 1
        counts["nonzero"] += int(squares > 0)
        counts["strict"] += int(squares < bound)
    return counts


def check():
    law = distribution()
    basis, W, ok = space(law)
    operands = [atom(basis), atom(basis, 53), atom(basis + [1, 2], 28),
                atom(stars[:4], 13), atom(stars[:5], 729, 11), atom([0, 8, 64])]
    counts = Counter()
    for d, section in product(sorted(ok), (lifts, aligned)):
        lift = section(d, W)
        for f, g in product(operands, repeat=2):
            counts.update(discrepancy(d, lift, f, g))
    assert counts["strict"] and counts["nonzero"]
    print("signed products", len(ok)*2*len(operands)**2, dict(counts))

    tested = 0
    # Enumerate every coordinate conjunction, all masks and each coset.
    for d in law:
        K = {a & d for a in cuts}
        quotient = {}
        for a in range(size):
            if a not in quotient:
                for b in K:
                    quotient[b ^ a] = a
        for subset in range(size):
            multiplicities = Counter(quotient[a] for a in subsets(subset))
            intersection = sum((a & subset) == a for a in K)
            assert set(multiplicities.values()) == {intersection}
            # J^2 from the class sizes, with |U|=2^rank.
            assert len(multiplicities)**2 * intersection**2 == (2**subset.bit_count())**2
            selected = [star & d for star in stars if not ((star & d) & ~subset)]
            assert len(span(selected)) <= intersection
            tested += 1
    print("coordinate spaces and masks", tested)

    for k in range(1, n//4 + 1):
        successes = sum(all(bit(star & x) == 0 for star in stars[:k])
                        for x in range(size))
        matching = sum(r & ((1 << k)-1) == 0 for r in odd)
        assert successes * 2**k == size and matching * 2**k == len(odd)
        assert len(atom(stars[:k])) == 2**k
    print("conditional controls", n//4, "last global and conditional errors",
          (successes, size), (successes, successes))


if __name__ == "__main__":
    check()
