"""Exact controls for depth.md. All enumerations concern small fixed tensors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def partitions(n, limit=None):
    """Unlabelled data widths suffice under a uniform injection."""
    if n == 0:
        yield ()
        return
    for a in range(1, min(n, limit or n) + 1):
        for tail in partitions(n - a, a):
            yield (a,) + tail


def moment(shape, m):
    # The coefficient of t^m counts live subsets, weighted by 2^excess.
    coeff = [1] + [0] * m
    for b in shape:
        local = [comb(b, a) * 2 ** max(0, a - 1) for a in range(m + 1)]
        coeff = [sum(coeff[i-a] * local[a] for a in range(i+1))
                 for i in range(m + 1)]
    return Q(coeff[m], comb(sum(shape), m))


def check_moments():
    checked = 0
    for n in range(2, 13):
        for shape in partitions(n):
            labels = [i for i, size in enumerate(shape) for _ in range(size)]
            for m in range(1, n + 1):
                weight = sum(2 ** (m - len(set(sample)))
                             for sample in combinations(labels, m))
                assert Q(weight, comb(n, m)) == moment(shape, m)
                cap = prod(1 + Q(i * max(shape), n-i) for i in range(m))
                assert moment(shape, m) <= cap
                checked += 1
    # Include boundary N = 2m² even where enumerating live subsets is expensive.
    sparse = 0
    for m in range(2, 11):
        n = 2*m*m
        for b in range(n + 1):
            # Exact probability a data monomial on b locations survives.
            survival = sum(comb(b, a) * comb(n-b, m-a) * Q(1, 2 ** (b-a))
                           for a in range(min(b, m)+1)) / comb(n, m)
            assert survival <= ((1 + Q(m, n))/2)**b <= Q(5, 8)**b
            if b:
                shape = (b,) * (n//b) + ((n % b,) if n % b else ())
                cap = prod(1 + Q(i*b, n-i) for i in range(m))
                assert moment(shape, m) <= cap
                assert cap**2 <= 2**b
            sparse += 1
    print("partition moments", checked, "boundary widths", sparse)


def check_common_event():
    # A data monomial fixing the first six bits to zero. Two other products
    # partition eight bits differently. Count outcomes, including pins, directly.
    partitions_a = (0, 0, 0, 0, 1, 1, 1, 1)
    partitions_b = (0, 1, 0, 1, 0, 1, 0, 1)
    total = good = all_cost = good_cost = 0
    for i, j in combinations(range(8), 2):
        spare = sorted(set(range(8)) - {i, j})
        cost = sum(2 if p[i] == p[j] else 1 for p in (partitions_a, partitions_b))
        for pins in product(range(2), repeat=len(spare)):
            dies = any(p for pos, p in zip(spare, pins) if pos < 6)
            total += 1
            good += dies
            all_cost += cost
            good_cost += cost * dies
    assert 2 * good >= total
    assert Q(all_cost, total) == 2 * moment((4, 4), 2)
    assert Q(good_cost, good) != Q(all_cost, total)
    assert good_cost <= all_cost
    print("common event", Q(good, total), "mean cost", Q(all_cost, total),
          "conditional mean", Q(good_cost, good))


# K4, with vertex zero charged. A bit is represented by its sign.
vertices = tuple(range(4))
edges = tuple(combinations(vertices, 2))
stars = tuple(frozenset(i for i, edge in enumerate(edges) if v in edge)
              for v in vertices)
signs = (-1, 1, 1, 1)
words = list(product((-1, 1), repeat=len(edges)))


def char(z, support):
    return prod(z[e] for e in support)


def bad(z, v):
    return char(z, stars[v]) != signs[v]


def count(z):
    return sum(bad(z, v) for v in vertices)


def check_slices():
    # Small pool for this encoding check only. Width estimates tested above.
    # Index the DNF by the address part of each conjunction.
    n = 8
    terms = Counter()
    for v in vertices:
        for dest in product(range(n), repeat=3):
            if len(set(dest)) < 3:
                continue
            for x in product((-1, 1), repeat=3):
                if prod(x) != signs[v]:
                    terms[v, dest, x] += 1
    assert sum(terms.values()) == 4 * n * (n-1) * (n-2) * 4
    addresses = [(5, 1, 0, 2, 7, 3), (0, 1, 2, 3, 4, 5), (0, 0, 1, 1, 2, 2)]
    trials = 0
    for a in addresses:
        hits = sum(a[i] == a[j] for i, j in combinations(range(6), 2))
        for x in product((-1, 1), repeat=n):
            result = hits
            for v in vertices:
                dest = tuple(a[e] for e in sorted(stars[v]))
                result += terms[v, dest, tuple(x[j] for j in dest)]
            assert result >= 1
            if not hits:
                assert result == count(tuple(x[j] for j in a))
            trials += 1
    print("address slices", trials, "including collisions")


def weak_parity(z, theta):
    """Lee Lemma 1.3 for s = 3,4, whose Chebyshev nodes are rational."""
    s = len(z)
    nodes = {3: (1, 0, -1), 4: (1, Q(1, 2), Q(-1, 2), -1)}[s]
    ell = s - 1
    weights = [Q((-1)**j, ell * (2 if j in (0, ell) else 1)) for j in range(s)]
    scale = sum(abs(a) * (1 + abs(t))**ell for a, t in zip(weights, nodes))
    u = theta * scale * 2**(ell-1)
    assert abs(u) <= 1
    result = []
    for a, t in zip(weights, nodes):
        coeff = abs(a) / scale
        result.append(coeff * (1 + u * (1 if a > 0 else -1) * z[-1])
                      * prod(1 + t*x for x in z[:-1]))
        for i in range(ell):
            result.append(coeff * (1 + abs(t))**i * (abs(t) - t*z[i])
                          * prod(1 + t*x for x in z[i+1:-1]))
    assert min(result) >= 0 and len(result) == s*s
    assert sum(result) == 1 + theta*prod(z)
    return sum(result)


def check_base():
    # Edge expansion 2, min cut 3, max degree 3, d = 3 passes 2d < hn.
    cuts = [set().symmetric_difference(stars[v]) for v in vertices]
    cuts += [stars[u] ^ stars[v] for u, v in combinations(vertices, 2)]
    assert [len(c) for c in cuts] == [3]*4 + [4]*6
    assert set(map(count, words)) == {1, 3}
    for eps in (Q(1), Q(1, 2), Q(1, 32)):
        table = [count(z) - eps for z in words]
        # No product factorization splitting the live edges, using exact minors.
        for bits in product((0, 1), repeat=5):
            mask = (1,) + bits
            if all(mask):
                continue
            pivot = next(i for i, val in enumerate(table) if val)
            z0 = words[pivot]
            def splice(z, side):
                return tuple(x if b == side else y for b, x, y in zip(mask, z, z0))
            assert any(table[pivot] * value !=
                       (count(splice(z, 0)) - eps) * (count(splice(z, 1)) - eps)
                       for z, value in zip(words, table))
        def functional(f):
            return sum(value * (1 + sum(signs[v] * char(z, stars[v]) for v in vertices))
                       for z, value in zip(words, f)) / Q(len(words))
        assert functional(table) == -eps
    minimum = 1
    for pin in product((-1, 0, 1), repeat=6):
        cylinder = [int(all(not p or p == x for p, x in zip(pin, z))) for z in words]
        value = functional(cylinder)
        minimum = min(minimum, value)
        if sum(bool(p) for p in pin) <= 3:
            assert value >= 0
        assert value >= 0 or (-value)**3 <= Q(1, 16)  # k=3, d+1=4
    # Lee Theorem 1.4 at its stated shift for order 0,1,2,3, cutwidth four.
    eps = Q(1, 32)
    for z in words:
        boundary, sign, result = set(), 1, 0
        for v in vertices:
            cutword = [z[i] for i in sorted(boundary)]
            term = weak_parity(cutword, -eps*sign) if cutword else 1-eps*sign
            result += bad(z, v) * term
            boundary ^= stars[v]
            sign *= signs[v]
        assert result == count(z) - eps
    print("K4: 93 product cuts, 729 cylinders, min", minimum,
          "upper shift", eps, "on", len(words), "words")


if __name__ == "__main__":
    check_moments()
    check_common_event()
    check_slices()
    check_base()
