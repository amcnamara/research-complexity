"""Exact finite tests for the rare vertical proof. Run with python3 -B check.py."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import ceil, prod


def predict(law, f, mask):
    """Condition on the bits of x selected by mask. Only use support points."""
    den, num = Counter(), Counter()
    for x, mass in law.items():
        den[x & mask] += mass
        num[x & mask] += mass * f[x]
    return {x: F(num[x & mask], den[x & mask]) for x in law}


def signed_sample(p, T, extra):
    """Equation (4). Each history reduces to its union of observed windows."""
    masks = range(16)
    law = {x: 1 + (7 * x * x + x) % 11 for x in masks}
    f = {x: int(x.bit_count() in (1, 4)) for x in masks}
    sets = [0, 1, 5, 6, 9, 14]
    n = len(sets)
    moment = sum(p ** -(v & w).bit_count() for v in sets for w in sets) / n**2
    post = {s: predict(law, f, s | extra) for s in masks}

    def chance(s, r):
        return r**s.bit_count() * (1 - r)**(4 - s.bit_count())

    # Average the fresh round separately at each past mask, before weighting
    # by time. The signs depend on the past and the corresponding test set.
    expected, potential = {}, {}
    for past in masks:
        shift = original = measured = variance = cost = start = end = F(0)
        for x in law:
            mass = F(law[x], sum(law.values()))
            base = post[past][x]
            moves = {v: post[past | v][x] - base for v in sets}
            shift += mass * sum(map(abs, moves.values())) / n
            signs = {v: (t > 0) - (t < 0) for v, t in moves.items()}
            start += mass * base**2
            for fresh in masks:
                weight = mass * chance(fresh, p)
                W = sum((signs[v] * p ** -v.bit_count() for v in sets
                         if v & fresh == v), F(0)) / n
                after = post[past | fresh][x]
                original += weight * W * (f[x] - base)
                measured += weight * W * (after - base)
                variance += weight * W**2
                cost += weight * (after - base)**2
                end += weight * after**2
        assert original == measured == shift
        assert cost == end - start
        assert shift**2 <= cost * variance and variance <= moment
        expected[past] = shift, cost
        potential[past] = start

    total = used = F(0)
    for t in range(T + 1):
        seen = 1 - (1 - p)**t
        now = sum(chance(s, seen) * potential[s] for s in masks)
        assert now == potential[0] + used
        if t < T:
            total += sum(chance(s, seen) * expected[s][0] for s in masks)
            used += sum(chance(s, seen) * expected[s][1] for s in masks)
    assert 0 < used <= 1 and 0 < (total / T)**2 <= moment / T
    print(f"signed sample p={p}, T={T}, C={extra}, {len(masks)**3} triples, M={moment}")


def products(parity):
    """Test all strip and vertical masks on three windows, including ties."""
    if parity:
        law = {x: 1 for x in (0, 3, 5, 6)}
        H = [{x: int(x & (1 << i) == 0) for x in law} for i in range(3)]
    else:
        law = {x: 1 + (x*x + 5*x) % 13 for x in range(8)}
        H = [{x: int((x ^ (1 << i)).bit_count() < 2) for x in law}
             for i in range(3)]

    def mean(fn):
        return F(sum(m * fn(x) for x, m in law.items()), sum(law.values()))

    @cache
    def pred(i, mask):
        return predict(law, H[i], mask)

    @cache
    def diff(i, a, b):
        return mean(lambda x: abs(pred(i, a)[x] - pred(i, b)[x]))

    @cache
    def joint(indices, mask):
        return mean(lambda x: prod(pred(i, mask)[x] for i in indices))

    @cache
    def vertical(R, indices):
        return mean(lambda x: int(x & R == 0) * prod(H[i][x] for i in indices))

    slopes = (0, 1, 2)
    families = [*combinations(slopes, 2), slopes]
    if parity:
        assert all(joint(I, 7) == joint(I, 0) == F(1, 4) for I in families[:-1])
        assert joint(slopes, 7) == F(1, 4) and joint(slopes, 0) == F(1, 8)

    @cache
    def test_tower(i, a, b, S):
        j, k = (r for r in slopes if i != r)
        u, v = pred(j, a), pred(k, b)
        for obs in (S, a | b):
            q = pred(i, obs)
            assert all(mean(lambda x: (q[x] - H[i][x]) * z(x)) == 0 for z in (
                lambda x: 1, lambda x: u[x], lambda x: v[x],
                lambda x: u[x] * v[x]))

    checked = no_error = no_beta = 0
    for r, a, b, c in product(range(8), repeat=4):
        B = (a, b, c)
        S = r | a | b | c
        alpha, beta = [], []
        for i in slopes:
            u, v = (B[j] for j in slopes if j != i)
            test_tower(i, u, v, S)
            alpha.append(diff(i, S, B[i]))
            beta.append(diff(i, u | v, 0))
        for I in families:
            j = len(I)
            d = abs(joint(I, S) - joint(I, 0))
            budget = sum(2*alpha[i] for i in I)
            assert d <= budget + sum(beta[i] for i in I)
            no_beta += d > budget
            left = vertical(r, I)**j
            scale = vertical(r, ())**(j - 1)
            assert left <= scale * joint(I, S)
            no_error += left > scale * joint(I, 0)
            checked += 1
    if parity:
        assert no_error and no_beta
    print(f"parity={parity}, {checked} products, failures omitting beta={no_beta}, "
          f"failures omitting all errors in (13)={no_error}")


def strips(D):
    """Exercise the two kinds of overlap and the exceptional short case.

    Test (7)-(9) at a convenient sampling probability, independently of the
    asymptotic choice of T. The ceil in J only enlarges the size bound.
    """
    p = F(19, 20)
    delta = p**3
    J = ceil(3 + 6 / delta)
    eps = delta * p**J / J
    slopes = (1, 2, 3)
    points = list(product(range(D), repeat=2))

    def line(i, v):
        x, y = v
        return (y - i*x) % D

    def fields(v):
        x, y = v
        # One window is frequent in two directions. Its crossing point
        # uses only two distinct windows, yet all three strips are hit.
        pair = {(i if line(i, v) else 0, line(i, v)) for i in (1, 2)}
        third = line(3, v)
        if third % 2 == 0:
            pair.add((3, third))
        elif y % 4 == 0:
            pair.add(("global", 0))
        elif y % 4 == 1:
            pair.add(("low", x // 3))
        return pair

    raw = {v: fields(v) for v in points}
    counts = Counter(w for r in raw.values() for w in r)
    exposed = {w for w, n in counts.items() if n > eps * D**2}
    assert exposed == {("global", 0)}
    R = {v: r - exposed for v, r in raw.items()}
    B, rows = {}, {}
    for i in slopes:
        for b in range(D):
            vs = rows[i, b] = [v for v in points if line(i, v) == b]
            assert len(vs) == D
            freq = Counter(w for v in vs for w in R[v])
            B[i, b] = {w for w, c in freq.items() if c > delta * D}
            assert len(B[i, b]) <= 3 / delta
        for w in counts.keys() - exposed:
            assert sum(w in B[i, b] for b in range(D)) <= counts[w] / (delta * D)

    small = large = pairs = 0
    inverse = [p**-k for k in range(J + 1)]
    for (i, b), vs in rows.items():
        L = {v: R[v] - B[i, b] for v in vs}
        P = {v: set().union(*(B[j, line(j, v)] for j in slopes if i != j))
             for v in vs}
        E = {v: L[v] | P[v] for v in vs}
        assert max(map(len, E.values())) <= J
        hist = Counter()
        for v in vs:
            low = high = 0
            for w in vs:
                pairs += 1
                low += bool(L[w] & L[v])
                high += bool(P[w] & E[v])
                cross = bool(P[w] & E[v] or P[v] & E[w])
                k = len(E[v] & E[w])
                if not cross:
                    assert k == len(L[v] & L[w]) <= 3
                    small += k > 0
                large += cross
                hist[k] += 1
            assert low <= 3 * delta * D and high <= 2 * J * eps * D / delta
        moment = sum(n * inverse[k] for k, n in hist.items()) / D**2
        assert moment <= 1 + 3*delta*inverse[3] + 4*J*eps*inverse[J]/delta == 8
    missed = [v for v in points if len(raw[v]) <= 2 and
              all(R[v] & B[i, line(i, v)] for i in slopes)]
    assert missed == [(0, 0)] and small and large
    bound = 3 * sum((counts[w] / (delta*D))**2 for w in counts.keys() - exposed)
    assert len(missed) <= bound <= 9*eps*D**2 / delta**2
    print(f"D={D}, {pairs} ordered pairs, low-only={small}, other={large}, "
          f"unassigned short={len(missed)}")


def charges():
    for T in (2, 3, 4):
        p = F(1, T*T)
        delta = p**3
        J = 3 + 6*T**6
        eps = delta * p**J / J
        assert J == 3 + 6/delta
        assert 1 + 3*delta*p**-3 + 4*J*eps/delta*p**-J == 8
    cases = 0
    for j, a, e in product(range(4), (0, F(2, 3), 1), range(2)):
        if j == 3 and a == 1 and not e:
            w = 2
        elif j >= 2 and a:
            w = 2 - F(1, j)
        else:
            w = int(j + a > 0)
        assert j + 2*a <= 1 + 2*(w + e)
        cases += 1
    theta = F(1, 1000)
    assert F(7, 6) - theta/3 == F(3499, 3000)
    assert F(55195102, 10**8)**3499 < F(1, 2**3000) < F(55195103, 10**8)**3499
    print(f"{cases} row charges, three cutoff identities, rate in (0.55195102, 0.55195103)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to retain the checks.")
    signed_sample(F(1, 2), 20, 0)
    signed_sample(F(1, 9), 3, 2)
    products(True)
    products(False)
    for prime in (41, 43):
        strips(prime)
    charges()
