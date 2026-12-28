"""Finite sign, guard and rank checks for (17)-(19) on a single host."""
from itertools import combinations, product

from routes import build


def check_modes():
    adj, tops, free, src, _ = build(5, 2, True)
    modes = tuple(tops)
    vertices = set(range(len(adj)))
    sites = {p[0] for p in free}
    assert len(sites) == len(src)
    bottoms = {i: tops[i] - sites for i in modes}
    zero_row = {(v, ()) for v in vertices}
    assert zero_row <= set.union(*bottoms.values())
    assert {v for v, _ in set.intersection(*tops.values())} < vertices
    for i, j in product(modes, repeat=2):
        assert (bottoms[i] <= tops[j]) == (i == j)
    # One charge fixed throughout, at u. On edge uv put table (0,1),
    # all other tables (0,0). These are exactly the enabled column tuples.
    u, v = 0, adj[0][0]
    column = {(a, t) for a in vertices for k in range(5)
              for t in combinations(sorted(adj[a]), k)
              if (a != u or v in t) and (a != v or u not in t)}
    assert len(column) == 16*(len(adj)-1)
    for word in (zero_row, column):
        assert {v for v, _ in word} == vertices
        assert not any(b <= word for b in bottoms.values())
        assert not any(word <= top for top in tops.values())
        # Both endpoints therefore have F_- = 0, F_+ = 1, independent
        # of the local decisions in (18).
    print("shared-mode host", len(adj), "cross checks", 4, "opposite signs", 2)


def check_guards():
    # Abstract all compatible configurations of two maps. P is the raw
    # weight bound, M bounds each extracted weight. Use arbitrary local
    # decisions allowed by (18), including where there is no constraint.
    M, P = 3, 7
    cases = extreme = 0
    flags = tuple(product((False, True), repeat=2))
    for G, L in product(flags, repeat=2):
        if (G[0] and L[1]) or (G[1] and L[0]):
            continue
        for x in product(range(M+1), repeat=2):
            low = min([M] + [t for l, t in zip(L, x) if l])
            high = max([0] + [t for g, t in zip(G, x) if g])
            for j in range(1, M+1):
                assert (low >= j) == all(not l or t >= j for l, t in zip(L, x))
                assert (high >= j) == any(g and t >= j for g, t in zip(G, x))
            B = any(G)
            R = high if B else low
            for c, k, raw in product((1, 3), range(1, 5), range(P+1)):
                half = 1 << (k-1)
                width = (P+c*M+half)//half
                selected = [int(B)]
                # After the first NOT, take the comparison for the live phase.
                for d in range(k-1):
                    j = (2*(sum(t << (d-i-1) for i, t in enumerate(selected[1:])))+1)
                    threshold = (j << (k-2-d))*width
                    selected.append(int((not B and raw+c*low >= threshold)
                                        or (B and raw+c*high >= threshold)))
                assert sum(bit << (k-1-d) for d, bit in enumerate(selected)) == (
                    B*half + (raw+c*R)//width)
                cases += 1
            for f, D, H in product(flags, flags, (False, True)):
                if all(L) and H:
                    continue
                if any((t >= R and a and not b) or (t <= R and not a and b)
                       for t, a, b in zip(x, f, D)):
                    continue
                fm = all(G) or any(g and d for g, d in zip(G, D))
                fp = H and all(not l or d for l, d in zip(L, D))
                if any(g and a for g, a in zip(G, f)):
                    assert fm
                if not all(G) and not any(g and a for g, a in zip(G, f)):
                    assert not fm
                if H and all(not l or a for l, a in zip(L, f)):
                    assert fp
                if any(l and not a for l, a in zip(L, f)):
                    assert not fp
                extreme += 1
    print("phase ranks", cases, "compatible decision tests", extreme)


if __name__ == "__main__":
    check_modes()
    check_guards()
