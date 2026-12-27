"""Finite adverse checks for thresholds.md and mixed.md. Python 3.10+."""
from collections import defaultdict
from functools import reduce
from itertools import combinations, permutations, product
from fractions import Fraction
from math import comb, factorial
from operator import xor
from random import Random

# Subdivide one edge of K4. Vertex 4 has the charge. Use two addresses.
OLD = list(combinations(range(4), 2))[1:] + [(0, 4), (1, 4)]
INC = [[i for i, e in enumerate(OLD) if u in e] for u in range(5)]
PORT = [(u, tuple(zip(es, h))) for u, es in enumerate(INC)
        for h in product(range(2), repeat=len(es))]
L, J = 2, 3
R = L * (1 + 2 * len(OLD))
CASES = 1 << (2 * len(OLD))
ALL = (1 << CASES) - 1
# The bit at position x of RAIL[i] is bit i of x.
RAIL = [ALL // ((1 << (1 << i)) + 1) << (1 << i)
        for i in range(2 * len(OLD))]
assert len(PORT) == 36 and len(OLD) == 7
assert all(x.bit_count() == CASES // 2 for x in RAIL)


def parity(bits):
    return reduce(xor, bits, 0)


def projection():
    """Compare actual host port masks on all cases in parallel."""
    rng = Random(25)
    inc, edges, groups, regions = [], [], [], defaultdict(list)

    def vertex():
        inc.append([])
        return len(inc) - 1

    def edge(u, v, g=None):
        assert u != v
        i = len(edges)
        inc[u].append(i)
        inc[v].append(i)
        edges.append((u, v))
        groups.append(g)
        return i

    center, labels = {}, []
    for j in range(J):
        special = rng.sample(range(L), L)
        ordinary = iter(rng.sample(range(L, R), R - L))
        lab = {(i, e, h): next(ordinary)
               for i, e, h in product(range(L), range(len(OLD)), range(2))}
        labels.append((special, lab))
        for i, (u, port) in product(range(L), PORT):
            triple = [lab[i, e, h] for e, h in port]
            if u == 4:
                triple.append(special[i])
            assert len(set(triple)) == 3
            c = vertex()
            center[c] = j, i, u, port
            for g in triple:
                a, b = vertex(), vertex()
                edge(c, a, g)
                edge(a, b, g)
                regions[g].append(b)

    # Each region is a path. Complete to a simple four-regular host by
    # attaching a distinct new vertex per missing incidence, then a
    # cycle with an opposite matching on the new vertices.
    inner = {}
    for g in range(R):
        row = regions[g]
        inner[g] = [edge(x, y, g) for x, y in zip(row, row[1:])]
    charge_sites = {regions[g][0] for g in range(L)}
    needs = [v for v, es in enumerate(inc) for _ in range(4 - len(es))]
    aux = [vertex() for _ in needs]
    for a, b in zip(needs, aux):
        edge(a, b)
    for a, b in zip(aux, aux[1:] + aux[:1]):
        edge(a, b)
    n = len(aux) // 2
    for a, b in zip(aux[:n], aux[n:]):
        edge(a, b)
    assert all(len(es) == 4 for es in inc)
    assert len(set(map(frozenset, edges))) == len(edges)
    assert all(a not in center or b not in center for a, b in edges)
    actual = aux[-1]
    order = [actual]
    parent = {actual: None}
    for v in order:
        for e in inc[v]:
            a, b = edges[e]
            w = a ^ b ^ v
            if w not in parent:
                parent[w] = v, e
                order.append(w)
    assert len(order) == len(inc)

    def mask(site):
        chosen = set()
        while site != actual:
            site, e = parent[site]
            chosen.add(e)
        return chosen

    def flip(gauge):
        # Independent flips on all four edges of the chosen centers.
        affected = {e for c, (j, *_) in center.items() if gauge >> j & 1
                    for e in inc[c]}
        delta = [sum((e in affected) << i for i, e in enumerate(es))
                 for es in inc]
        return affected, delta

    fixed = {}
    for v, es in enumerate(inc):
        if v in center:
            continue
        used = sum((groups[e] is not None) << i for i, e in enumerate(es))
        fixed[v] = [h for h in range(16) if not h & ~used
                    and h.bit_count() % 2 == (v in charge_sites)]
        assert fixed[v]

    def pos(alt):
        # Cartesian product of both positive leaves.
        bits = [0] * len(edges)
        selected = {}
        for c, (j, i, _, port) in center.items():
            s = ALL if j == alt else 0
            for e, h in port:
                rail = RAIL[i * len(OLD) + e]
                s &= rail if h else ALL ^ rail
            selected[c] = s
            for e in inc[c][:3]:
                a, u = edges[e]
                assert a == c
                bits[e] = bits[inc[u][1]] = s
        for g in range(R):
            # Child-to-parent on the region tree.
            for v, e in reversed(list(zip(regions[g][1:], inner[g]))):
                bits[e] = parity(bits[f] for f in inc[v] if f != e)
        return selected, bits

    def neg(alt, i):
        # All two-bit tables for this leaf. All other variables can be on.
        special, lab = labels[alt]
        slopes = [0] * R
        slopes[special[i]] = ALL
        for (leaf, e, h), g in lab.items():
            if leaf == i:
                slopes[g] = RAIL[2 * e + h]
        enabled = {}
        for c, (j, leaf, u, port) in center.items():
            val = ALL if j == alt else 0
            if leaf == i and j == alt:
                val ^= parity(RAIL[2 * e + h] for e, h in port)
                if u == 4:
                    val ^= ALL
            enabled[c] = val
        correction = mask(regions[special[i]][0])
        tables = []
        for e, g in enumerate(groups):
            p = ALL if e in correction else 0
            tables.append((p, p ^ (slopes[g] if g is not None else 0)))
        return enabled, tables

    positive_count = negative_count = 0
    for alt in range(J):
        selected, bits = pos(alt)
        for gauge in range(1 << J):
            affected, delta = flip(gauge)
            # Smallest common padding for acceptance.
            for v, es in enumerate(inc):
                seen = 0
                rows = (0, 7) if v in center else fixed[v]
                for row in rows:
                    permuted = row ^ delta[v]
                    s = selected[v] if v in center and row == 7 else ALL
                    for i, e in enumerate(es):
                        actual_bit = bits[e] ^ (ALL if e in affected else 0)
                        s &= actual_bit if permuted >> i & 1 else ALL ^ actual_bit
                    seen |= s
                assert seen == ALL, (alt, gauge, v)
            positive_count += CASES
            for leaf in range(L):
                enabled, tables = neg(alt, leaf)
                # Largest common padding for rejection. Other leaves of
                # the same alternative are entirely on.
                for v, es in enumerate(inc):
                    rows = (0, 8, 7) if v in center else fixed[v]
                    for row in rows:
                        permuted = row ^ delta[v]
                        value = parity(tables[e][(permuted >> i & 1) ^ (e in affected)]
                                       for i, e in enumerate(es))
                        err = value ^ (ALL if v == actual else 0)
                        live = enabled[v] if v in center and row == 7 else ALL
                        assert not err & live, (alt, gauge, leaf, v, row)
                negative_count += CASES
    print(f"{len(inc)} vertices, {len(center)} centers, "
          f"{positive_count} positives, {negative_count} negatives")



def counting():
    n = 4
    masks = range(1 << n)
    orders = list(permutations(range(n)))
    # Exact probability of a particular subset under p uniform on [0,1/2].
    def prob(deg, ones):
        return sum(Fraction((-1)**h * comb(deg - ones, h),
                            (ones + h + 1) * 2**(ones + h))
                   for h in range(deg - ones + 1))

    assert sum(prob(n, s.bit_count()) for s in masks) == 1
    examples = [
        [(0, 0)] * n,
        [(1, 1)] * n,
        [(0, 10**25), (0, 1), (0, 1), (0, 1)],
        [(0, 1 << (20 * i)) for i in range(n)],
        [(1, 9), (9, 2), (3, 9), (4, 7)],
        [(0, 17), (12, 4), (8, 0), (0, 0)],
    ]
    samples, continuous = 0, 0
    for pairs, shift in product(examples, [-1, 0, 1, 2, 8]):
        heavier = [max(pair) for pair in pairs]
        order = sorted(range(n), key=heavier.__getitem__, reverse=True)
        # Conditional sums in the two experiments. Offsets are allowed
        # to be correlated with all the flips, even for tied weights.
        finite_hits, finite_peak, finite_pivots = 0, 0, 0
        cont_hits = cont_peak = cont_pivots = Fraction(0)
        for flip in masks:
            var = [x[flip >> i & 1] for i, x in enumerate(pairs)]
            pad = [x[1 - (flip >> i & 1)] for i, x in enumerate(pairs)]
            limit = shift + sum((i + 1) * (flip >> i & 1) for i in range(n))
            ok = sum(1 << i for i in range(n) if pad[i] >= var[i])

            def peak(eligible):
                v = m = 0
                for i in order:
                    v += -7 if eligible >> i & 1 else 1
                    m = max(m, v)
                return m

            def deficit(s):
                return limit - sum(x for i, x in enumerate(pad) if s >> i & 1)

            nodes = {}
            derivative = integrated = Fraction(0)
            for s in masks:
                gap = deficit(s)
                hits = sum(0 < gap <= v for v in var)
                piv = sum(0 < gap <= d and not s >> i & 1
                          for i, d in enumerate(pad))
                extra = peak(ok & ~s)
                assert hits <= 8 * piv + extra
                nodes[s] = hits, piv
                j = s.bit_count()
                mass = prob(n, j)
                cont_hits += mass * hits
                cont_peak += mass * extra
                cont_pivots += mass * piv
                integrated += mass * piv
                # Sum partial derivatives, then multiply by (1-p).
                for i in range(n):
                    if s >> i & 1:
                        continue
                    dif = int(deficit(s | (1 << i)) <= 0) - int(gap <= 0)
                    derivative += (prob(n - 1, j) - prob(n, j + 1)) * dif
                continuous += 1
            assert derivative == integrated <= 2

            increases = [0] * n
            pivot_bound = [Fraction(0) for _ in range(n)]
            for insert, perm in product(masks, orders):
                extra = peak(ok & ~insert)
                s = 0
                for h, i in enumerate(perm):
                    hits, piv = nodes[s]
                    assert hits <= 8 * piv + extra
                    finite_hits += hits
                    finite_peak += extra
                    finite_pivots += piv
                    pivot_bound[h] += Fraction(piv, 2 * (n - s.bit_count()))
                    new = s | (insert & (1 << i))
                    increases[h] += int(deficit(s) > 0 >= deficit(new))
                    s = new
                    samples += 1
            assert increases == pivot_bound
            assert sum(increases) <= factorial(n) * 2**n
        for hits, pivots, overshoot, count in (
                (finite_hits, finite_pivots, finite_peak, factorial(n) * n * 4**n),
                (cont_hits, cont_pivots, cont_peak, 2**n)):
            assert hits <= 8 * pivots + overshoot <= 24 * count
            assert pivots <= 2 * count and overshoot <= 8 * count
    print(f"{samples} finite permutation cases, {continuous} exact integral terms")


if __name__ == "__main__":
    projection()
    counting()
