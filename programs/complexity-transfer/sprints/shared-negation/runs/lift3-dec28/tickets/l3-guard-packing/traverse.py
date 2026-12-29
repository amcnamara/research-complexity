"""One positive traversal vs explicit shift and clipped grid. No host assumption."""
from collections import Counter, defaultdict
from itertools import product
from operator import and_, or_


def old(x, k):
    # Each producer feeds the next multiplexer directly and through its NOT.
    p, y = 0, x[0]
    for i in range(k):
        p = 2*p+y
        y = (y & x[2*i+1]) | ((1-y) & x[2*i+2])
    return p, y


def grid(k, P, data):
    N = 1 << k
    signs = defaultdict(set)
    for (p, w, y) in data:
        signs[p, w].add(y)
    level = {}
    for p, w in sorted(signs):
        s = signs[p, w]
        charge = [0]
        for (b, t), l in level.items():
            if b <= p and t <= w:
                a = signs[b, t]
                fall = int(b < p and 1 in a and 0 in s)
                rise = N*w//P-N*t//P if 1 in a and 1 in s else 0
                charge.append(l+max(fall, rise))
        level[p, w] = max(charge)
    D = 1+max(l for v, l in level.items() if 0 in signs[v])
    assert 1 < D <= 2*N
    Q = 1 << (D-1).bit_length()
    V = {}
    for z, w in product(range(2*N), range(P+1)):
        V[z, w] = max([0]+[2*l+int(1 in signs[p, t] and 2*p+1 <= z)
                             for (p, t), l in level.items() if p <= z//2 and t <= w])
    for p, w, y in data:
        assert V[2*p+y, w] == 2*level[p, w]+y

    def code(p, w):
        return level[p, w] if level[p, w] < D-1 else Q-1

    def query(i, n, z, w):
        target = 2*min((i+1)*(Q//n), D-1) if i+1 < n else 2*D-1
        return int(V[z, w] >= target)

    return Q, code, query, lambda p, w: level[p, w] > D-1


def shifted(k, P):
    N = 1 << k
    width = P//(N+1)+1
    Q = 2*N

    def code(p, w):
        return p+w//width

    def query(i, n, z, w):
        return int(code(z//2, w) >= (i+1)*(Q//n))

    return Q, code, query, lambda p, w: False


class DAG:
    def __init__(self):
        self.ops = []

    def gate(self, operation, x, y):
        self.ops.append((operation, x, y))
        return len(self.ops)-1

    def a(self, x, y):
        return self.gate(and_, x, y)

    def o(self, x, y):
        return self.gate(or_, x, y)

    def join(self, terms):
        value = "zero"
        for term in terms:
            value = self.o(value, term)
        return value

    def evaluate(self, values):
        for i, (op, x, y) in enumerate(self.ops):
            values[i] = op(values[x], values[y])
        return values


def physical(k, P, n, query):
    N = 1 << k
    dag = DAG()
    A, O = dag.a, dag.o
    # Compute every physical weight threshold, once.
    pop = ["one", "zero"]
    for i in range(P):
        pop = ["one"] + [O(pop[r], A(("x", i), pop[r-1]))
                         for r in range(1, i+2)] + ["zero"]
    assert len(dag.ops) == P*(P+1)
    lookup = {}
    for u, z in product(range(n), range(2*N)):
        bits = [query(u, n, z, wt) for wt in range(P+1)]
        assert bits == sorted(bits)
        lookup[u, z] = pop[bits.index(1) if any(bits) else P+1]
        if z:
            assert all(query(u, n, z-1, wt) <= bits[wt] for wt in range(P+1))

    rails = []
    flags = ["one"]
    y = ("x", 0)
    for depth in range(k):
        span = 2*N >> (depth+1)
        a = dag.join(A(A(f, ("f", u)), lookup[u, (2*i+1)*span-1])
                     for i, f in enumerate(flags) for u in range(n))
        rails.append((y, a))
        flags = [A(f, rail) for f in flags for rail in (a, y)]
        y = O(A(y, ("x", 2*depth+1)), A(a, ("x", 2*depth+2)))
    tail = dag.join(A(A(f, ("f", u)), O(lookup[u, 2*i], A(y, lookup[u, 2*i+1])))
                    for i, f in enumerate(flags) for u in range(n))
    out = tail
    for c, a in reversed(rails):
        out = O(A(c, a), A(O(c, a), out))
    assert len(dag.ops) == P*(P+1)+3*k+2*(N-1)+4*k+(3*(N-1)+5*N)*n
    return dag, out, tail, rails


def check(k, P):
    # One lane per subset of active flags, including empty and conflicting sets.
    inputs = list(product(range(2), repeat=P))
    data = [(old(x, k)[0], sum(x), old(x, k)[1]) for x in inputs]
    for name, use in (("shift", shifted(k, P)), ("grid", grid(k, P, data))):
        Q, code, query, beyond = use
        stats = Counter()
        for j in range(Q.bit_length()):
            n = 1 << j
            lanes = 1 << n
            ones = (1 << lanes)-1
            flags = {("f", i): sum(1 << v for v in range(lanes) if v >> i & 1)
                     for i in range(n)}
            dag, out, tail, rails = physical(k, P, n, query)
            for x, (p, wt, y) in zip(inputs, data):
                values = {("x", i): b*ones for i, b in enumerate(x)}
                values.update(flags, one=ones, zero=0)
                dag.evaluate(values)
                label = code(p, wt)//(Q//n)
                goal = 0
                for i in range(n):
                    terminal = name == "grid" and i+1 == n and code(p, wt) == Q-1 and y
                    if i < label or terminal:
                        goal |= flags["f", i]
                assert values[out] == goal
                stats["cases"] += lanes
                stats["strictly_above_clip"] += lanes*beyond(p, wt)
                assert values[tail] == goal
                active = ones
                for c, a in rails:
                    stats["double"] += (active & values[c] & values[a]).bit_count()
                    stats["lost"] += (active & ~(values[c] | values[a])).bit_count()
                    active &= values[c] ^ values[a]
                for i, (g, _) in enumerate(rails):
                    genuine = (p >> (k-1-i) & 1)*ones
                    stats["spoiled_readings"] += (values[g] ^ genuine).bit_count()
        assert stats["double"] and stats["lost"] and stats["spoiled_readings"]
        print(P, k, name, dict(stats))


if __name__ == "__main__":
    check(2, 5)
    check(2, 8)
