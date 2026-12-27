"""Direct comparison of every pair of traversals for one fixed query.

At sizes 1 through 3 use all ordinary P and R. At size 4 take R universal.
The visible order is allowed to permute only for testing the final divisor.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import factorial


def direct(n, order):
    assert n in (1, 2, 3, 4)
    dom = tuple(range(n))
    assert tuple(sorted(order)) == dom
    visible = set(zip(order, order[1:]))
    before = {(x, y) for j, y in enumerate(order) for x in order[:j]}
    paths = [set(zip(p, p[1:])) for p in permutations(dom)]
    cells = list(product(dom, repeat=2))
    upper = 1 << (n*n)
    results, distribution = Counter(), Counter()
    for num in (range(upper) if n < 4 else (upper-1,)):
        r = {pair for i, pair in enumerate(cells) if (num >> i) & 1}
        col = Counter(y for x, y in r)
        # x has a T-edge forward in R, or traverses an immediate
        # visible edge of R backwards. Also require two R-predecessors.
        sources = [{x for x, y in t if col[x] >= 2 and
                    (((x, y) in before and (x, y) in r) or
                     ((y, x) in visible and (y, x) in r))}
                   for t in paths]
        for pm in range(1 << n):
            p = {x for x in dom if (pm >> x) & 1}
            bits = [len(h & p) == 1 for h in sources]
            distribution[sum(bits)] += 1
            for a, b in product(bits, repeat=2):
                results[len(r), a, b] += 1
    return results, distribution


def unequal(table):
    return sum(v for (d, a, b), v in table.items() if a != b)


def all_orders(n):
    # Compare natural order with EVERY visible order in the experiment.
    fixed, hist = direct(n, tuple(range(n)))
    total = Counter()
    for order in permutations(range(n)):
        actual, counts = direct(n, order)
        assert actual == fixed and counts == hist
        total.update(actual)
    s = factorial(n)
    bases = sum(hist.values())
    answer = unequal(fixed)
    assert sum(fixed.values()) == bases*s*s
    assert sum(2*a*(s-a)*m for a, m in hist.items()) == answer
    assert unequal(total) == s*answer
    singles = sum(a*m for a, m in hist.items())
    pooled = Fraction(2*singles*(bases*s-singles), bases)
    print("n, distribution of true counts", n, sorted(hist.items()))
    print("fixed pairs, pooled error-prone product, all orders",
          answer, pooled, unequal(total))
    if n >= 2:
        assert pooled > answer
    return fixed, total


def two_bases():
    # Natural visible order, all R facts, and P either {4} or {3}.
    dom = (1, 2, 3, 4)
    singles, disagreement = [], []
    for point in (4, 3):
        true = {p: any(x == point and (x < y or x == y+1)
                       for x, y in zip(p, p[1:])) for p in permutations(dom)}
        assert true[dom] == (point == 3) and true[dom[::-1]]
        singles.append(sum(true.values()))
        disagreement.append(sum(a != b for a, b in product(true.values(), repeat=2)))
    assert singles == [6, 12] and disagreement == [216, 288]
    pooled = sum(singles)*(48-sum(singles))
    assert sum(disagreement) == 504 and pooled == 540
    print("two bases, singles, pair counts, pooled", singles, disagreement, pooled)


if __name__ == "__main__":
    two_bases()
    for size in (1, 2, 3, 4):
        all_orders(size)
