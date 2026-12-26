"""Exact prices and full-cube checks, with independent inputs at every fork."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm


def pairs(xs):
    for i, x in enumerate(xs):
        for y in xs[i+1:]:
            yield (x, y, *(-z for z in xs[:i]))


class Tree:
    def __init__(self, board, leaves):
        self.leaves = leaves
        self.gates = []
        self.args = {}
        self.paths = {}

        def build(xs):
            if len(xs) == 1:
                return xs[0]
            i = len(xs) // 2
            a, b = build(xs[:i]), build(xs[i:])
            y = board.bit()
            self.args[y] = a, b
            self.gates.append(y)
            board.clauses.extend([(a, -y), (b, -y), (y, -a, -b)])
            return y

        def paths(x, path):
            if x in self.args:
                for z in self.args[x]:
                    paths(z, (*path, z))
            else:
                self.paths[x] = path

        self.root = build(leaves)
        paths(self.root, ())

    def spike(self):
        earlier = [-x for x in self.leaves]
        for y in self.gates:
            yield (*earlier, y)
            earlier.append(-y)

    def empty(self):
        yield from self.spike()
        yield tuple(-x for x in self.leaves + self.gates)

    def error(self):
        for term in self.spike():
            yield -1, (*term, self.root)
        prefix = [-self.root]
        for x in self.leaves:
            before = []
            for z in self.paths[x]:
                yield 1, (*prefix, x, *before, z)
                before.append(-z)
            prefix.append(-x)


class Board:
    def bit(self):
        self.inputs += 1
        return self.inputs

    def __init__(self, n, sparse, plus):
        # Cyclic incidences test algebra and prices without assuming expansion.
        self.n, self.sparse, self.plus = n, sparse, plus
        self.inputs, self.clauses = 0, []
        self.rows = [[] for _ in range(2*n)]
        self.holes = [[] for _ in range(n)]
        for i, row in enumerate(self.rows):
            for j, hole in enumerate(self.holes):
                if not sparse or (j-i) % n < 3:
                    x = self.bit()
                    row.append(x)
                    hole.append(x)
        for xs in self.rows + self.holes:
            self.clauses.extend(combinations(xs, 2))
        if sparse:
            self.clauses.extend(tuple(-x for x in row) for row in self.rows)
        else:
            self.row_trees = [Tree(self, row) for row in self.rows]
            self.clauses.extend([(-t.root,) for t in self.row_trees])
        if plus:
            self.hole_trees = [Tree(self, hole) for hole in self.holes]
        expected = ((6*n, 23*n), (11*n, 38*n)) if sparse else (
            (4*n*n-2*n, 3*n**3+4*n*n-4*n),
            (6*n*n-3*n, 3*n**3+10*n*n-7*n))
        assert (self.inputs, len(self.clauses)) == expected[plus]
        assert len({frozenset(c) for c in self.clauses}) == len(self.clauses)
        assert self.occurrences() == (8 if sparse else 3*n) + 2*plus

    def occurrences(self):
        count = [0]*(self.inputs+1)
        for clause in self.clauses:
            assert 1 <= len(clause) <= 3
            for x in clause:
                count[abs(x)] += 1
        if self.sparse and not self.plus:
            assert set(count[1:]) == {8}
        return max(count)

    def numerator(self):
        for hole in self.holes:
            for term in pairs(hole):
                yield 1, term
        for i, row in enumerate(self.rows):
            for term in pairs(row):
                yield -1, term
            if self.sparse:
                yield 1, tuple(-x for x in row)
            else:
                for term in self.row_trees[i].empty():
                    yield 1, term
        if self.plus:
            for t in self.hole_trees:
                yield from t.error()

    def reciprocal(self):
        n = self.n
        for k in range(n+1):
            for h in combinations(range(n), k):
                if self.plus:
                    yield Q(1, 2*n*comb(2*n-1, k)), tuple(self.hole_trees[j].root for j in h)
                else:
                    yield Q((-1)**k, n*comb(n+k, k)), tuple(-x for j in h for x in self.holes[j])

    def vector(self):
        base = list(self.numerator())
        self.raw = len(base)
        result = defaultdict(Q)
        for c, tests in self.reciprocal():
            for sign, term in base:
                key = frozenset(term + tests)
                if all(-x not in key for x in key):
                    result[key] += sign*c
        return {t: c for t, c in result.items() if c}


def positive_partition(board):
    """Translate the ordered split literally, retaining every guard."""
    trees = board.row_trees[:board.n+1]

    def recurse(active, k, prefix):
        assert len(active) == k+1
        if k == 1:
            yield prefix
            return
        a, b = k//2, k-k//2

        def advance(left, right, term):
            if len(left) > a:
                yield from recurse(left, a, term)
                return
            if len(right) > b:
                yield from recurse(right, b, term)
                return
            t, v = active[len(left)+len(right)]
            assert v in term
            l, r = t.args[v]
            yield (*term, -l, -r)
            yield from advance([*left, (t, l)], right, (*term, l))
            yield from advance(left, [*right, (t, r)], (*term, -l, r))

        yield from advance([], [], prefix)

    checked = ()
    for t in trees:
        yield (*checked, -t.root)
        checked += (t.root,)
    yield from recurse([(t, t.root) for t in trees], board.n, checked)


def recurrence(n):
    size, degree = [0, 1], [0, 0]
    for k in range(2, n+1):
        a, b = k//2, k-k//2
        size.append(comb(k+1, a+1)*(size[a]+1) + comb(k+1, b+1)*(size[b]+1) - 1)
        degree.append(max(k+b+1+degree[a], k+b+2+degree[b]))
    return size[n]+n+1, degree[n]+n+1


def check_entries(board, vec):
    sources = [frozenset(c) for c in board.clauses]
    for t in vec:
        assert all(-x not in t and 0 < abs(x) <= board.inputs for x in t)
        assert any(c <= t for c in sources)


def square_error(board, vec):
    """Sum the squared cleared error over all inputs via intersections."""
    scale = lcm(*(c.denominator for c in vec.values()))
    terms = [(0, 0, -scale)]
    for t, c in vec.items():
        p = sum(1 << (x-1) for x in t if x > 0)
        q = sum(1 << (-x-1) for x in t if x < 0)
        terms.append((p, q, int(c*scale)))
    err = 0
    for i, (p, q, c) in enumerate(terms):
        err += (c*c) << (board.inputs - (p | q).bit_count())
        for a, b, d in terms[:i]:
            if not (p & b or q & a):
                err += (2*c*d) << (board.inputs - (p | q | a | b).bit_count())
    assert err == 0


def price(board):
    n, sparse, plus = board.n, board.sparse, board.plus
    vec = board.vector()
    check_entries(board, vec)
    cost = sum(map(abs, vec.values()))
    peak = max(map(abs, vec.values()))
    den = lcm(*(c.denominator for c in vec.values()))
    degree = max(map(len, vec))
    assert lcm(*range(1, 2*n+1)) % den == 0
    if plus:
        spikes = sum(len(t.gates) for t in board.hole_trees)
        paths = sum(len(p) for t in board.hole_trees for p in t.paths.values())
        base = 23*n if sparse else 3*n**3
        assert board.raw == base + spikes + paths
        assert cost == Q(base+spikes, n) + Q(paths, n+1)
        assert len(vec) == (2*base + spikes + paths) * 2**(n-1)
        assert peak == Q(1, 2*n-1) and den == lcm(*range(1, 2*n+1))
        assert degree == (n+10 if sparse else 5*n-2)
        if sparse:
            assert board.raw == 44*n
    else:
        empty = 2*n if sparse else 2*n*n
        p = 15*n if sparse else n*comb(2*n, 2)
        q = 6*n if sparse else 2*n*comb(n, 2)
        sums = [sum(Q(comb(n-j, k), n*comb(n+k, k)) for k in range(n-j+1))
                for j in range(3)]
        assert cost == sum(i*j for i, j in zip((empty, p, q), sums))
        assert peak == Q(1, n)
        if sparse:
            assert degree == 6*n
        if not sparse:
            assert len(vec) == (4*empty + 2*p + q) * 2**(n-2)
            assert peak == Q(1, n) and den == lcm(*range(1, 2*n+1))
            assert degree == 2*n*n+n-1
    full = len(vec) <= 4000
    if full:
        square_error(board, vec)
    print("S" if sparse else "D", "+" if plus else "-", n, board.inputs,
          len(vec), cost, peak, den, degree, "zero" if full else "skip")


def pad_test(n):
    b = Board(n, True, True)
    vec = b.vector()
    old, b.clauses = b.clauses, []
    pads = {}
    for source in old:
        if len(source) == 2:
            z = b.bit()
            pads[frozenset(source)] = z
            b.clauses.extend([(*source, z), (*source, -z)])
        else:
            pads[frozenset(source)] = None
            b.clauses.append(source)
    assert all(len(set(map(abs, c))) == 3 for c in b.clauses)
    assert (b.inputs, len(b.clauses), b.occurrences()) == (42*n, 69*n, 18)
    lifted = {}
    for term, c in vec.items():
        pad = next(z for src, z in pads.items() if src <= term)
        if pad is None:
            lifted[term] = c
        else:
            for z in (pad, -pad):
                lifted[term | {z}] = c
    check_entries(b, lifted)
    assert sum(map(abs, lifted.values())) < 88
    assert max(map(len, lifted)) <= n+11
    restricted = {frozenset(x for x in t if abs(x) <= 11*n): c
                  for t, c in lifted.items() if max(t) <= 11*n}
    assert restricted == vec
    square_error(b, lifted)
    print("three literals", n, b.inputs, len(b.clauses), b.occurrences(), len(lifted))


def sparse_partition(b):
    def visit(i, used, term):
        row = b.rows[i]
        yield (*term, *(-x for x in row))
        for j, x in enumerate(row):
            h = next(k for k, hole in enumerate(b.holes) if x in hole)
            here = (*term, *(-y for y in row[:j]), x)
            if h in used:
                yield here
            else:
                yield from visit(i+1, used | {h}, here)
    vec = {frozenset(t): 1 for t in visit(0, set(), ())}
    check_entries(b, vec)
    assert max(map(len, vec)) <= 3*(b.n+1)
    assert len(vec) <= sum(3**j for j in range(b.n+2))
    square_error(b, vec)
    print("sparse partition", b.n, len(vec), max(map(len, vec)))


def check_parts():
    for n in range(2, 9):
        b = Board(n, False, False)
        raw = list(positive_partition(b))
        assert all(len(t) == len(set(t)) for t in raw)
        vec = {frozenset(t): 1 for t in raw}
        assert len(raw) == len(vec)
        assert (len(vec), max(map(len, vec))) == recurrence(n)
        assert sum(Q(1, 1 << len(t)) for t in vec) == 1
        check_entries(b, vec)
        if len(vec) <= 4000:
            square_error(b, vec)
        print("partition", n, len(vec), max(map(len, vec)))
    for n in (16, 32, 64, 128, 256):
        t, h = recurrence(n)
        print("partition bits and degree", n, t.bit_length(), h)


def local_test():
    count = 0
    for k in range(2, 9):
        b = Board(3, False, False)
        b.inputs, b.clauses = k, []
        t = Tree(b, list(range(1, k+1)))
        masks, errors = list(t.empty()), list(t.error())
        assert len(masks) == k
        for bits in product((0, 1), repeat=b.inputs):
            def hit(term):
                return int(all(bits[abs(x)-1] == (x > 0) for x in term))
            empty = int(not any(bits[:k]))
            assert sum(map(hit, masks)) == empty
            assert sum(c * hit(e) for c, e in errors) == 1-empty-bits[t.root-1]
            count += 1
    print("local inputs", count)


if __name__ == "__main__":
    local_test()
    print("family flags n inputs support mass peak denominator degree squared-error")
    for sparse, plus in product((False, True), repeat=2):
        for n in range(3 if sparse else 2, 7):
            price(Board(n, sparse, plus))
    check_parts()
    for n in (3, 4):
        pad_test(n)
    for n in range(3, 8):
        sparse_partition(Board(n, True, True))
