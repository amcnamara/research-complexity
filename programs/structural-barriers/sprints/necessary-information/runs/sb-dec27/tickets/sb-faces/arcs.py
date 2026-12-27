"""Fixed finite projection tests on 23 residues in arcs.md.

All comparisons after the combinatorial reductions use integers.
The third axis can be arbitrary in the last two tests.
"""
from itertools import combinations, product
from math import comb

N = 23
ARC = {s: [sum(1 << i for i in range(N) if (s*i-j) % N < 11)
           for j in range(N)] for s in range(1, 12)}


def steps():
    good = {(a, b) for a, b in combinations(ARC, 2)
            if min((i & j).bit_count() for i, j in product(ARC[a], ARC[b])) >= 5}
    assert {b for a, b in good if a == 1} == {2, 4, 6, 11}
    triples = [(1, b, c) for b, c in good
               if (1, b) in good and (1, c) in good]
    assert sorted(triples) == [(1, 2, 4), (1, 2, 11), (1, 6, 11)]
    assert min((ARC[1][0] & y & z).bit_count()
               for y, z in product(ARC[2], ARC[4])) == 2
    print("Allowed normalized triples:", triples)


def third_axis():
    # Translate an arbitrary candidate to contain 0. Test all remaining ten bits.
    first = ARC[1] + ARC[4]
    pairs = {a & b for a, b in product(ARC[1], ARC[4])}
    rows = []
    for r in combinations(range(1, N), 10):
        x = 1 + sum(1 << i for i in r)
        if all((x & a).bit_count() >= 5 for a in first) and all(
                (x & p).bit_count() >= 2 for p in pairs):
            rows.append(x)
    assert set(rows) == {x for x in ARC[2] if x & 1} and len(rows) == 11
    print("Third-axis count at size 11:", len(rows), "of", comb(22, 10))


def representatives():
    for r in combinations(range(1, N), 5):
        a = (0,) + r
        if a == min(tuple(sorted((i-j) % N for i in a)) for j in a):
            yield sum(1 << i for i in a)


def pairmin(d):
    return min(d[i] + d[(i+11) % N] for i in range(N))


def evaluate(axes, cap, total, strict, mixed):
    """Return the lowest bound remaining after each six-set has a certificate."""
    excess = N*cap - 11*total
    base = total - 2*cap
    assert excess >= 0 and base > 0 and N*base + 2*excess == total

    def price(d):
        return base*sum(d) + excess*pairmin(d)

    def mixed_price(d):
        loss = max(0, sum(d)-11*pairmin(d)-4)
        return price(d) - excess*(1 + loss)

    def enough(x):
        return x >= 9*cap if strict else x > 9*cap

    def ceil_load(d):
        return (price(d) + (cap if strict else cap-1)) // cap

    pure = axes[:-1] if mixed else axes
    reps = list(representatives())
    assert N*len(reps) == comb(N, 6)
    refined = 0
    best = 10**6
    for r in reps:
        minimum = {s: [max(4, 7-(r & x).bit_count()) for x in ARC[s]] for s in axes}
        if enough(max(price(minimum[s]) for s in pure)):
            continue
        refined += 1
        cost = []
        for s in axes:
            row = minimum[s]
            for j, x in enumerate(ARC[s]):
                for t in pure:
                    if t == s:
                        continue
                    d = [max(7-(x & y).bit_count(), 3-(r & x & y).bit_count(), 0)
                         for y in ARC[t]]
                    row[j] = max(row[j], ceil_load(d))
            cost.append(price(row) if s in pure else mixed_price(row))
        best = min(best, max(cost))
        assert enough(max(cost)), (axes, cap, total, r, cost)
    print(axes, "cap", cap, "mass", total, "representatives", len(reps),
          "refined", refined, "minimum after refinement", best, "budget", 9*cap)


if __name__ == "__main__":
    steps()
    third_axis()
    evaluate((1, 2, 4), 15, 31, True, False)
    evaluate((1, 2), 14, 29, True, False)
    evaluate((1, 4, 2), 34, 71, False, True)
