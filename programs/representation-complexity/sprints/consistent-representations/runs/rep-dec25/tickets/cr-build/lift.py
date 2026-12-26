"""Exact finite checks of the orthogonal circuit rules, gates and counterexample."""
from functools import cache
from itertools import product
from math import isqrt, prod


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in transpose(b)] for row in a]


def eye(n, s=1):
    return [[s * (i == j) for j in range(n)] for i in range(n)]


def kron(a, b):
    return [[x*y for x in u for y in v] for u in a for v in b]


def check(a, s):
    assert mm(a, transpose(a)) == mm(transpose(a), a) == eye(len(a), s)
    return a, s


def overlap(a_pair, b_pair):
    a, s = a_pair
    b, t = b_pair
    x = kron(a, eye(len(b)))
    y = kron(eye(len(a)), b)
    top = [r + v for r, v in zip(x, y)]
    bot = [[-i for i in r] + v for r, v in zip(transpose(y), transpose(x))]
    return check(top + bot, s + t)


def scalar(x):
    return [[x]], x*x


def combine(a_pair, b_pair):
    a, s = a_pair
    b, t = b_pair
    size = max(len(a), len(b))
    return check(mm(kron(a, eye(size//len(a))), kron(b, eye(size//len(b)))), s*t)


def nested():
    # Two products of binary overlaps are themselves mixed.
    for xs in product((0, 1), repeat=8):
        a, b, c, d = [overlap(scalar(x), scalar(y))
                      for x, y in zip(xs[::2], xs[1::2])]
        left = combine(a, b)
        right = combine(c, d)
        f = overlap(left, right)
        assert f[1] == sum(xs[:2])*sum(xs[2:4]) + sum(xs[4:6])*sum(xs[6:])
        combine(f, a)  # Unequal matrix orders, as on a fresh disjoint copy.
    # Omitting the tensor embeddings can spoil the off-diagonal cancellation.
    x, _ = overlap(scalar(0), scalar(1))
    y = [[1, 0], [0, -1]]
    check(y, 1)
    assert mm(transpose(x), y) != mm(y, transpose(x))


class Gates:
    """Integer singleton tables, ordered splits and signed smooth sums."""
    def __init__(self):
        self.nodes = []

    def put(self, op, tree, kids=(), weights=()):
        self.nodes.append((op, tree, tuple(kids), tuple(weights)))
        return len(self.nodes)-1

    def leaf(self, bit, val):
        return self.put("table", bit, weights=val)

    def mul(self, i, j):
        return self.put("times", (self.nodes[i][1], self.nodes[j][1]), (i, j))

    def add(self, kids, weights):
        t = self.nodes[kids[0]][1]
        assert len(kids) == len(weights) and all(self.nodes[j][1] == t for j in kids)
        return self.put("sum", t, kids, weights)

    @cache
    def pair(self, i, j):
        op, t, u, w = self.nodes[i]
        other, s, v, z = self.nodes[j]
        assert t == s
        if op == "sum":
            return self.add([self.pair(k, j) for k in u], w)
        if other == "sum":
            return self.add([self.pair(i, k) for k in v], z)
        if op == "times":
            return self.mul(self.pair(u[0], v[0]), self.pair(u[1], v[1]))
        return self.leaf(t, [x*y for x, y in zip(w, z, strict=True)])

    def evaluate(self, x):
        out = []
        for op, t, kids, w in self.nodes:
            if op == "table":
                out.append(w[x[t]])
            elif op == "times":
                out.append(prod(out[k] for k in kids))
            else:
                out.append(sum(y*out[k] for k, y in zip(kids, w)))
        return out

    def edges(self, *outputs):
        seen = set()
        todo = list(outputs)
        while todo:
            k = todo.pop()
            if k not in seen:
                seen.add(k)
                todo.extend(self.nodes[k][2])
        return sum(len(self.nodes[k][2]) for k in seen)


def materialize(n):
    # Blocks with three choices x_1 + x_2 + y*4^z.
    # The matrix action uses real entries even on the all-active assignment.
    gates = Gates()
    state = None
    for i in range(n):
        ones = [gates.leaf(4*i+j, [1, 1]) for j in range(4)]
        bits = [gates.leaf(4*i+j, [0, 1]) for j in range(3)]
        h = gates.leaf(4*i+3, [1, 2])
        def term(a, b, c, d):
            return gates.mul(gates.mul(a, b), gates.mul(c, d))
        rows = [term(bits[0], *ones[1:]), term(ones[0], bits[1], *ones[2:]),
                term(*ones[:2], bits[2], h)]
        # Specialize the symbolic Hurwitz matrices at three unit inputs.
        basis = [overlap(overlap(scalar(a), scalar(b)), scalar(c))[0]
                 for a, b, c in eye(3)]
        if state is None:
            state = [gates.add(rows, [m[j][0] for m in basis]) for j in range(4)]
        else:
            terms = [gates.mul(f, k) for k in rows for f in state]
            state = [gates.add(terms, [w for m in basis for w in m[j]]) for j in range(4)]
    squares = [gates.pair(j, j) for j in state]
    root = gates.add(squares, [1]*4)
    for x in product((0, 1), repeat=4*n):
        exact = prod(x[i]+x[i+1]+x[i+2]*(4**x[i+3]) for i in range(0, len(x), 4))
        y = gates.evaluate(x)
        assert all(y[k]**2 == y[s] for k, s in zip(state, squares))
        assert y[root] == exact
    print(n, "blocks,", 2**(4*n), "assignments, edges (amplitudes, shared squares + sum,"
          " separate squares + sum)", gates.edges(*state), gates.edges(root),
          sum(gates.edges(k)+1 for k in squares))


def grouped():
    # Two real amplitudes through the single symbolic complex pair.
    # Work over Z[sqrt(2)] using tuples, so no rounding can mask an error.
    def add(a, b):
        return a[0]+b[0], a[1]+b[1]

    def mul(a, b):
        return a[0]*b[0]+2*a[1]*b[1], a[1]*b[0]+a[0]*b[1]

    for x in product((0, 1), repeat=12):
        a, b = (1, 0), (0, 0)
        p = 1
        for i in range(0, 12, 4):
            cnt = x[i]+x[i+1]
            u = [(0, 0), (1, 0), (0, 1)][cnt]
            v = x[i+2]*(2**x[i+3])
            a, b = add(mul(a, u), mul(b, (-v, 0))), add(mul(b, u), mul(a, (v, 0)))
            p *= cnt + v*v
        assert add(mul(a, a), mul(b, b)) == (p, 0)


def square_classes():
    primes = (2, 3, 5, 7, 11)
    t = 1_000_110
    m = prod(primes)
    values = {prod(p for p, bit in zip(primes, x) if bit)
              for x in product((0, 1), repeat=len(primes))}
    assert len(values) == 32
    for v in values:
        residue = 1 + t*v
        for j in range(2, m+1):
            while residue % j == 0:
                residue //= j
        # A prime above m has odd valuation. It cannot occur for another v.
        assert isqrt(residue)**2 != residue
    print("32 private-prime checks at", t)


if __name__ == "__main__":
    square_classes()
    nested()
    grouped()
    print("256 nested assignments, 4096 grouped assignments, noncommuting control")
    for count in range(1, 4):
        materialize(count)
