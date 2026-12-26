"""Combine already supplied seed score cuts with a native circuit. No seed pricing."""
from itertools import product

from splice import Dag, cascade, free, splice


def forward(dag, wires):
    """Bitonic sorting network with high outputs first, padded by zeros."""
    if not wires:
        return [], []
    m = 1 << (len(wires)-1).bit_length()
    items = wires + [0] * (m-len(wires))
    saved = []
    size = 2
    while size <= m:
        gap = size // 2
        while gap:
            for i in range(m):
                j = i ^ gap
                if i < j:
                    a, b = items[i], items[j]
                    hi, lo = (i, j) if not i & size else (j, i)
                    items[hi], items[lo] = dag.gate("|", a, b), dag.gate("&", a, b)
                    saved.append((hi, lo, a, b))
            gap //= 2
        size *= 2
    return items[:len(wires)], saved


def backward(dag, signs, saved):
    if not signs:
        return []
    m = 1 << (len(signs)-1).bit_length()
    items = signs + [1] * (m-len(signs))
    for hi, lo, a, b in reversed(saved):
        x, y = items[hi], items[lo]
        items[hi] = dag.gate("|", x, dag.gate("&", b, y))
        items[lo] = dag.gate("|", x, dag.gate("&", a, y))
        if hi > lo:  # input positions are min(hi,lo) for a and max(hi,lo) for b
            items[hi], items[lo] = items[lo], items[hi]
    return items[:len(signs)]


def assemble(src, widths):
    count = len(widths)
    assert count in (2, 6)
    n, K = len(src.inputs), sum(widths)+1
    dag = Dag(n + 2*(K-1) + count)
    raw, even, odd = dag.inputs[:n], dag.inputs[n:n+K-1], dag.inputs[n+K-1:]
    U, saved = forward(dag, even)
    g, d = splice(src, K)

    def branches(signs):
        neg = backward(dag, signs, saved)
        votes = []
        start = 0
        for k, u in enumerate(widths):
            bound = neg[start:start+u] + [1]
            votes.append(dag.join(dag.gate("&", sig, odd[start+k+i])
                                  for i, sig in enumerate(bound)))
            start += u
        if count == 2:
            return votes
        return dag.maj(*votes[:3]), dag.maj(*votes[3:])

    def ask(W, e):
        # Branch placeholders have no consumers before the boundary.
        wires = [0, 1, *raw, *U, *([0]*(2*K)), *W, e]
        assert len(wires) == len(g.inputs)+2
        offset = 2+n+K-1
        for t, (op, a, b) in enumerate(g.gates):
            if t < g.boundary:
                assert all(not offset <= k < offset+2*K for k in (a, b))
            if t == g.boundary and e == 0:
                P, Q = branches([wires[k] for k in g.upper])
                wires[offset:offset+2*K] = [P]*K + [Q]*K
            wires.append(dag.gate(op, wires[a], wires[b]))
        return wires[g.out]

    prefix = []
    for j in reversed(range(d)):
        prefix.insert(0, dag.gate("~", ask([1]*j + [0] + prefix, 1)))
    dag.out = ask(prefix, 0)
    extra = 6*len(saved) + 2*(K-1+count) + (8 if count == 6 else 0)
    assert dag.nots == d
    assert len(dag.gates) == (d+1)*len(g.gates) + d + extra
    return dag


def check(src, widths):
    dag = assemble(src, widths)
    rows = 0
    for local in product(*(range(2*u+2) for u in widths)):
        even = [int(s >= 2*i) for s, u in zip(local, widths, strict=True)
                for i in range(1, u+1)]
        odd = [int(s >= 2*i+1) for s, u in zip(local, widths, strict=True)
               for i in range(u+1)]
        votes = [s % 2 for s in local]
        if len(votes) == 6:
            votes = [int(sum(votes[:3]) >= 2), int(sum(votes[3:]) >= 2)]
        for x in product(range(2), repeat=len(src.inputs)):
            h, f = src.evaluate(x)
            expect = h+sum(even), int(f+sum(votes) >= 2)
            assert dag.evaluate([*x, *even, *odd]) == expect
            rows += 1
    return rows, len(dag.gates), dag.nots


def budgets():
    matches = drops = 0
    for m in range(1, 65):
        for D in range(1, m+2):
            u = (m-1)//D
            for B in (2, 6, 14, 30, 62):
                K = (B*m+D-1)//D
                assert B*u < K
                for q in range(9):
                    R = 1 << q
                    old = (R+K-2).bit_length()
                    new = (R+B*u-1).bit_length()
                    assert new <= old
                    matches += int(new == old)
                    drops += int(new < old)
    return matches, drops


if __name__ == "__main__":
    print("synthetic exact cap matches, strict drops", budgets())
    cases = [(free(0), [0, 0]), (free(2), [0, 1]), (free(3), [2, 3]),
             (cascade(4), [5, 6]), (cascade(3), [0, 1, 0, 1, 0, 1]),
             (free(1), [1, 0, 2, 1, 0, 1])]
    tests = [check(src, widths) for src, widths in cases]
    print("signed rows", sum(t[0] for t in tests))
    print("rows, gates above tables, NOTs", tests)
