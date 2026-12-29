"""Verify forced bits and both reachability rails on small incidence graphs.
No search for systems or assignments. Every active incidence has multiplicity >= 2.
"""
from itertools import product

N = 6
V = set(range(N))
# Each fixed column gives the candidate neighbors of a label.
LABELS = [{0, 1, 2, 3}, {0, 1, 4}, {2, 3, 4, 5}, {4, 5, 0}]
MARKS = [(a, j) for a, A in enumerate(LABELS) for j in range(3, len(A)+1)]


def run(active, labels, w, B, extend, fill):
    t = w*B
    nbs = [set().union(*(A & active for A in labels if x in A)) for x in V]

    def walk(s, steps):
        for _ in range(steps):
            s = s.union(*(nbs[x] for x in s))
        return s

    cc = [walk({x}, N) if x in active else set() for x in V]
    balls = {i: walk(labels[i[0]] & active, (1+extend)*t-1) for i in MARKS}
    on = {i for i in MARKS if len(active & labels[i[0]]) >= i[1]}

    def load(U):
        return [sum(x in balls[i] for i in U) for x in V]

    def total(U):
        d = load(U)
        return sum(B+1 if fill and any(d[y] > B for y in cc[x])
                   else min(d[x], B+1) for x in V)

    d = load(on)
    r = total(on)//t
    off = {i for i in MARKS if total(on | {i}) >= (r+1)*t}
    assert not off & on
    good = set()
    for x in active:
        if fill:
            enough = len(cc[x]) >= t and max(d[y] for y in cc[x]) <= B
        else:
            enough = all(sum(d[y] <= B for y in balls[i]) >= t
                         for i in set(MARKS)-on if labels[i[0]] & cc[x])
        if enough:
            good.add(x)
            assert all(i in off for i in set(MARKS)-on if labels[i[0]] & cc[x])
    cert = set()
    for a, A in enumerate(labels):
        for m in range(2, len(A)+1):
            if len(active & A) >= m and (m == len(A) or (a, m+1) in off):
                cert.update((a, v) for v in A if len((active & A)-{v}) >= m)
    assert all(v not in active for _, v in cert)
    H = [V-{u} for u in range(N)]
    for _ in range(N):
        H = [H[u].intersection(*(H[v] if v in active else set()
                                 for a, A in enumerate(labels) if u in A
                                 for v in A if (a, v) not in cert)) for u in range(N)]
    assert all(H[u].isdisjoint(cc[u]) for u in active)
    assert all(H[u] == V-cc[u] for u in good)
    return len(good), sum(H[u] != V-cc[u] for u in active), len(on), len(off)


if __name__ == "__main__":
    counts = [0]*4
    tests = 0
    for mask, cap, params in product(range(1 << N), range(1, 1 << 4),
                                     product([1, 2, 3], [1, 2], [0, 1], [False, True])):
        A = {x for x in V if mask >> x & 1}
        labs = [S if cap >> j & 1 else set() for j, S in enumerate(LABELS)]
        if any(len(S & A) == 1 for S in labs) or any(not any(x in S for S in labs) for x in A):
            continue
        counts = [a+b for a, b in zip(counts, run(A, labs, *params))]
        tests += 1
    print("tests, certified starts, incomplete starts, true marks, off certificates")
    print(tests, *counts)
    assert all(counts)
