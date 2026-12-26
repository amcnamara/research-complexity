"""Projection labels on several views, adaptive fragment choices and disguised terms."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod


def table_tests():
    # Two blocks of two columns. Use a literal disjunction on candidate columns.
    profile = ((127, 0), (15, 19))
    labels = (1, 2, 1, 3)
    columns = (0, 3, 15, 19, 31, 127)

    def project(i, t):
        # Read V in block 1. In block 2 read the conjunction R AND T.
        return int(t == 127 if i < 2 else t & 20 == 20)

    def flagged(i, t):
        return (i == 0 and t & 1 != 0) or (i == 2 and t & 4 == 0)

    def eval_positive(y, pin=None):
        # Boolean states, one allowed transition per subcolumn, no negative raw bit.
        state = {((), False, 0)}
        for i, observed in enumerate(y):
            nxt = set()
            for used, flag, label in state:
                for t in columns:
                    bit = project(i, t)
                    if pin == (i, 1-bit) or (observed & t) != t:
                        continue
                    parts = tuple(sorted(used+(t,)))
                    if i % 2 == 1:
                        if parts != tuple(sorted(profile[i//2])):
                            continue
                        parts = ()
                    nxt.add((parts, flag or flagged(i, t), label ^ (labels[i] if bit else 0)))
            state = nxt
        return {tag for _, ok, tag in state if ok}

    rows = [a+b for a in permutations(profile[0]) for b in permutations(profile[1])]
    cases = shared = rails = 0
    for y in product(columns, repeat=4):
        possible = [x for x in rows if all(a & ~b == 0 for a, b in zip(x, y))
                    and any(flagged(i, t) for i, t in enumerate(x))]
        emitted = {tuple(project(i, t) for i, t in enumerate(x)) for x in possible}
        tag = lambda z: z[0] ^ (2*z[1]) ^ z[2] ^ (3*z[3])
        assert eval_positive(y) == {tag(z) for z in emitted}
        cases += 1
        shared += len(possible) > len(emitted)
        for i, bit in product(range(4), (0, 1)):
            assert eval_positive(y, (i, bit)) == {tag(z) for z in emitted if z[i] == bit}
            rails += 1
    print("inputs, duplicate completions, signed tables", cases, shared, rails)


def menus():
    # Positive rows are pairs 0011 or 1100. Negatives need different filters.
    pos = (3, 12)
    neg = (5, 6, 9, 10)
    def count(x, j):
        return bool(x & ((1 << (2*j)) | (1 << (2*j+1))))
    # Select a single necessary bit of each term, at most one projected value.
    answers = []
    for y in pos + neg:
        tests = [[y >> (2*i+j) & 1 for j in range(2)] for i in range(2)]
        assert any(all(t) for t in tests) == (y in pos)
        if y in neg:
            assert all(count(y, i) for i in range(2))
            answers.append(tuple(t.index(0) for t in tests))
    assert len(set(answers)) == 4
    print("different pairs of sufficient filters", len(set(answers)))


def disguise():
    # q chosen high-only coordinates, one per changing block.
    q, a = 4, 3
    outcomes = list(product(range(2), repeat=q))
    for v, t in product((0, 1), outcomes):
        assert all(v or bits != t for bits in outcomes) == v
    words = list(product(range(a+1), repeat=q))  # omitted column per block
    unit = [{x for x in words if x[i] != j} for i in range(q)
            for j in range(a if i else a-1)]
    other = [{x for x in words if tuple(int(b != a) for b in x) != t} for t in outcomes]
    assert not set.intersection(*other)
    simple = unit + other
    for budget in range(1, 5):
        minimum = min(len(set.intersection(*f)) for f in combinations(simple, budget))
        assert minimum > 0
        print("clause budget, minimum surviving projections", budget, minimum)
    # Audit the conditional frequency bound, including fully pinned blocks.
    checked = 0
    for b in product(range(a+1), repeat=q):
        if b[0] == a:
            continue
        left = [x for x in words if all(j >= k for j, k in zip(x, b))]
        assert len(left) == prod(a+1-i for i in b)
        freq = Counter(tuple(int(j != a) for j in x) for x in left)
        free = sum(i < a for i in b)
        assert max(freq.values())*(a+1)**free <= len(left)*a**free
        checked += 1
    print("conditional pattern bounds", checked)


if __name__ == "__main__":
    table_tests()
    menus()
    disguise()
