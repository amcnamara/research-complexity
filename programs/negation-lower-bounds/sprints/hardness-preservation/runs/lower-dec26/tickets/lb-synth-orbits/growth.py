"""Finite checks of the direct edge-substitution bound. No circuit search."""
from itertools import combinations, product
from math import comb, log, sqrt


def density():
    total = small = large = close = narrow = 0
    for u in list(range(3, 81)) + [127, 191, 255]:
        den = u*(u-1)
        for p in range(3, u+1):
            planted = p*(p-1)
            for c in range(2, p):
                j = c+1
                total += 1
                d, rem = divmod(u, c)
                balanced = den - c*d*(d-1) - 2*rem*d
                assert c*balanced >= (c-1)*den
                z = log(comb(u, j))-log(comb(p, j))
                if p < u:
                    assert z <= 2*j*(u/p)*sqrt((u-p)/u) + 1e-8
                else:
                    assert z == 0
                if z < 24:
                    continue
                small += 1
                if 2*p > u:
                    close += 1
                    if 2*c >= u:
                        large += 1
                    else:
                        narrow += 1
                        assert c*(u-p) >= 2*u
                assert 4*(balanced-planted)*u >= den*(u-p)
                least = (comb(j, 2)*den + planted-1)//planted
                assert 64*least*(balanced-planted) >= z*z*den
    assert min(close, large, narrow) > 0
    print("triples, log ratio at least 24, dense, many colours, fewer", total, small, close, large, narrow)


def used_pairs():
    # Generic source promise. For every p-vertex set the read subgraph
    # must need more than c colours. Enumerate all read sets on five
    # vertices and all colouring words to check the density lower bound.
    u = 5
    edges = list(combinations(range(u), 2))
    masks = range(1 << len(edges))
    all_p = tested = admissible = balanced_cases = 0
    for p in range(3, u+1):
        plants = [sum(1 << i for i, (a, b) in enumerate(edges) if a in s and b in s)
                  for s in combinations(range(u), p)]
        for c in range(2, p):
            cols = list(product(range(c), repeat=u))
            colour = {sum(1 << i for i, (a, b) in enumerate(edges) if q[a] != q[b])
                      for q in cols}
            balanced = {m for m in colour if m.bit_count() == max(v.bit_count() for v in colour)}
            all_p += 1
            for read in masks:
                tested += 1
                if c == p-1:
                    ok = all(all((read & y) & ~n for n in balanced) for y in plants)
                    assert ok == (read == len(masks)-1)
                    balanced_cases += 1
                if all(all((read & y) & ~n for n in colour) for y in plants):
                    admissible += 1
                    assert all((read & y).bit_count() >= comb(c+1, 2) for y in plants)
                    assert read.bit_count()*comb(p, 2) >= comb(c+1, 2)*len(edges)
    print("source choices, read masks, admissible, balanced tests", all_p, tested, admissible, balanced_cases)


if __name__ == "__main__":
    used_pairs()
    density()
