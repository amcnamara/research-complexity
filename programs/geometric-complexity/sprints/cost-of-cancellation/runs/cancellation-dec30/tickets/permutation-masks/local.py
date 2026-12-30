"""Exact finite checks for local.md. All arithmetic is integral or rational.
Only the stated union of cubes is used as a reference support.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product, accumulate
from random import Random

B = Q = 3
P = 4*B*Q
E = F(1, 512)
I = range(B)
J = range(Q)


def sorted_wires(inp):
    # Small fixed insertion network for the replay only.
    values = list(inp)
    log = []
    for t in range(1, len(inp)):
        for i in reversed(range(t)):
            x, y = values[i:i+2]
            log.append((i, x-y))
            values[i], values[i+1] = min(x, y), max(x, y)
    return values, log


def gather(keys, heights):
    start = list(keys) + [4*(i+1)+2 for i in I]
    end = [x+h for x, h in zip(keys, heights, strict=True)] + start[B:]
    s, log = sorted_wires(start)
    t, _ = sorted_wires(end)
    assert all(s[i] <= t[i] <= s[i+1] for i in range(len(s)-1))
    prefix = list(accumulate((v-u for u, v in zip(s, t)), initial=0))[:-1]
    for i, delta in reversed(log):
        a, b = prefix[i:i+2]
        assert 0 <= b-a <= abs(delta)
        z = min(b-a, max(0, delta))
        prefix[i], prefix[i+1] = a+z, b-z
    for x, p in zip(start, prefix, strict=True):
        assert p == sum(max(0, min(x, v)-u) for u, v in zip(start, end))
    return [v-u for u, v in zip([0]+prefix[B:-1], prefix[B:], strict=True)]


def matchings():
    for k in range(B+1):
        for order in permutations(I, k):
            for rows in combinations(I, k):
                d = dict(zip(rows, order))
                yield tuple(d.get(i, -1) for i in I)


def test_row(match, seed):
    w = [[1 + E*((a+j+seed) % 3)/4 for j in J] for a in I]
    d = [[0 if match[i] == a else -sum(w[a]) for a in I] for i in I]
    z = [[0 if match[i] < 0 else -w[match[i]][j] for j in J] for i in I]
    return d, z, w


def mix(row, other, fraction):
    return tuple([[(1-fraction)*x + fraction*y for x, y in zip(xs, ys)]
                  for xs, ys in zip(r, v)] for r, v in zip(row, other))


def guard(row, left, right, y):
    """Section with scale one, pair prices fixed at -2P."""
    d, z, w = row
    raw = [v for a in row for r in a for v in r] + left + right + y
    raw += [-2*P for _ in combinations(I, 2)]
    bounds = [-1, -E]
    bounds += [abs(v)-E for v in left+right]
    bounds += [abs(v-P)-E for v in y]
    bounds += [abs(v-1)-E for r in w for v in r]
    for r in z:
        bounds.extend([-1-E-min(r), max(r)-E, max(r)-min(r)-2*E])
    for r in d+list(zip(*d)):
        bounds.extend([-2*Q-min(r), max(r)-E])
        bounds.extend(a+c+F(Q, 2) for a, c in combinations(r, 2))
    u = sum(map(abs, raw))
    return max(bounds), u, u + 4096*len(raw)*(2*P+2*Q)*max(bounds)


def verify(row, left, right, y):
    d, z, w = row
    _, u, score_guard = guard(row, left, right, y)
    assert score_guard < -u
    # Verify the normalized cone inequalities. Selector pairs stay at -2P.
    assert y[0] == P and max(abs(v-P) for v in y) <= E
    assert all(abs(v) <= E for v in left+right)
    assert all(abs(v-1) <= E for r in w for v in r)
    assert all(-1-E <= min(r) and max(r) <= E and max(r)-min(r) <= 2*E for r in z)
    for r in d+list(zip(*d)):
        assert -2*Q <= min(r) and max(r) <= E
        assert all(x+y0 <= -F(Q, 2) for x, y0 in combinations(r, 2))

    def ramp(i, a, k):
        return min(1, max(0, 2 + k*d[i][a]*F(1, Q)))

    gamma = [sum(ramp(i, a, 32) for a in I) for i in I]
    alpha = [sum(ramp(i, a, 16) for i in I) for a in I]
    keys = [4*sum((i+1)*ramp(i, a, 8) for i in I) for a in I]
    payload = [gather(keys, [min(alpha[a], w[a][j]/2) for a in I]) for j in J]
    M = 4*Q
    for i in I:
        gains = [z[i][j]+right[j] for j in J]
        base = [d[i][a]+left[a] for a in I]
        simple = max(sum(max(x, 0) for x in base),
                     sum(gains) + sum(max(0, base[a]+sum(w[a])) for a in I),
                     sum(max(x, 0) for x in gains))
        # Independent reference on the B singleton cubes.
        single = [base[a]+sum(max(0, gains[j]+w[a][j]) for j in J) for a in I]
        v = sum(min(max(0, base[a]+M), 2*M*ramp(i, a, 16)) for a in I)-M
        score = v+sum(max(0, gains[j]+2*payload[j][i]) for j in J)
        if gamma[i] > 0:
            a, = [a for a in I if ramp(i, a, 32) > 0]
            assert all(2*payload[j][i] == w[a][j] for j in J)
            assert score == single[a]
        assert y[i]+max(simple, score-16*Q*(1-gamma[i])) == y[i]+max(simple, *single)


def exact_ties(match, row):
    # Direct prescribed score and tie criterion on finite single-selector words.
    d, z, w = row
    ties = 0
    for i in I:
        matched = {match[i]} - {-1}
        for x in product(range(2), repeat=B):
            L = {a for a in I if x[a]}
            for v in product(range(2), repeat=Q):
                val = sum(d[i][a] for a in L)
                val += sum(z[i][j]+sum(w[a][j] for a in L) for j in J if v[j])
                expected = (L == matched or
                            (not any(v) and L <= matched) or
                            (all(v) and matched <= L))
                assert val <= 0 and (val == 0) == expected
                assert val < 0 or sum(v) in (0, Q) or len(L) <= 1
                ties += int(expected)
    return ties


def main():
    count = 0
    ghost = [(F(i, 4), 0) for i in range(57)]
    for h, (temp, _), k in product((F(1, 4), F(1, 2), F(1)), ghost, I):
        for perm in permutations([(4*(k+1), h), (temp, 0), (temp, 0)]):
            assert gather(*zip(*perm)) == [h if i == k else 0 for i in I]
            count += 1

    rows = list(matchings())
    tests = [test_row(a, k) for k, a in enumerate(rows)]
    ties = sum(exact_ties(a, x) for a, x in zip(rows, tests, strict=True))
    rng = Random(213)
    samples = 0
    for x in tests:
        verify(x, [0]*B, [0]*Q, [P]*B)
        for sign in (-1, 1):
            for factor in (1, 2, 10**6):
                x0 = [sign*factor*E]+[0]*(B-1)
                slack, size, guard_score = guard(x, x0, [0]*Q, [P]*B)
                assert slack >= 0 and guard_score >= size
        for u in tests:
            for f in (F(3, 64), F(3, 32), F(3, 16), F(1, 2)):
                mixed = mix(x, u, f)
                def jitter():
                    return E*rng.randrange(-2, 3)/8
                perturbed = tuple([[v+jitter() for v in r] for r in block] for block in mixed)
                verify(perturbed, [jitter() for _ in I], [jitter() for _ in J],
                       [P]+[P+jitter() for _ in range(B-1)])
                samples += 1
    print("ghost tests", count, "rows", len(rows), "ties", ties, "perturbed mixtures", samples)


if __name__ == "__main__":
    main()
