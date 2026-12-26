"""Stress sparse weight selection, retaining at most one list per block."""

from itertools import combinations, product

from glue import falls


def selections():
    cases = spans = 0
    for n in range(1, 8):
        for labels in product((0, 1), repeat=n):
            original = falls(labels)
            for m in range(1, n+1):
                for idx in combinations(range(n), m):
                    kept = tuple(labels[i] for i in idx)
                    assert falls(kept) <= original
                    cases += 1
    # Exhaust choices of selected weight both at the first and each
    # successive enable, with all varying offsets for small data widths.
    for n in range(3, 43):
        central = list(range((n+2)//3, 2*n//3+1))
        for k in range(1, 6):
            for ell in range(1, 8):
                for kept in combinations(central, k*ell):
                    fixed = n//8
                    spare = 3*n//4
                    prefix = [t-fixed-i for i, t in enumerate(kept)]
                    assert 0 <= prefix[0] <= prefix[-1] <= spare
                    assert prefix == sorted(prefix)
                    increments = [b-a for a, b in zip(prefix, prefix[1:])]
                    for i in range(len(kept)):
                        used = prefix[0]+sum(mult for j, mult in enumerate(increments)
                                             if i >= j+1)
                        assert fixed+i+used == kept[i]
                    spans += 1
    print("label subsequences", cases, "sparse padding lists", spans)


def regroup():
    # Block types (first, last, drops, selected weight count).
    # Counts need not be the numbers of attained transcript keys.
    kinds = [(0, 0, 0, 1), (1, 1, 0, 4), (0, 1, 0, 2),
             (1, 0, 1, 5), (0, 1, 2, 7), (1, 0, 3, 10)]
    cases = exact = 0
    for blocks in product(kinds, repeat=6):
        d = sum(b[2] for b in blocks) + sum(x[1] > y[0] for x, y in zip(blocks, blocks[1:]))
        weights = sum(b[3] for b in blocks)
        for cap in range(1+max(b[2] for b in blocks), 9):
            groups = []
            for a, b, cost, size in blocks:
                if groups:
                    first, last, drops, width = groups[-1]
                    new = drops+cost+(last > a)
                    if new < cap:
                        groups[-1] = first, b, new, width+size
                        continue
                groups.append((a, b, cost, size))
            assert len(groups)//2*cap <= d
            upper = d+2*(d//cap)+1
            total = sum(g[2]+1 for g in groups)
            assert total <= upper
            assert any(size >= (weights//upper)*(cost+1)
                       for _, _, cost, size in groups)
            cases += 1
            exact += upper == total
    print("groupings", cases, "upper bound attained", exact)


if __name__ == "__main__":
    selections()
    regroup()
