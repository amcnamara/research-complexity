"""Exact checks on the parabolic lift, master prices and two specializations."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product


def subsets(items):
    return [set(s) for t in range(len(items) + 1) for s in combinations(items, t)]


def loss(a, word):
    h = len(a & word)
    return (h - 1) * (h - 2) // 2


def parabola(p):
    pts = [(0, 0)]
    checks = 0
    for i in range(1, p + 1):
        c = 2**i - 1
        assert all(2*x < c for x, _ in pts)
        pts += [(c - x, y + c*(c - 2*x)) for x, y in pts]
        assert sorted(pts) == [(i, i*i) for i in range(2**i)]
        checks += len(pts)
    return sorted(pts), checks


def template(r):
    h = 3*r // 8
    u = set(range(1, h+1)) | set(range(2*h+1, 3*h+1)) | {0}
    v = set(range(h+1, 3*h+1)) | {0}
    free = set(range(3*h+1, 2*r-2))
    fillers = set(range(2*r-2, 3*r))
    assert len(fillers) == r+2
    return u, v, free, sorted(fillers)


def master():
    r = 8
    u, v, free, fill = template(r)
    edges = list(combinations(sorted(free), 2))
    pts, checks = parabola(5)
    n, s = len(pts), len(edges)
    beta = F(1, 10*s)
    special = min(v - u)
    empty = set(fill[:r])
    one = {special} | set(fill[:r-1])
    marks = [set(e) | set(fill[:r-2]) for e in edges]
    masks = [empty, one] + marks
    assert all(len(a) == r and loss(a, u) == 1 for a in masks)
    assert [loss(a, v) for a in masks] == [1, 0] + [1]*s
    assert all((set(e) <= a) == (i+2 == j)
               for i, e in enumerate(edges) for j, a in enumerate(masks))
    vertices = 0
    for j in range(n):
        t = F(1, 4) + F(j, 4*n)
        z = n*(4*t-1)
        assert z == j
        assert all(2*x*z-y < j*j for x, y in pts if x != j)
        for bits in product([0, 1], repeat=s):
            weights = [beta*t*(F(1, 2) if b else F(3, 2)) for b in bits]
            assert 1-t-sum(weights) > 0
            assert tuple(int(w < beta*t) for w in weights) == bits
            total = beta*sum(bits)
            pair_sum = sum(w*b for w, b in zip(weights, bits))
            routed = (6*j*n-j*j+total) + (-8*j*n-total)*(1-t)-pair_sum
            assert routed == j*j + total*t - pair_sum
            vertices += 1
    print("parabolic points, master vertices", checks, vertices)


def gates():
    def gate(c, flag):
        y = flag*c
        assert abs(y) <= 7*flag and abs(y-c) <= 7*(1-flag)
        return y

    h = 0
    for perm in permutations(range(6)):
        word = {i for i, a in enumerate(perm) if a in {0, 3, 4}}
        for coeff in [-7, -3, 0, 5, 7]:
            b = [int(i in word) for i in range(6)]
            single = [gate(coeff, t) for t in b]
            pairs = {(i, j): gate(single[i], b[j]) for i, j in combinations(range(6), 2)}
            for a in combinations(range(6), 3):
                val = coeff - sum(single[i] for i in a) + sum(pairs[e] for e in combinations(a, 2))
                assert val == coeff*loss(set(a), word)
                h += 1
    print("permuted scalar readings", h)


def specialization(dense):
    r = 16
    u, v, free, fill = template(r)
    l, b = (2, 2) if dense else (1, 6)
    m = b*l
    all_y = subsets(list(range(m)))
    first = set()
    second = set(range(m if dense else m//2))
    bins = {(i, j): [] for i, j in product([0, 1], repeat=2)}
    for i in range(1, min(fill)):
        bins[(int(i in u), int(i in v))].append(i)
    labels = {0: set(range(len(all_y)))}

    def insert(pred):
        pos = bins[(int(pred(first)), int(pred(second)))].pop()
        labels[pos] = {i for i, y in enumerate(all_y) if pred(y)}
        return pos

    blocks = []
    for j in range(b):
        bits = set(range(j*l, (j+1)*l))
        blocks.append({insert(lambda y: (y & bits) == state)
                       for state in subsets(sorted(bits))})
    reps = [insert(lambda y: j in y) for j in range(m)]
    # On the first block these are arbitrary subsets of states.
    for signature, slots in bins.items():
        while slots:
            insert(lambda y: signature[int(0 in y)])
    words = [{pos for pos in labels if i in labels[pos]} for i in range(len(all_y))]
    assert words[all_y.index(first)] == u and words[all_y.index(second)] == v

    def padded(bare):
        return bare | set(fill[:r-len(bare)])

    # At these prices all master labels have distinct singleton frequencies.
    basic = [padded({0, i}) for i in range(1, min(fill))]
    tail = [{0} | set(a) for a in combinations(fill, r-1)]
    basic += tail
    stamps = [sum(1 << j for j, a in enumerate(basic) if i in a) for i in range(3*r)]
    assert len(set(stamps)) == len(stamps)
    nearby = [padded(state | {i}) for state in blocks for i in labels if i not in state]
    assert all(loss(a, w) == 0 for a in basic + nearby for w in words)
    for a in nearby:
        perturbed = [2*x + int(i in a) for i, x in enumerate(stamps)]
        assert sorted(range(3*r), key=perturbed.__getitem__) == sorted(
            range(3*r), key=stamps.__getitem__)

    forced = {0, 1, 2}
    rest = subsets(list(range(3, m)))
    checks = Counter()
    for subset in rest:
        a = padded({reps[i] for i in forced | subset})
        assert loss(a, u) == 1 <= loss(a, v)
        for y in rest:
            assert loss(a, words[all_y.index(y)]) == loss(subset, y)
            checks[len(subset & y)] += 1
    assert checks[0] == 3**(m-3)
    print("dense" if dense else "sparse", "tight entries, order tests, hard entries",
          len(basic+nearby)*len(words), len(nearby), sum(checks.values()))


if __name__ == "__main__":
    master()
    gates()
    specialization(False)
    specialization(True)
