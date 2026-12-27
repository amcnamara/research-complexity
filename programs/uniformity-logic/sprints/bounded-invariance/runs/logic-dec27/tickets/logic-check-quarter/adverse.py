"""Independent adverse checks. Graph and tuple predicates come from the pin."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import factorial, isqrt
from pathlib import Path
import sys

parent = Path(__file__).resolve().parent.parent / "logic-symmetry-quarter"
for name, digest in {
    "arithmetic.py": "151d36cf68e59485da1ffac58e92da403e29bdf125ae9424cdaf8028a8611b4e",
    "graphs.py": "5457a584fc0433f1fb6c7de5825cebb4004041646dc9bf21ac1bdebbdd8ca621",
    "inspection.py": "2f66689f66cd43c61d24ed602f3bc16fc78ad79720562980049c7d62ea7d08f6",
    "products.py": "b32f617f6f8b0ae18f889d242c40fa1d2f113a000a0eaafbab776f144be5971c",
}.items():
    assert sha256((parent / name).read_bytes()).hexdigest() == digest
sys.path.insert(0, str(parent))
import graphs
from arithmetic import nearest
from inspection import compare


def margin(n, b):
    return 8*b*(n-b) - n*n


def rounded(y):
    # Floor of twice the root distinguishes which side of a midpoint it lies on.
    return (isqrt(8*y*y)+1)//2


def arithmetic():
    def test(x, y, b, excess):
        p = 4*x*y
        w = 4*(x*x+2*y*y)-1
        n = 4*b + w + excess
        d = 2*y*y-x*x
        pristine = (4*x)**2 - (4*d-1)**2
        raw = margin(n, b)
        assert raw == margin(n, n-b)
        assert raw == pristine - 8*(p-b)*(p+b) - excess*(2*w+excess)
        assert (raw >= 0) == (x == rounded(y) and b == p and excess == 0)

    small = 0
    for x, y in product(range(1, 25), repeat=2):
        for b, excess in product(range(4*x*y+1), (0, 1, 2, 4, 37)):
            test(x, y, b, excess)
            small += 1

    # Force both sides of half-integers as precisely as these residues allow.
    # q is odd, q^2-8y^2 is invariant. The candidates straddle q/2.
    adjacent = 0
    for q, y in ((3, 1), (11, 4)):
        delta = q*q-8*y*y
        assert delta in (1, -7)
        for _ in range(150):
            assert q*q-8*y*y == delta
            correct = q//2 + (delta < 0)
            assert nearest(y) == rounded(y) == correct
            for x in (q//2, q//2+1):
                p = 4*x*y
                for lost, excess in ((0, 0), (0, 1), (1, 0), (1, 4), (4, 0)):
                    test(x, y, p-lost, excess)
                    adjacent += 1
            q, y = 3*q+8*y, q+3*y
    print("integer cases", small, "near midpoint cases", adjacent)


def reserve():
    # Independently search the structural budget with the two parity options.
    maxima = []
    for bits in range(257):
        for m in range(1, 1000):
            s = 28*m*m-1
            width = 56*m+28
            j = width.bit_length()
            assert 2**(j-1)-1 < width <= 2**j-1
            g = bits+j
            block = list(range(3, g+3))
            rem = s-1-sum(block)
            options = []
            for f in (g+3, g+4):
                if (rem-f) % 2 == 1:
                    guide = (rem-f)//2
                    options.append(block + [f, guide, guide+1])
            arms, = options
            if arms[-2] > g+4:
                assert 1+sum(arms) == s and 4*m*m < s
                if bits == 1:
                    assert m == graphs.M and arms == graphs.ARMS
                maxima.append(m)
                break
        else:
            raise AssertionError(bits)
    print("structural budgets", len(maxima), "maximum M", max(maxima))


def omit(g, removed):
    new = {v: i for i, v in enumerate(v for v in range(len(g)) if v not in removed)}
    return [{new[u] for u in g[v] if u in new} for v in new]


def copy(g):
    return [a.copy() for a in g]


def flip(g, a, b):
    assert a != b
    g[a] ^= {b}
    g[b] ^= {a}


def damage():
    assert graphs.M == 2
    trials = pins = 0

    def check(g, votes, ok):
        nonlocal trials, pins
        trials += 1
        pins += len(g)
        observed = graphs.evaluate(g)
        assert observed == votes, (trials, len(g), observed, votes)
        assert (margin(len(g), observed) >= 0) == ok

    # X=7, Y=5 gives a margin of just -16 after adding one vertex.
    g, lab = graphs.generate(5, 3, 214)
    assert len(g) == 955 and margin(955, 140) == 775
    check(g, 140, True)
    clone = lab["PX", 2, 2, 0]
    h = copy(g) + [set()]
    for w in g[clone]:
        graphs.join(h, w, len(g))
    check(h, 140, False)
    assert margin(956, 140) == -16
    # Merge right endpoints of two square witnesses after deleting one of them.
    # The raw size reduction would help. Both involved endpoint tests must fail.
    h = copy(g)
    flip(h, lab["PX", 0, 1, 0], lab["X", 0, 1])
    h = omit(h, {lab["PX", 0, 0, 0]})
    assert margin(len(h), 140) > 0
    check(h, 100, False)
    # Delete a whole cross star. No unused vertices need remain.
    drop = {lab["Z", (0, 1), i] for i in range(16)}
    check(omit(g, drop), 136, False)
    # One endpoint change creates a collision. The reciprocal one repairs it.
    h = copy(g)
    for k in range(2):
        for j in range(2):
            flip(h, lab["Z", (0, k), 0], lab["Y", j, 0])
        check(h, 132 if k == 0 else 140, k == 1)
    # A failed bit eliminates a Y star and its five incident cross stars.
    h = copy(g)
    flip(h, lab["Y", 1, 2], lab[graphs.ARMS[graphs.CODE], 0])
    check(h, 112, False)
    # Structural coding, extra components and the loss of all possible roots.
    check(g + [set()], 0, False)
    check(g + [{w+len(g) for w in ns} for ns in g], 0, False)
    h = copy(g)
    for i in range(graphs.CODE):
        mark = lab[graphs.ARMS[i], 0]
        if mark not in h[clone]:
            graphs.join(h, mark, clone)
    assert 2**graphs.CODE-1 > len(graphs.ROLES)
    check(h, 0, False)
    for x, y in ((0, 1), (1, 0)):
        check(graphs.generate(x, y, 22)[0], 0, False)

    # A valid smaller reading should survive. Removing only an X star leaves
    # orphaned products. Removing exactly its dependent products repairs it.
    h, ids = graphs.generate(3, 1, 83, False)
    check(h, 60, False)
    star = {ids["X", 2, i] for i in range(48)}
    check(omit(h, star), 48, False)
    drop = star | {ids["Z", (2, 0), i] for i in range(16)}
    drop |= {v for key, v in ids.items() if key[0] == "PX" and 2 in key[1:3]}
    fixed = omit(h, drop)
    assert len(fixed) == 327
    check(fixed, 48, True)
    print("whole graph tests", trials, "first vertices", pins)


def reverse():
    # theta says that the first point is isolated, with an ordinary two-name test.
    graphs_seen = orders_seen = 0

    def examine(n, edges):
        nonlocal graphs_seen, orders_seen
        touched = {x for edge in edges for x in edge}
        orders = list(permutations(range(n)))
        yes = set(range(n)) - touched
        truth = Counter(order[0] in yes for order in orders)
        prob = Fraction(sum(truth[s]*truth[t] for s, t in product(truth, repeat=2) if s != t),
                        factorial(n)**2)
        outputs = set()
        for order in orders:
            hit = compare(order, yes)
            assert hit == (prob >= Fraction(1, 4))
            outputs.add(hit and order[0] in yes)
        assert (len(outputs) == 2) == (prob >= Fraction(1, 4))
        graphs_seen += 1
        orders_seen += len(orders)
        return prob

    for n in range(1, 5):
        candidates = list(combinations(range(n), 2))
        for flags in product((0, 1), repeat=len(candidates)):
            examine(n, [edge for edge, flag in zip(candidates, flags) if flag])
    assert examine(6, combinations(range(5), 2)) == Fraction(10, 36)
    assert examine(7, combinations(range(6), 2)) == Fraction(12, 49)
    assert Fraction(12, 49) < Fraction(1, 4) < Fraction(12, 42)
    print("reverse graphs", graphs_seen, "permutations", orders_seen)


if __name__ == "__main__":
    arithmetic()
    reserve()
    damage()
    reverse()
