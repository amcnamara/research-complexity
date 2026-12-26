"""Finite checks of the matching extension and two-stage sampling arguments."""
from fractions import Fraction
from itertools import permutations


def subsets(bits):
    s = bits
    while True:
        yield s
        if not s:
            return
        s = (s - 1) & bits


def occupied(m, side):
    return sum((1 << i) for i in range(side) if m & (((1 << side)-1) << (i*side)))


def columns(m, side):
    return sum((1 << j) for j in range(side)
               if any(m & (1 << (side*i+j)) for i in range(side)))


def greedy(monomials, boards, p):
    # Column elimination in the order shared by all row sets.
    # Each pivot stores the functional evaluated on that normalized vector.
    values, kept, pivots = {}, set(), []
    for m in monomials:
        v = [int((y & m) == m) for y in boards]
        score = 0
        for i, pivot, price in pivots:
            coeff = v[i]
            score = (score + coeff * price) % p
            v = [(a - coeff*b) % p for a, b in zip(v, pivot)]
        if any(v):
            i = next(i for i, a in enumerate(v) if a)
            inv = pow(v[i], -1, p)
            values[m] = int(m == 0)
            kept.add(m)
            pivots.append((i, [(a*inv) % p for a in v], (values[m]-score)*inv % p))
        else:
            values[m] = score
    assert len(kept) == len(boards) and values[0] == 1
    for m in monomials:
        assert values[m] == sum(values[y] for y in boards if m & y == m) % p
    return kept, values


def check_maps(p):
    fixed, dependent, failed = 0, 0, 0
    for graph in range(1 << 9):
        matchings = {q: occupied(q, 3) for q in subsets(graph)
                     if occupied(q, 3).bit_count() == columns(q, 3).bit_count() == q.bit_count()}
        layers = {}
        for q, rows in matchings.items():
            layers.setdefault(rows, []).append(q)
        maps = {v: greedy(sorted((q for q, rows in matchings.items() if rows & v == rows),
                                  key=lambda q: (q.bit_count(), q)), layer, p)
                for v, layer in layers.items()}
        for v, big in layers.items():
            for t in subsets(v):
                if t == v:
                    continue
                small = layers[t]
                edge_set = sum(7 << (3*i) for i in range(3) if t & (1 << i))
                outside = {y & ~edge_set for y in big}
                uniform = any(all((y | extra) in big for y in small) for extra in outside)
                extends = {y & edge_set for y in big} == set(small)
                assert uniform == any(not (columns(extra, 3) & columns(graph & edge_set, 3))
                                      for extra in outside)
                b1, l1 = maps[t]
                b2, l2 = maps[v]
                agrees = all(l1[q] == l2[q] for q in l1)
                if uniform:
                    fixed += 1
                    assert b1 <= b2 and agrees
                elif extends:
                    dependent += 1
                    failed += int(not agrees)
        # The first two rows share just the first two columns.
        if graph == 3 | (3 << 3):
            assert maps[2][1][1 << 3] == 0
            assert maps[3][1][1 << 3] == 1
    assert failed > 0
    print(f"F{p} graphs=512 fixed={fixed} dependent={dependent} unequal={failed}")


def weighted_survival(n, positives, forbidden):
    """Exact conditional generating function using the actual six draws per row."""
    h = n // 2
    k = n - h
    terms = positives | forbidden
    total = Fraction()
    survival = paths = 0
    for rows in permutations(range(2*n), k):
        for cols in permutations(range(n), k):
            paths += 1
            if any(e in forbidden for e in zip(rows, cols)):
                continue
            survival += 1
            weight = Fraction(1)
            for i in range(2*n):
                if i in rows:
                    continue
                b = sum((i, j) in terms for j in range(n) if j not in cols)
                p = 1 - Fraction(h-b, h)**6
                weight *= 1 + p/72
            total += weight
    mean = total/paths
    # exp(1/4) < 1/(1-1/4), so this is a relaxed rational test.
    assert Fraction(survival, paths) <= mean <= Fraction(4, 3)
    return survival, paths, mean


def sampling():
    n = 4
    row = {(0, j) for j in range(n)}
    diag = {(i+1, i) for i in range(n)}
    board = {(i, j) for i in range(2*n) for j in range(n)}
    tests = [
        ("bare", set(), row),
        ("two rows", set(), row | {(1, j) for j in range(n)}),
        ("positives", diag, row),
        ("mixed", {(2, 1)}, row | (diag - {(2, 1)})),
        ("thin", set(), row | {(i, i % n) for i in range(1, 2*n)}),
        ("dense", set(), board - diag),
        ("complete", set(), board)
    ]
    for name, pos, neg in tests:
        survived, paths, mean = weighted_survival(n, pos, neg)
        assert paths == 672
        print(name, survived, "of", paths, "weighted mean", mean, f"({float(mean):.6f})")


if __name__ == "__main__":
    for field in (2, 3):
        check_maps(field)
    sampling()
