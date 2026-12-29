"""Check synthetic two-name prints using the earlier row and clock definitions."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bit-two-message-cut"))
from printed import Layout, ZERO, bit, binary, evaluate, inspect, unary, value, verified


class Bank:
    def __init__(self, p, n):
        self.p, self.n = p, n
        clock = self.clock = Layout(p, 0)
        L = clock.L = p + 2
        clock.count = 1 << L
        clock.base = clock.m = B = clock.count + L
        clock.clock = list(range(clock.count, B))
        clock.colour_mask = sum(1 << (t-1) for t in range(3, L+1, 2))
        self.S0, self.P0 = (clock.make((0,)*p, side) for side in (True, False))
        clock.controls(self.S0, self.P0)
        self.control = [clock.canonical(i) for i in range(L+1)]
        self.stop = B+8*n
        self.m = self.stop+3
        self.U = range(B, B+n)
        self.V = range(B+n, B+2*n)
        self.data = [*self.U, *self.V]

    def succ(self, D, X):
        assert len(D) == len(X) == self.p
        rows = self.S0+[ZERO]*(self.m-len(self.S0))
        for i, u in enumerate(self.data):
            W, shift = (X, 1) if i < self.n else (D, 2)
            mask = sum(bit(x, i % self.n) << (j+shift) for j, x in enumerate(W))
            rows[u] = unary(self.clock.name(mask >> 1))
            a = self.V.stop+3*i
            rows[a] = binary(u, self.clock.name(mask), "0110")
            rows[a+2] = binary(a+1, a+2, "0010")
        rows[self.stop+1] = binary(self.stop, self.stop+1, "0010")
        return verified(rows)

    def pred(self, F, G, J):
        assert 1 <= J <= self.p and len(F) == len(G) == self.n
        rows = self.P0+[ZERO]*(self.m-len(self.P0))
        for i, (u, (r, s)) in enumerate(zip(self.data, G+F, strict=True)):
            rows[u] = binary(self.V[r], self.V[s], "0110")
            a = self.V.stop+3*i
            rows[a+1], rows[a+2] = unary(a), unary(a+2)
        rows[self.stop] = unary((self.clock.clock+[self.m-1])[J+2])
        rows[self.stop+1] = unary(self.stop+1)
        return verified(rows)

    def factor(self, S, P):
        # Clock and subset bits are forced. S's payload uses only those bits.
        # P's payload uses only the head markers. Exhaust the remaining slots.
        assert all(S[u][0][0] < self.clock.count and set(P[u][0]) <= set(self.V)
                   for u in self.data)
        slots = [(self.V.stop+3*i, 3) for i in range(2*self.n)] + [(self.stop, 2)]
        assert S[-1] == P[-1] == ZERO
        for a, w in slots:
            allowed = set(range(self.V.stop)) | set(range(a, a+w)) | {self.m-1}
            assert all(set(M[v][0]) <= allowed for M in (S,P) for v in range(a,a+w))
        edges = set()
        for x,y in zip(self.control,self.control[1:]):
            y |= sum(value(S[u], x) << u for u in self.data)
            x |= sum(value(P[u], y) << u for u in self.data)
            for a, w in slots:
                answers = []
                for bits in range(1 << w):
                    tail = x | bits << a
                    head = y | sum(value(S[v], tail) << v for v in range(a,a+w))
                    if all(value(P[v], head) == bit(tail,v) for v in range(a,a+w)):
                        answers.append((tail,head))
                if not answers:
                    break
                assert answers == [(x,y)]
            else:
                edges.add((x,y))
        return edges

    def check(self, S, P, D, X, tests, exhaust):
        words = self.control.copy()
        for j,(x,d) in enumerate(zip(X,D,strict=True)):
            words[j+2] |= x << self.U.start
            words[j+3] |= d << self.V.start
        chosen = (1,1)+tests
        edges = {(x,y) for x,y,b in zip(words,words[1:],chosen) if b}
        if exhaust:
            assert self.factor(S,P) == edges
        else:
            # Guard equivalence reduces the edge test to each canonical pair.
            assert evaluate(P, 0) == 0
            for j,(x,y) in enumerate(zip(words,words[1:])):
                assert evaluate(S,x) == y
                assert (evaluate(P,y) == x) == bool(chosen[j])
        endpoints = inspect(S,P,edges) if exhaust else (
            set(x for x,_ in edges) ^ set(y for _,y in edges)) - {0}
        switches = [j for j,(l,r) in enumerate(zip((1,)+tests, tests+(0,))) if l != r]
        assert endpoints == {words[j+2] for j in switches}
        assert all(bit(words[j+2],0) == j % 2 for j in switches)
        return len(endpoints) == 1


def tiny():
    b = Bank(2,2)
    names = ((0,1),)*2
    def read(d):
        return 3*(bit(d,0) ^ bit(d,1))
    seen = set()
    total = unique = 0
    for D,X in product(product(range(4), repeat=2), repeat=2):
        S = b.succ(D,X)
        for J in (1,2):
            P = b.pred(names,names,J)
            tests = tuple(i < J and read(d) == x == prev
                          for i,(d,x,prev) in enumerate(zip(D,X,(0,)+D)))
            seen.add(tests)
            unique += b.check(S,P,D,X,tests,True)
            total += 1
    assert len(seen) == 4
    return total,unique,sorted(seen)


def simultaneous():
    # Two common rows, two active rows per sample. Duplicate all 6-bit columns.
    n = 128
    b = Bank(4,n)
    rows = tuple(sum(bit(i,j) << i for i in range(n)) for j in range(6))
    D = [rows[:4], rows[:2]+rows[4:]]
    prefix = (3,1)
    words = list(product(range(4),repeat=2))
    succ = {(u,x):b.succ(d,prefix+x) for u,d in enumerate(D) for x in words}
    def names(target):
        return tuple((0,sum(bit(x,i) << j for j,x in enumerate(target)) or 64)
                     for i in range(n))
    F = names((0,rows[0],rows[1],rows[2],rows[1],rows[4]))
    # For each unabridged P print read all four tail predictions directly.
    # The prediction table is independent of the data word.
    total = unique = 0
    for y in product(words,repeat=2):
        P = b.pred(F,names(prefix+y[0]+y[1]),4)
        assert evaluate(P,0) == 0
        for u,d in enumerate(D):
            targets = prefix+y[u]
            for j,row in enumerate(d):
                head = b.control[j+3] | (row << b.V.start)
                proposal = evaluate(P,head)
                assert proposal == b.control[j+2] | (targets[j] << b.U.start) | (
                    (d[j-1] if j else 0) << b.V.start)
            for x in words:
                tests = (True,True)+(x[0] == y[u][0],x[1] == y[u][1])
                total += 1
                unique += not (not tests[2] and tests[3])
                if x == (1,2):
                    assert b.check(succ[u,x],P,d,prefix+x,tests,False) == (
                        not (not tests[2] and tests[3]))
    # Test all S prints against a common P, including zero XOR requests.
    for (u,x), S in succ.items():
        d = D[u]
        assert b.check(S,P,d,prefix+x,(True,True,x[0] == 3,x[1] == 3),False) == (
            not (x[0] != 3 and x[1] == 3))
    return total,unique


if __name__ == "__main__":
    print("independent slots", tiny())
    print("shared P predictions", simultaneous())
