"""Small exhaustive tests for path scores and two-level separation."""
from itertools import combinations_with_replacement, product


def path_scores():
    signs = (1, 1, 0, 0, 0)
    vertices = range(len(signs))
    arcs = [(a, b) for a, b in product(vertices, repeat=2) if signs[a] != signs[b]]
    # Record, for each assignment, which weak edges it permits.
    table = {}
    for k in (1, 2, 3):
        permitted = set()
        for ranks in product(range(k), repeat=len(signs)):
            z = [2*j+b for j, b in zip(ranks, signs)]
            permitted.add(sum(1 << i for i, (a, b) in enumerate(arcs) if z[a] < z[b]))
        table[k] = permitted
    success = count = 0
    for mask in range(1 << len(arcs)):
        edges = [(a, b) for i, (a, b) in enumerate(arcs) if mask >> i & 1]
        for k, permits in table.items():
            live = {a for a in vertices if signs[a]}
            score = list(signs)
            for length in range(2, 2*k+1):
                live = {b for a, b in edges if a in live}
                for b in live:
                    score[b] = length
            possible = any(mask & ~p == 0 for p in permits)
            assert possible == (not live)
            if possible:
                assert all(score[a] < 2*k and score[a] % 2 == signs[a] for a in vertices)
                assert all(score[a] < score[b] for a, b in edges)
                success += 1
            count += 1
    print("Directed relation and capacity cases, successful scores", count, success)


def bounds():
    count = strict = 0
    for k in range(1, 8):
        t = 2*k-1
        for data in product((0, 1), repeat=t):
            hit = (1,)+data+(0,)
            for z in range(t+1):
                if any(not hit[j] for j in range(z, -1, -2)):
                    continue
                if any(hit[j] for j in range(z+1, t+2, 2)):
                    continue
                lo = hit.index(0)-1
                hi = max(j for j, value in enumerate(hit) if value)
                assert lo <= z <= hi and lo % 2 == hi % 2 == z % 2
                strict += lo < z < hi
                count += 1
    print("Sandwich cases, both bounds strict", count, strict)


def quantiles():
    # A and B use equally weighted points, with repetition allowing tied
    # scores. Vary the common absolute amount retained from each side.
    samples = list(combinations_with_replacement(range(7), 5))
    checked = total = 0
    for a, b in product(samples, repeat=2):
        for r in range(1, 6):
            total += 1
            drop = sum(a[:r])-sum(b[-r:])
            if drop <= 0:
                continue
            u, v = a[r-1], b[-r]
            assert r*(u-v) >= drop
            assert sum(x < u for x in a) < r and sum(x > v for x in b) < r
            checked += 1
    print("Tail comparisons, positive mean gaps", total, checked)


if __name__ == "__main__":
    path_scores()
    bounds()
    quantiles()
