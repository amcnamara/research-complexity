"""Audit the entire physical library on a matched pair of three-cubes.

Use 0..7 for L, 8..15 for B and dimensions 1,2,4,8 for tuple bits.
Each bit of a large integer is one word. Different passes over a sample
use exactly the same ordered program of binary gates.
"""

from functools import reduce
from itertools import combinations
from operator import and_, or_

N, V, P, T = 8, 16, 256, 3
DIMS = (1, 2, 4, 8)
EDGES = [(w, w ^ d) for w in range(V) for d in DIMS if not w & d]
INNER = [(a, b) for a, b in EDGES if b < N]
OUTER = [(a, b) for a, b in EDGES if a >= N]
MATCH = [(i, i+N) for i in range(N)]


def edge(w, d):
    return w & ~d, w | d


def tree(base):
    order = [base]
    out = []
    for w in order:
        for d in DIMS[:3]:
            if w ^ d not in order:
                out.append(edge(w, d))
                order.append(w ^ d)
    assert len(order) == N
    return out


BRANCH = tree(N)
TREE = BRANCH + MATCH
LEAF = 12
ENDS = (11, 13, 14)
TAGS = [min(e for e in OUTER if e not in TREE and w in e) for w in ENDS]
DIM = [a ^ b for a, b in TAGS]
assert all(set(e) & set(ENDS) == {w} for w, e in zip(ENDS, TAGS))
assert len(TREE) == 15 and sum(LEAF in e for e in BRANCH) == 1
assert set(ENDS).isdisjoint({LEAF})
assert all((i, j) not in EDGES for i, j in combinations(ENDS, 2))
U, W = [d for d in DIMS if edge(LEAF, d) not in TREE]
SQUARE = [16*LEAF+i for i in (0, U, W, U | W | 8)]
MARK = [16*w+d for w, d in zip(ENDS, DIM)]


def program():
    # State keys store the 1-address edges crossing the processed prefix.
    # OR merges partial rows that have the same boundary pattern.
    gates = []

    def gate(op, i, j):
        gates.append((op, i, j))
        return P + len(gates) - 1

    masks = {e: 1 << i for i, e in enumerate(EDGES)}
    states = {0: None}
    for w in range(V):
        future = [r for r in range(16) if not r & w]
        step = {}
        for key, prior in states.items():
            past = sum(d for d in DIMS if w & d and key & masks[edge(w, d)])
            keep = key
            for d in DIMS:
                if w & d:
                    keep &= ~masks[edge(w, d)]
            for r in future:
                dest = keep | sum(masks[edge(w, d)] for d in DIMS if r & d)
                u = 16*w + (past | r)
                x = u if prior is None else gate(and_, prior, u)
                if dest in step:
                    x = gate(or_, step[dest], x)
                step[dest] = x
        states = step
    assert states == {0: P+len(gates)-1}
    return gates


BODY = program()
NR = 1 << len(INNER)
# All slopes with zero intercept, and all nonzero constant tree patterns.
NC = NR + (1 << (N-1))-1
R = (1 << NR)-1
C = ((1 << NC)-1) << NR
ALL = R | C


def variable(n, i):
    block = (1 << i)
    return (((1 << n)-1) // ((1 << block)+1)) << block


def inner_ports():
    addr = {e: variable(NR, i) for i, e in enumerate(INNER)}
    const = {e: (variable(1 << (N-1), i) >> 1) << (NR+NR)
             for i, e in enumerate(tree(0))}
    ports = []
    for w in range(N):
        for r in range(8):
            row = R
            valid = 0 if w == 0 else C
            for d in DIMS[:3]:
                e = edge(w, d)
                value = addr[e]
                row &= value if r & d else R ^ value
                valid ^= const.get(e, 0)
                if r & d:
                    valid ^= value << NR
            ports.append(row | valid)
    assert len(set(ports)) == 64
    return ports


LITERALS = inner_ports()


def sample(s):
    # X_s and Y_s, followed separately by the library-cost projection.
    x = []
    for w in range(N):
        block = LITERALS[8*w:8*w+8]
        x.extend(block)
        x.extend(C ^ (u & C) for u in block)
    sparse = list(x)
    for w in range(N):
        sparse[16*w+8:16*w+16] = [0]*8
    ones = {e for i, e in enumerate(TAGS) if s >> i & 1}
    changes = set(TREE) | (set(TAGS) - ones)
    for w in range(N, V):
        selected = sum(d for d in DIMS if edge(w, d) in ones)
        slopes = sum(d for d in DIMS if edge(w, d) in changes)
        assert not selected & slopes
        for r in range(16):
            x.append((R if r == selected else 0) | (0 if (slopes & r).bit_count() % 2 else C))
            sparse.append(ALL if r == selected else 0)
    assert all(x[p] == (ALL if s >> i & 1 else 0) for i, p in enumerate(MARK))
    assert all(not u & R or u & C == C for u in x[16*N:])
    return x, sparse


def body(masked):
    values = list(masked)
    for op, i, j in BODY:
        values.append(op(values[i], values[j]))
    return values


def controls(x, cut):
    slots = list(x)

    def gate(w):
        slots.append(w)
        return w

    def fold(op, bits):
        return reduce(lambda a, b: gate(op(a, b)), bits)

    p = [x[i] for i in MARK]
    d = [x[i+8] for i in MARK]
    q = [fold(or_, (x[16*w+j] for j in range(16) if j != k))
         for w, k in zip(ENDS, DIM)]
    r = [gate(a | b) for a, b in zip(p, q)]
    h = fold(and_, [fold(or_, [x[i] for i in SQUARE])] + q)
    ok = fold(and_, (gate(x[16*w+j] | x[16*w+j+(a ^ b)])
                     for a, b in TREE for w in (a, b)
                     for j in range(16) if not (a ^ b) & j))
    assert len(slots)-P == 32*V + 16*T - 30
    if cut == "live":
        uses = [ALL ^ h]*T
    elif cut == "repaired":
        uses = p
    else:
        uses = [ALL if cut >> i & 1 else 0 for i in range(T)]
    u = [gate(a & b) for a, b in zip(uses, r)]
    a = fold(and_, (gate(z | b) for z, b in zip(q, u)))
    b = gate(ok & fold(or_, (gate(z & bit) for z, bit in zip(d, u))))
    prior = [gate(a & bit) for bit in x]
    masked = [gate(y | b) for y in prior]
    assert len(slots)-P+1 == 64*V + 21*T - 30
    # Fixed use bits themselves are constants. Count only old binary gates.
    return slots[:-P], masked, a, b


def trial(s):
    x, sparse = sample(s)
    assert body(x)[-1] == body(sparse)[-1] == R
    for cut in ("live", "repaired"):
        _, inputs, a, b = controls(x, cut)
        assert a & R == R and not b & C
        assert body(inputs)[-1] == R
    literals = set(LITERALS)
    n = 0
    for c in range(1 << T):
        slots, inputs, a, b = controls(x, c)
        assert a == (C if s & ~c else ALL)
        assert b == (C if c & ~s else 0)
        for w in slots:
            assert not w & R or w & C == C or w in literals
        values = body(inputs)
        if s & ~c:
            assert all(not w & R for w in values)
        if c & ~s:
            assert all(w & C == C for w in values)
        expected = (0 if s & ~c else R) | (C if c & ~s else 0)
        assert values[-1] == expected
        assert (values[-1] == R) == (c == s)
        n += len(slots) + len(values)
        del values

        _, inputs, a, b = controls(sparse, c)
        assert not b and a == (0 if s & ~c else ALL)
        values = body(inputs)
        if s & ~c:
            assert not any(values)
        else:
            assert values[-1] == R
            if c == s:
                distinct = len(set(values[P:]) - literals - {0, ALL})
        del values
    return n, distinct


def closure_controls():
    # Supersets of all realizable positive and negative control states.
    from itertools import product
    from merge import interpolate

    counts = [0, 0]
    choices = [(p, q, d) for p, q, d in product(range(2), repeat=3) if d <= q]
    for stars in product(choices, repeat=T):
        p, q, d = zip(*stars)
        r = [pi | qi for pi, qi in zip(p, q)]
        actual = sum(u << i for i, u in enumerate(p))
        for tree_ok, square_ok, label in product(range(2), repeat=3):
            if label and not all(r):
                continue
            if not label and tree_ok and not (square_ok and all(q) and
                                               all(a != b for a, b in zip(p, d))):
                continue
            counts[label] += 1
            table = []
            for c in range(1 << T):
                used = [ri & (c >> i) for i, ri in enumerate(r)]
                hi = tree_ok and any(a & b for a, b in zip(d, used))
                lo = all(a | b for a, b in zip(q, used))
                table.append(int(hi or (lo and label)))
            live = 0 if square_ok and all(q) else (1 << T)-1
            assert table[live] == table[actual] == label
            for b in range(2, T+1):
                assert table[interpolate(T, actual, table, b)] == label
    return counts


def main():
    counts = [trial(s) for s in range(1 << T)]
    assert len(set(counts)) == 1
    n, distinct = counts[0]
    cost = len(BODY)+64*V+21*T-30
    assert n == (1 << T)*(cost-1+P)
    print(f"{len(BODY)} body gates, {cost} live gates, {n} saved slots per pattern")
    print(f"{NR} addresses, {NC} tables per pattern, {(NR+NC)*(1 << T)} in total")
    print(f"{distinct} restricted body functions beyond inputs and constants, "
          f"giving at least {distinct*(1 << T)} joint gates")
    print("abstract negative and positive control states:", closure_controls())


if __name__ == "__main__":
    main()
