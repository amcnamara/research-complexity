"""Exact checks for the two tractable folded supports and the fiber bounds."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb


def unit(n, i):
    return tuple(int(i == j) for j in range(n))


def plus(a, b, c=1):
    return tuple(x + c*y for x, y in zip(a, b, strict=True))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def extend_basis(basis, row):
    for j, x in basis.items():
        if row[j]:
            row = plus(row, x, -row[j])
    for j, a in enumerate(row):
        if a:
            basis[j] = tuple(Q(y, a) for y in row)
            return True
    return False


class Graph:
    """A row is a linear expression on raw prices and the physical hinges."""
    def __init__(self, m, t, live):
        self.d = 2*m+2
        self.g = (2*m*t+3) if live else (m*t+2)
        size = self.d + self.g
        self.rows, self.height = [], []
        u, v, *data = [unit(size, j) for j in range(self.d)]
        zero = (0,)*size

        def hinge(row):
            i = len(self.rows)
            assert not any(row[self.d+i:])
            self.rows.append(row)
            self.height.append(1+max((h for h, a in zip(self.height, row[self.d:]) if a),
                                     default=0))
            return unit(size, self.d+i)

        def base(shift):
            total = zero
            for i in range(m):
                x, y = plus(data[2*i], shift), data[2*i+1]
                for j in range(t, 0, -1):
                    c = 2**j-1
                    h = hinge(plus(x, y, c))
                    total = plus(total, h, c)
                    x = plus(x, h, -2)
            return total

        if live:
            z = hinge(plus(zero, u, -1))
            a = base(zero)
            b = plus(base(z), z)
            mid = plus(plus(a, b), hinge(plus(u, b, -2)))
        else:
            a = base(zero)
            mid = plus(a, hinge(plus(u, a, -1)))
        self.out = plus(mid, hinge(plus(v, mid, -1)))
        assert len(self.rows) == self.g

    def actual(self, w):
        values = list(w)
        gaps = []
        for row in self.rows:
            gap = dot(row[:len(values)], values)
            gaps.append(gap)
            values.append(max(0, gap))
        return dot(self.out, values), gaps

    def resolve(self, word):
        def substitute(row):
            slope = row[:self.d]
            for j, a in enumerate(row[self.d:]):
                if a and word[j]:
                    slope = plus(slope, slopes[j], a)
            return slope

        slopes = []
        for row in self.rows:
            slopes.append(substitute(row))
        grad = substitute(self.out)
        rev = self.out
        for j in reversed(range(self.g)):
            if word[j]:
                rev = plus(rev, self.rows[j], rev[self.d+j])
        assert rev[:self.d] == grad
        return grad, slopes, rev[self.d:]


def folded(t, x, y):
    if t == 0:
        return 0, {0}
    c = 2**t-1
    gap = x + c*y
    h = max(0, gap)
    value, indices = folded(t-1, x-2*h, y)
    winners = indices.copy() if gap <= 0 else set()
    if gap >= 0:
        winners.update(c-i for i in indices)
    return c*h+value, winners


def direct(t, x, y):
    scores = [i*x+i*i*y for i in range(2**t)]
    best = max(scores)
    return best, {i for i, score in enumerate(scores) if score == best}


def ties():
    counts = Counter()
    for t in range(1, 7):
        for x, y in product(range(-6, 2**(t+1)+1), range(-3, 4)):
            value, winners = folded(t, x, y)
            assert (value, winners) == direct(t, x, y)
            counts["folds"] += 1
            counts["fold_ties"] += len(winners) > 1
    for live in (False, True):
        graph = Graph(1, 3, live)
        for u, v, x, y in product(range(-4, 5), repeat=4):
            z = max(0, -u)
            a = direct(3, x, y)[0]
            total = a + (direct(3, x+z, y)[0]+z if live else 0)
            values = (total, u, v)
            answer = graph.actual((u, v, x, y))[0]
            assert answer == max(values)
            counts["joint_prices"] += 1
            counts["outer_ties"] += values.count(answer) > 1
    return counts


def wall(m, t, live):
    graph = Graph(m, t, live)
    n = 2**t
    records = {}
    for indices in product(range(n), repeat=m):
        u = 3*m*n*n
        data = tuple(a for i in indices for a in (2*i, -1))
        value, gaps = graph.actual((u, u, *data))
        assert value == u and gaps[-1] == 0 and all(gaps[:-1])
        w = (u, u-1, *data)
        value, side = graph.actual(w)
        assert value == u and side[:-1] == gaps[:-1] and side[-1] < 0
        word = tuple(int(s > 0) for s in side)
        assert word not in records
        gradient, slopes, r = graph.resolve(word)
        assert gradient == unit(graph.d, 0)
        assert [dot(d, w) for d in slopes] == side
        classes = defaultdict(dict)
        if live:
            assert all(r)
            assert r[0] == -1-sum(indices)
            assert sum(a < 0 for a in r) == m*t+1
            assert word[1:1+m*t] == word[1+m*t:1+2*m*t]
            assert len(set(graph.height)) == t+3
            for d, h in zip(slopes, graph.height, strict=True):
                assert extend_basis(classes[h], d)
        else:
            assert r == (0,)*(m*t) + (1, 1)
        records[word] = (r, side)
    assert len(records) == 2**(m*t)
    weight = Q(0)
    for word, (r, _) in records.items():
        sign = 1 if sum(a > 0 for a in r) >= sum(a < 0 for a in r) else -1
        fixed = [i for i, a in enumerate(r) if a*sign <= 0]
        k = len(fixed)
        weight += sum(Q(comb(graph.g-k, j), comb(k+j, j)) for j in range(graph.g-k+1))
        for rival, (_, side) in records.items():
            errors = [max(0, s)-bit*s for bit, s in zip(word, side, strict=True)]
            assert dot(errors, r) == 0
            assert word == rival or any(word[j] != rival[j] for j in fixed)
    assert weight <= 2**graph.g
    return len(records)


def off_wall(m, t):
    graph = Graph(m, t, True)
    gradients = set()
    pairs = list(combinations_with_replacement(range(2**t), 2))
    for labels in product(pairs, repeat=m):
        data = []
        for j, k in labels:
            s = Q(1, 2*(k-j)) if k > j else Q(2)
            data.extend((2*j*s, -s))
        value, gaps = graph.actual((-1, -1, *data))
        assert value >= 1 and all(gaps)
        gradient = graph.resolve(tuple(int(a > 0) for a in gaps))[0]
        expected = (-1-sum(k for j, k in labels), 0)
        expected += tuple(b for j, k in labels for b in (j+k, j*j+k*k))
        assert gradient == expected
        gradients.add(gradient)
    assert len(gradients) == comb(2**t+1, 2)**m
    return len(gradients)


def all_slices():
    """(4) for every gradient and outside assignment, even formal words."""
    graph = Graph(1, 2, True)
    words = list(product((0, 1), repeat=graph.g))
    evaluated = {w: graph.resolve(w) for w in words}
    checks = 0
    for keep in words:
        mass = Counter()
        for w, (grad, slopes, r) in evaluated.items():
            outside = tuple(bit for bit, selected in zip(w, keep) if not selected)
            basis = {}
            live_pivots = sum(1 for i, selected in enumerate(keep)
                              if selected and extend_basis(basis, slopes[i]) and r[i])
            mass[outside, grad] += 2**live_pivots
        assert max(mass.values()) <= 2**sum(keep)
        checks += len(mass)
    return len(words), checks


if __name__ == "__main__":
    print(dict(ties()))
    cases = [(1, t) for t in range(1, 7)] + [(2, 3), (3, 2)]
    for live in (False, True):
        total = sum(wall(m, t, live) for m, t in cases)
        print("live" if live else "masked", total, "wall words")
    print(sum(off_wall(m, t) for m, t in cases), "off-wall gradient tests")
    print("subsets and conditioned gradient fibers", all_slices())
