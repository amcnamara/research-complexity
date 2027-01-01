"""Integer fixtures for a layer of comparisons with shared sums."""
from itertools import combinations, product


def rank(rows):
    # Fraction-free elimination. Each nonzero pivot discards just one row.
    a = [list(r) for r in rows]
    for _ in range(len(a)):
        if not a:
            break
        p = next((row for row in a if any(row)), None)
        if p is None:
            break
        a.remove(p)
        j = next(i for i, entry in enumerate(p) if entry)
        a = [[p[j]*u - row[j]*v for u, v in zip(row, p)] for row in a]
    return len(rows) - len(a)


def main():
    core = list(product((0, 1), repeat=4))
    flags = list(product((0, 1), repeat=6))
    tests = missed = 0
    for x in core:
        a = sum(x)
        terms = [a] + [2*b-1 for b in x] + [0]*6
        target = x + (0, 0)
        for z in flags:
            u = [8*(2*b-1) for b in z]
            # All words on four core and four spare bits.
            for y in core:
                for v in core:
                    pairs = [i*j for i, j in combinations(v, 2)]
                    gap = a - sum(b*c for b, c in zip(y, terms[1:5]))
                    gap += 100*sum(v) - sum(b*c for b, c in zip(pairs, u))
                    assert (gap == 0 if (y == x and not any(v)) else gap > 0)
            cuts = [[b] + [b+c for c in terms] for b in u]
            assert all((v > 0) == bool(bit) and v for bit, row in zip(z, cuts) for v in row)
            # At the designated simple wall the terminal is strict on a
            # positive penalty. Otherwise it ties with the raw normal.
            penalties = [max(0, (2*bit-1)*v) for bit, row in zip(target, cuts) for v in row]
            assert all(penalties) == (z == target)
            tests += 1
            missed += int(all(penalties))
    assert (tests, missed) == (1024, 16)

    # A nonzero scalar per row preserves the rank of the normals.
    normals = [(1,) + tuple(-b for b in x) + tuple(-a*b for a, b in combinations(x, 2))
               for x in core]
    codes = [(1,) + x + (0, 0) for x in core]
    triples = sixes = 0
    for subset in combinations(codes, 3):
        assert rank(subset) == 3
        triples += 1
    for idx in combinations(range(16), 6):
        assert rank([normals[i] for i in idx]) == 6
        assert rank([codes[i] for i in idx]) <= 5
        sixes += 1
    print("price tests", tests, "misses", missed, "compatible triples", triples,
          "incompatible sixes", sixes)


if __name__ == "__main__":
    main()
