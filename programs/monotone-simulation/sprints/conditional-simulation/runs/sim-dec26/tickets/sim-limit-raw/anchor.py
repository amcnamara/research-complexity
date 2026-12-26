"""Exact checks of anchored clique terms and disjoint-petal probabilities."""
from fractions import Fraction as F
from itertools import combinations, product


def check():
    free = 4
    edges = [(1 << i) | (1 << j) for i, j in combinations(range(free), 2)]
    edges += [1 << i for i in range(free) for _ in range(2)]
    subsets = range(1 << free)
    terms = [sum(1 << i for i, e in enumerate(edges) if e & s == e)
             for s in subsets]
    assert terms[0] == 0
    hits = merges = petals = 0
    for a, s in product(subsets, repeat=2):
        assert (terms[a] & terms[s] == terms[a]) == (a & s == a)
        hits += 1
        for b in subsets:
            m = terms[a | b]
            assert (terms[a] | terms[b]) & ~m == 0
            assert (m & ~terms[s] == 0) == ((terms[a] | terms[b]) & ~terms[s] == 0)
            merges += 1
    # Pure maps strengthen singleton and ordinary inputs. A pair of
    # anchors has no input edge of its own.
    for idx, e in enumerate(edges):
        assert terms[e] & (1 << idx)
        for s in subsets:
            assert bool(terms[s] & (1 << idx)) == (terms[e] & ~terms[s] == 0)
    for r in (2, 3, 4):
        for family in combinations(subsets, r):
            if len({v.bit_count() for v in family}) != 1:
                continue
            cores = {a & b for a, b in combinations(family, 2)}
            if len(cores) != 1:
                continue
            c = terms[cores.pop()]
            parts = [terms[a] & ~c for a in family]
            assert all(a & b == 0 for a, b in combinations(parts, 2))
            # Generate all assignments on the relevant edges. Terms can
            # range over only these positions.
            support = c | sum(parts)
            positions = [1 << i for i in range(len(edges)) if support & (1 << i)]
            failed = [0]*(len(positions)+1)
            for values in product((0, 1), repeat=len(positions)):
                x = sum(b*v for b, v in zip(positions, values))
                if x & c == c and all(x & d != d for d in parts):
                    failed[x.bit_count()] += 1
            for p in (F(1, 3), F(1, 2), F(3, 4)):
                actual = sum(n*p**i*(1-p)**(len(positions)-i)
                             for i, n in enumerate(failed))
                expected = p**c.bit_count()*(1-p**parts[0].bit_count())**r
                assert actual == expected
                petals += 1
    return hits, merges, petals


if __name__ == "__main__":
    print("containments, merges, petal masses", *check())
