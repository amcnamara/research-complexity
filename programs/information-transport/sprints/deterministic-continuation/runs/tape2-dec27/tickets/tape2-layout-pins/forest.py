"""Finite lookup counts, sparse prescriptions, and intermediate point terms."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations


def acyclic(edges, b):
    parent = list(range(2*b))

    def root(v):
        while v != parent[v]:
            v = parent[v]
        return v

    for a, c in edges:
        x, y = root(a), root(c+b)
        if x == y:
            return False
        parent[x] = y
    return True


def paint():
    good = bad = 0
    for b in (1, 2, 3):
        pairs = list(product(range(b), repeat=2))
        for t in range(5):
            for edges in combinations(pairs, t):
                cnt = Counter(tuple(v[a] ^ v[b+c] for a, c in edges)
                              for v in product((0, 1), repeat=2*b))
                if acyclic(edges, b):
                    assert len(cnt) == 1 << t
                    assert set(cnt.values()) == {1 << (2*b-t)}
                    good += 1
                else:
                    assert len(cnt) < 1 << t
                    bad += 1
        assert not acyclic([(0, 0)]*2, b)
    print("forests, obstructions, parallel controls", good, bad, 3)


def fraction():
    checked = 0
    for b in (2, 4, 6):
        for t in range(1, b//2+1):
            samples = product(product(range(b), repeat=2), repeat=t)
            above = sum(acyclic(s, b) for s in samples)
            assert 4*above >= b**(2*t)
            checked += 1
    for j in range(2, 25):
        b = 1 << j
        r = 4*j
        estimate = 2*sum(Fraction(1, 2**i) for i in range(2, r+1, 2))
        assert estimate + Fraction(2*b, 2**r) <= Fraction(3, 4)
    print("edge samples, cycle plus path margins", checked, 23)


def apply(code, i, r):
    op, j = code
    x = (i >> j) & 1
    if op == "not":
        return 1-r
    if op == "and":
        return r & x
    return r | x


def terms():
    # Fresh substitutions affect every occurrence of r2. The e=1
    # target ignores the two auxiliary inputs, so test e=0 here.
    checked = 0
    for size in range(1, 5):
        addresses = list(range(1 << size))
        domain = list(product((0, 1), (0, 1), addresses))
        for target in addresses:
            f = {i for i in addresses if i < target and i % 3 != 1}
            before = {(l, r, i): int(l or i in f) for l, r, i in domain}
            table = {(l, r, i): before[l | r, r, i] for l, r, i in domain}
            program = []
            for j in range(size):
                if target & (1 << j):
                    program.append(("and", j))
                else:
                    program.extend([("not", j), ("or", j), ("not", j)])
            current = []
            for code in program:
                table = {(l, r, i): table[l, apply(code, i, r), i] for l, r, i in domain}
                current.insert(0, code)
                for l, r, i in domain:
                    u = r
                    for op in current:
                        u = apply(op, i, u)
                    assert table[l, r, i] == (l | (i in f) | u)
                    checked += 1
            assert all(table[l, 1, i] == (l | (i in f) | (i == target)) for l, r, i in domain)
    print("intermediate substitution entries", checked)


def clocks():
    # The output can be cylinder-invariant while the decision to use
    # the shortcut is destroyed by changing just one unconstrained bit.
    checked = 0
    for w in product(range(2), repeat=8):
        if w[0] == 0 or sum(w)%2 == 0:
            continue
        for i in range(1, 8):
            changed = w[:i] + (1-w[i],) + w[i+1:]
            assert changed[0] == w[0] and sum(changed)%2 == 0
            checked += 1
    print("timing counterexamples", checked)


if __name__ == "__main__":
    paint()
    fraction()
    terms()
    clocks()
