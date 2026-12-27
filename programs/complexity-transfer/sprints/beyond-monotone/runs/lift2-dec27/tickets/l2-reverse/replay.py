"""Check rectangle certificates for a switched link and the edge projection."""

from collections import Counter
from itertools import product
from math import prod

# A word on t,a,b,c,d is an integer. A set of words is a bit mask.
ALL = (1 << 32) - 1
ONE = [sum(1 << i for i in range(32) if i >> j & 1) for j in range(5)]
T, A, B, C, D = range(5)
# A map from clause label to its falsifying partial assignment.
BAD = {
    "P": {T: 0, A: 0, B: 1}, "Q": {A: 0, B: 0, C: 1},
    "R": {B: 0, C: 0, D: 1}, "S": {B: 0, C: 0, D: 0},
    "T": {T: 0, A: 1, D: 1}, "U": {T: 0, A: 1, D: 0},
}


def helper_certificate():
    rectangles, children, answers, leaves = [], {}, {}, {}

    def node(r, *kids):
        i = len(rectangles)
        rectangles.append(r)
        if kids:
            children[i] = kids
        return i

    def leaf(r, label):
        # Forget every bit except a whole forward port. In particular
        # Q,R,S are independent of which private t bit was zero.
        sides = [ALL, ALL]
        for bit, wanted in BAD[label].items():
            if wanted:
                for p in (0, 1):
                    sides[p] &= ONE[bit]
            else:
                p = next(p for p in (0, 1) if not r[p] & ONE[bit])
                sides[p] &= ~ONE[bit]
        key = label, tuple(sides)
        if key not in leaves:
            leaves[key] = node(tuple(sides))
            answers[leaves[key]] = label
        i = leaves[key]
        assert all(not (r[p] & ~rectangles[i][p]) for p in (0, 1))
        return i

    def split(r, bit, low, high):
        x, y = r
        u, v = x & ONE[bit], y & ONE[bit]
        second = node((u, y), low((u, y ^ v)), high((u, v)))
        return node(r, low((x ^ u, y)), second)

    def helper(side):
        start = [ALL, ALL]
        start[side] ^= ONE[T]
        r = tuple(start)
        # After a=1 all b,c restrictions can be forgotten.
        both = (r[0] & ONE[A], r[1] & ONE[A])
        shared = split(both, D, lambda z: leaf(z, "U"), lambda z: leaf(z, "T"))

        def ask_a(z, label):
            return split(z, A, lambda u: leaf(u, label), lambda _: shared)

        def ask_d(z):
            return split(z, D, lambda u: leaf(u, "S"), lambda u: leaf(u, "R"))

        def ask_c(z):
            return split(z, C, ask_d, lambda u: ask_a(u, "Q"))

        return split(r, B, ask_c, lambda u: ask_a(u, "P"))

    ok = node((ONE[T], ONE[T]))  # continuation charged in the rest of the graph
    ha, hb = helper(0), helper(1)
    root = node((ALL, ALL), ha, node((ONE[T], ALL), hb, ok))
    seen, incoming = set(), Counter()

    def inside(i, x, y):
        r = rectangles[i]
        return (r[0] >> x & 1) and (r[1] >> y & 1)

    def visit(i):
        if i in seen:
            return
        seen.add(i)
        assert all(rectangles[i])
        for j in children.get(i, ()):
            assert j < i
            incoming[j] += 1
            visit(j)
        for x, y in product(range(32), repeat=2):
            if not inside(i, x, y):
                continue
            if i in children:
                assert len(children[i]) == 2
                assert any(inside(j, x, y) for j in children[i])
            elif i == ok:
                assert x & y & 1
            else:
                assert all((x & y) >> b & 1 == v for b, v in BAD[answers[i]].items())

    visit(root)
    assert len(seen) == len(rectangles) == 73
    shared = Counter(label for i, label in answers.items() if incoming[i] == 2)
    assert shared == {"Q": 4, "R": 4, "S": 8}
    assert set(answers.values()) == set("PQRSTU")
    print("switch vertices", len(seen) - 1, "merged answers", dict(sorted(shared.items())))


def implication_tests(bits, side):
    # Low four bits are copies, high four are the corresponding switches.
    # Port 2i+p has no zero test on side p.
    result = 0
    for i, p in product(range(4), range(2)):
        if bits >> i & 1 and bits >> (4 + i) & 1 and (
            p == side or not bits >> ((i + 1) % 4) & 1
        ):
            result |= 1 << (2 * i + p)
    return result


def check_edge():
    tests = [[implication_tests(x, p) for x in range(256)] for p in (0, 1)]
    for p in (0, 1):
        for x in range(256):
            meet = 255 if x == 255 else 240
            assert not tests[p][meet] & ~tests[p][x]
    cases = 0
    for mask in range(256):
        # Every subset of the eight oriented ports, including both
        # orientations at one link. Duplicate tests are idempotent.
        allowed = [[x for x in range(256) if not tests[p][x] & mask] for p in (0, 1)]
        cases += prod(map(len, allowed))
        for p in (0, 1):
            for z in (0, 1):
                code = 240 + 15 * z
                assert (code in allowed[p]) == (not z or not mask & (85 << p))
        assert bool(mask) == (255 not in allowed[0] or 255 not in allowed[1])
    # Full cases with clean switches. Every ordered start and arbitrary
    # inconsistent products. A reported link has t=1, u=1 and v=0.
    lengths = Counter()
    for a, b, i in product(range(16), range(16), range(4)):
        word = a & b
        if word == 15 or not word >> i & 1:
            continue
        for k in range(1, 4):
            j = (i + k) % 4
            if not word >> j & 1:
                assert word >> ((j - 1) % 4) & 1
                lengths[k] += 1
                break
        else:
            raise AssertionError("no descent")
    # Missing implication with all copies one, only the unassigned switch absent.
    assert not (tests[0][239] | tests[1][255]) & 1
    print("oriented lists", 256, "permitted private pairs counted with lists", cases)
    print("descent lengths", dict(sorted(lengths.items())))


def stars():
    totals = []
    for target in (0, 1):
        cost = 26
        for bits in product(range(2), repeat=3):
            if sum(bits) % 2 == target:
                continue
            z = bits.count(0)
            # Read only the zero positions. Each success preserves a zero side.
            cost += 2**z * (2 * (2**z - 1) + 2**z)
        totals.append(cost)
    assert totals == [147, 226]
    print("unshared star budgets by charge", totals)


def producers():
    # K4 with a single charge at vertex 0.
    edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    paths = [(i, j) for i in range(3) for j in range(3, 6)
             if edges[i][1] in edges[j]]

    def easy(a):
        return any(a[i] and a[j] for i, j in paths)

    counts = Counter()
    words = list(product(range(2), repeat=6))
    for a in words:
        if sum(a) == 1:
            assert not easy(a) and not all(a)
        if not a[0]:
            assert not all(a)
        for b in words:
            if not all(a):
                counts["all"] += 1
            if easy(a):
                continue
            x = [i & j for i, j in zip(a, b)]
            v = next((edges[i][1] for i in range(3) if x[i]), 0)
            assert sum(x[i] for i, e in enumerate(edges) if v in e) % 2 != (v == 0)
            counts["paths"] += 1
    # Both h values on both types of legal word, and all three ways the
    # parents of the NOT can cover a reversed pair (exclusive or both).
    coverage = Counter()
    for f, h, p, q in product(range(2), repeat=4):
        if f and not (p or q):
            continue
        parents = tuple((f & w) | h for w in (p, q))
        assert (f & h) | (max(parents) & (1-h)) == f
        if f and not h:
            assert max(parents)
            coverage[parents] += 1
        if not f and h:
            assert min(parents)
    assert len(coverage) == 3
    print("K4 reversed clean pairs", dict(counts), "parent row types", len(coverage))


if __name__ == "__main__":
    helper_certificate()
    check_edge()
    stars()
    producers()
