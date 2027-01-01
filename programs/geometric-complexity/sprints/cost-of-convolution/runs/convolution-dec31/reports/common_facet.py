"""Exact finite control for the three component faces in common-facet.md."""
from itertools import combinations, permutations, product
from math import gcd

orders = tuple(permutations(range(3)))
bits = (0, 1)
cube = tuple(product(bits, repeat=3))


def prefix(pi):
    # Distinguished bit is payload 1, at position two in fixed mode 0.
    # Complement selector 0 so the empty word has score zero.
    for mode, order in enumerate((orders[0], pi, *orders)):
        positions = tuple(order.index(i) for i in range(3))
        matrix = tuple(int(mode >= 2 and positions[i] == j)
                       for i in range(3) for j in range(3))
        for x in cube:
            word = (x[1], x[0], x[2], int(mode != 0), int(mode == 1),
                    int(mode >= 2), *matrix)
            score = sum((2*p+1)*v for p, v in zip(positions, x)) - sum(x)**2
            assert score % 2 == 0
            yield word, score // 2


def two_levels(i):
    for shared in bits:
        for v in cube:
            r = v[i] - shared
            yield (shared, *v), r*(r-1)//2


def anchors(i):
    # One selector. The two nonzero facets are the two upper box facets.
    for shared, u, z, x, y in product(bits, repeat=5):
        if (u or z) and (x or y):
            continue
        yield (shared, u, z, x, y), u*z + shared*(1-u-z-(x, y)[i])


def union(parts, identify):
    widths = [len(next(iter(p))) - identify for p in parts]
    result = {}
    for i, p in enumerate(parts):
        assert p[(0,)*(widths[i]+identify)] == 0
        assert p[(1,)+(0,)*(widths[i]+identify-1)] == 1
        for x, slack in p.items():
            word = (x[:identify] + (0,)*sum(widths[:i]) + x[identify:]
                    + (0,)*sum(widths[i+1:]))
            assert result.setdefault(word, slack) == slack >= 0
    return result


def row(word):
    return (1, *word, *(x*y for x, y in combinations(word, 2)))


def rank(words):
    # Fraction-free elimination on fixed lists of displayed words.
    basis = {}
    for w in words:
        r = {i: v for i, v in enumerate(row(w)) if v}
        while r:
            i = min(r)
            if i not in basis:
                basis[i] = r
                break
            b = basis[i]
            z = {j: b[i]*r.get(j, 0) - r[i]*b.get(j, 0) for j in b.keys() | r.keys()}
            g = gcd(*z.values())
            r = {j: v//g for j, v in z.items() if v}
    return len(basis)


def verify():
    for identify, loss in ((True, 1), (False, 3)):
        ties = set()
        for pi, i, j in product(orders, range(3), range(2)):
            scores = union([dict(prefix(pi)), dict(two_levels(i)), dict(anchors(j))],
                           identify)
            zero = frozenset(w for w, c in scores.items() if c == 0)
            ties.add(zero)
            assert rank(scores) - rank(sorted(zero)) == loss
        assert len(ties) == 36
        print("Shared bit", identify, "distinct traces", len(ties),
              "words", len(scores), "augmented rank", rank(scores), "loss", loss)


if __name__ == "__main__":
    verify()
