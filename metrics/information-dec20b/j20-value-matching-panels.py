"""Exact small controls for switching, union collisions and regrouping exponents."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def matchings(r):
    perm = list(permutations(range(r)))
    return [tuple((i, p[i], s[i]) for i in range(r))
            for p, s in product(perm, repeat=2)]


def switching(r):
    seen = set()
    for matching in matchings(r):
        for e, f, g in permutations(matching, 3):
            old = [e, f, g]
            new = {(old[i][0], old[(i+1) % 3][1], old[(i+2) % 3][2])
                   for i in range(3)}
            result = tuple(sorted((set(matching)-set(old)) | new))
            assert all(len(set(col)) == r for col in zip(*result))
            assert (e, result) not in seen
            seen.add((e, result))
    assert len(seen) == factorial(r)**2 * r*(r-1)*(r-2)
    return len(seen)


def panel():
    # Stress geometry on larger-than-sqrt panels with shared unions.
    models = matchings(3)
    first = tuple(product(*([(0, 1)]*3)))
    paths = collisions = 0
    for signs in product((-1, 1), repeat=6):
        tilt = {e: 1 + F(prod(signs[2*i+v] for i, v in enumerate(e)), 2)
                for e in first}
        weights = [prod(tilt.get(e, 1) for e in model) for model in models]
        sites = [(int(signs[2*i] == signs[2*i+1]), 2) for i in range(3)]
        second = set(product(*sites))
        triples = set(second)
        reply_map = []
        for ys in product((-1, 1), repeat=6):
            reply_map.append({e: 1 + F(prod(ys[2*i+sites[i].index(v)]
                                             for i, v in enumerate(e)), 2)
                              for e in triples})
        for threshold in (1, 2):
            active = second-set(first) if threshold == 1 else second
            law = defaultdict(F)
            for model, w in zip(models, weights):
                law[tuple(e for e in model if e in active)] += w/sum(weights)
            assert sum(law.values()) == 1
            probs = [sum(w*prod(table[e] for e in block) for block, w in law.items())
                     for table in reply_map]
            assert sum(probs) == 64
            chi = sum((p-1)**2 for p in probs)/64
            by_union = defaultdict(F)
            by_set = defaultdict(F)
            moments = defaultdict(F)
            for block, w in law.items():
                for j in range(1, len(block)+1):
                    moments[j] += comb(len(block), j)*w
                    for subset in combinations(block, j):
                        vertices = frozenset((i, v) for e in subset
                                             for i, v in enumerate(e))
                        by_union[vertices] += w/2**j
                        by_set[subset] += w/2**j
            assert chi == sum(x*x for x in by_union.values())
            assert chi <= sum(x*x/4**j for j, x in moments.items())
            collisions += int(chi > sum(x*x for x in by_set.values()))
            paths += 64
    assert collisions > 0
    return paths, collisions


def exponents():
    # Units of .001. Log powers in p give arbitrarily small positive slack.
    delta, cutoff, flat = 1, 1470, -496
    rank = 2*(1500+delta-cutoff)
    sup = 1000+delta-cutoff
    assert rank == 62 and sup == -469
    assert sup < -400 and rank-400+220 < 0
    assert 200 < 220
    assert rank+2*flat+1000 < 100
    assert 1500+delta+3*flat+1000 < 1500
    assert cutoff+3*flat+1500 < 1500
    assert 1000+flat+delta < 1500
    return rank, sup, 1500+delta+3*flat+1000, cutoff+3*flat+1500


if __name__ == "__main__":
    print("switches", [switching(m) for m in (3, 4, 5)])
    print("two-step paths and strict union collisions", panel())
    print("rank, vector sup, remainder powers (thousandths)", exponents())
