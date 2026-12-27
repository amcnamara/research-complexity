"""Check both full proof layers and the overlap of maximal rectangles."""
from itertools import combinations, product
from math import comb

N, Q = 8, 17
SITES = set(range(N))


def graph(a, b, side):
    return [i*Q + (a*(i+side*N)+b) % Q for i in range(N)]


def graphs():
    for a, b in product(range(Q), repeat=2):
        yield graph(a, b, 0), graph(a, b, 1)


def sites(pair):
    return {p//Q for p in pair}


def test():
    # Small field, disjoint left and right evaluation points.
    blocks = list(graphs())
    for i, j in combinations(SITES, 2):
        outcomes = {(side*Q + row[side][i] % Q, other*Q + row[other][j] % Q)
                    for row in blocks for side, other in product(range(2), repeat=2)}
        assert len(outcomes) == (2*Q)**2
    rows = list(combinations(range(N*Q), 2))
    named = []
    for side in [0, 1]:
        # All valid two-point observations prescribe a unique graph.
        by_pair = {}
        for index, row in enumerate(blocks):
            for p in combinations(row[side], 2):
                assert p not in by_pair
                by_pair[p] = index
        assert len(by_pair) == comb(N, 2)*Q**2
        assert all((p in by_pair) == (len(sites(p)) == 2) for p in rows)
        named.append(by_pair)

    index = 13
    chosen = blocks[index]
    reject = [{}, {}]
    for i, side in enumerate(chosen):
        for p in combinations(side, 2):
            bad = {q for q in rows if named[1-i].get(q) == named[i][p]
                   and sites(p).isdisjoint(sites(q))}
            allowed = {chosen[1-i][j] for j in SITES - sites(p)}
            assert bad == set(combinations(sorted(allowed), 2))
            reject[i][p] = bad

    def families(i, region):
        return set(combinations(sorted(chosen[i][j] for j in region), 2))

    common = [families(0, SITES), families(1, SITES)]
    count = overlap = 0
    for r in range(2, N-1):
        for subset in combinations(SITES, r):
            A = set(subset)
            left, right = families(0, A), families(1, SITES - A)
            # Double closure using full slices against all layer members.
            assert left == set.intersection(*(reject[1][q] for q in right))
            assert right == set.intersection(*(reject[0][p] for p in left))
            count += 1
            if {0, 1} <= A and not A & {2, 3}:
                overlap += 1
                common[0] &= left
                common[1] &= right
    assert count == 2**N - 2*(N+1) and overlap == 2**(N//2)
    assert common == [families(0, {0, 1}), families(1, {2, 3})]
    print("graphs", len(blocks), "sites", N, "layer", len(rows),
          "maximal for one graph", count, "sharing a pair", overlap)


if __name__ == "__main__":
    test()
