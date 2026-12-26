"""Exact small channel and trial checks using the earlier two-state gate control."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from pathlib import Path
import sys

from channels import channel, event, probability

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cr-noise"))
from shells import G, I, J, O, apply, plus, times, toy


def compose(*maps):
    """Act in chronological order, with columns representing states."""
    ans = I
    for op in maps:
        x, y = apply(op, ans[::2])
        z, w = apply(op, ans[1::2])
        ans = x, z, y, w
    return ans


def bits(i):
    return tuple(map(int, format(i, "06b")))


def frame(marginals):
    """Sum all 64 clean explanations, without assuming unique decoding."""
    ans = O
    for j, op in enumerate(CLEAN):
        coeff = prod(likelihood[b] for likelihood, b in zip(marginals, bits(j), strict=True))
        ans = plus(ans, times(coeff, op))
    return ans


def check(rows, c0):
    # c0 fixes one certificate per retained pair in input order.
    pairs = [(rows[0], r) for r in rows[1:] if r != rows[0]]
    assert len(pairs) == len(c0)
    x0, x1 = [tuple(row for pair in pairs for row in pair[::step]) for step in (1, -1)]
    certs = [tuple(y for pair in c0 for y in pair[::step]) for step in (1, -1)]
    data = list(product(range(len(rows[0])), repeat=len(x0)))
    m = {out: (probability(x0, out), probability(x1, out)) for out in data}
    p = m[certs[0]][0]
    assert m[certs[0]] == (p, 0) and m[certs[1]] == (0, p)
    encoded = [frame([m[certs[b]] for b in bits(j)]) for j in range(64)]
    assert encoded == [times(p**6, op) for op in CLEAN]
    # The two addresses are certified but the data may be entirely ambiguous.
    def address(i):
        fixed = [m[certs[b]] for b in bits(2*i)[:5]]
        return {out: frame(fixed + [m[out]]) for out in data}

    pre, test = address(12), address(17)
    mass = F(0)
    for i, j in product(data, repeat=2):
        same = sum(a*b for a, b in zip(m[i], m[j]))
        prob = p**10 * G**2 * same
        assert compose(pre[i], test[j]) == times(prob, J)
        mass += prob
    assert mass == 2 * p**10 * G**2

    # Success endpoints with two unspecified interiors.
    unobserved = frame([(1, 1)]*6)
    hit = compose(encoded[0], unobserved, unobserved, encoded[0])
    sigma = p**12/4
    assert hit == times(sigma, J)
    miss = plus(J, times(-1, hit))
    for n in (1, 3, 6):
        by_count = [0]*(n+1)
        for flags in product((0, 1), repeat=n):
            op = compose(*[(miss, hit)[i] for i in flags])
            by_count[sum(flags)] += sum(apply(op, (F(1, 3), F(2, 3))))
        assert by_count == [comb(n, j)*sigma**j*(1-sigma)**(n-j) for j in range(n+1)]

    # Fix individual dependent failure words before, between and after two
    # successes. Test the factorization for unequal input and terminal weights.
    failures = [compose(encoded[34+i], encoded[24], encoded[34], encoded[24+j])
                for i, j in product((0, 1), repeat=2)]
    assert all(op != times(sum(op)/2, J) for op in failures)
    probes = [(pre[certs[i]], test[certs[j]]) for i, j in product((0, 1), repeat=2)]
    probes.extend([(encoded[24], encoded[25]), (encoded[34], encoded[24])])
    probes.append((pre[data[0]], test[data[-1]]))

    def weight(*ops):
        a, b = apply(compose(*ops), (F(2, 5), F(3, 5)))
        return (a+3*b)/4

    checks = 0
    for before, between, after in product(failures, repeat=3):
        denominator = weight(before, hit, between, hit, after)
        assert denominator > 0
        for left, right in zip(probes, reversed(probes)):
            actual = weight(before, encoded[0], *left, encoded[0], between,
                            encoded[0], *right, encoded[0], after)
            target = prod(sum(apply(compose(*pair), (F(1, 2), F(1, 2)))) for pair in (left, right))
            assert actual/denominator == target
            checks += 1
    return len(data)**2, checks


def leakage():
    # Fill just the forbidden transition. A previously impossible mismatched
    # Prepare/Test pair now has positive probability at the same observed word.
    before = channel((1, 3), (1, 0))
    c0 = event(before)
    assert c0 == (1, 0)
    for rows in [before, channel((1, 3), (999999, 1))]:
        M = [(probability(rows, x), probability(rows[::-1], x)) for x in (c0, c0[::-1])]
        maps = [frame([M[b] for b in bits(j)]) for j in (24, 35)]
        prob = sum(apply(compose(*maps), (F(1, 2), F(1, 2))))
        assert (prob == 0) == (rows == before)


if __name__ == "__main__":
    CLEAN = toy()
    results = [
        check(channel((99, 1), (1, 0)), [(1, 0)]),
        check(channel((1, 0, 2), (0, 1, 2)), [(0, 1)]),
        check(channel((1, 1), (0, 1), (1, 3), (1, 1)), [(0, 1), (1, 1)]),
    ]
    leakage()
    print("certified frames", 64*len(results), "free copied data", sum(v[0] for v in results))
    print("two-interior conditional products", sum(v[1] for v in results))
    print("binomial counts and filled-zero control passed")
