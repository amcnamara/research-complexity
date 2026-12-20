"""Independent exact profile and support controls for i20-check-orientation."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

sites = tuple(range(4))
alphabet = range(8)
words = list(product(alphabet, repeat=4))


def sign(t):
    return (-1)**t.bit_count()


def weight(x):
    # P has mass proportional to the square. An interaction of all
    # four low bits contributes no third order contrast within a block.
    return 2**(sum(sign(t) == 1 for t in x) + (sum(x) % 2 == 0))


def allowed(x):
    # Equality of two low bits and one pin on the final block.
    return x[0] % 2 == x[1] % 2 and x[3] < 4


def project(x, subset):
    return tuple(x[i] for i in subset)


def add(result, coefficients, factor=1):
    for label, value in coefficients.items():
        result[label] += value*factor


def avg(rows):
    v = Counter()
    for row in rows:
        add(v, row, F(1, len(rows)))
    return v


def check():
    p = {x: weight(x)**2 for x in words}
    mu = {x: weight(x) for x in words if allowed(x)}
    assert all(mu.get(x, 0)**2 == p[x]*allowed(x) for x in words)
    # All full conditional odds and floors of P, including zero-Q fibers.
    floors = []
    for i in sites:
        for z in product(alphabet, repeat=3):
            row = [p[z[:i] + (t,) + z[i:]] for t in alphabet]
            assert prod(F(w)**sign(t) for t, w in enumerate(row)) == 256
            floors.append(F(min(row), sum(row)))
    assert min(floors) >= F(1, 128)
    # Exact total correlation from the conditional joint/product density
    # ratio. Keep formal coefficients of log(integer), scaled by total mass.
    profile = {}
    err = {}
    nulls = positive = 0
    for m in range(1, 5):
        entropies, losses = [], []
        for kept in combinations(sites, m):
            removed = tuple(i for i in sites if i not in kept)
            exterior = Counter()
            marginal = [Counter() for _ in kept]
            for x, w in mu.items():
                b = project(x, removed)
                exterior[b] += w
                for j, i in enumerate(kept):
                    marginal[j][b, x[i]] += w
            nulls += 8**len(removed) - len(exterior)
            positive += len(exterior)
            ent, tc = Counter(), Counter()
            for x, w in mu.items():
                b = project(x, removed)
                ent[exterior[b]] += w
                ent[w] -= w
                tc[w] += w
                tc[exterior[b]] += (m-1)*w
                for j, i in enumerate(kept):
                    tc[marginal[j][b, x[i]]] -= w
            entropies.append(ent)
            losses.append(tc)
        profile[m], err[m] = avg(entropies), avg(losses)
        if m == 1:
            assert not any(err[m].values())
        else:
            # g_m = profile[m] / (m * total), e_m = err[m] / (m * total)
            test = Counter(err[m])
            add(test, profile[m], -(m-1))
            add(test, profile[m-1], m)
            assert not any(test.values())
    # Conditioning on first two blocks after taking the product of M's
    # marginals can give a positive product mass to an impossible Q event.
    for j in (0, 1):
        assert {x[j] for x in mu} == set(alphabet)
    assert not any(x[:2] == (0, 1) for x in mu)
    assert set(x[3] for x in mu) == set(range(4))
    print("full conditionals", len(floors), "tilted atoms", len(mu),
          "positive sections", positive, "null sections", nulls, "profile sizes", len(profile))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions on")
    check()
