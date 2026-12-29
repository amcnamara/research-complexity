"""Test the new phases of cube.md after a completed write at m=4."""
from itertools import product
from prints import (D, V, W, T, I, F, NAME, POSITIONS, O, Z, NEG,
                    p, common, tag, signature)
from faces import bank, faces, subsets
from replay import extract, target, condition, SINGLE, CONTROL

COLLECT, TEST, MARK, BUILD = 17, 18, 19, 20
INDEX = frozenset(I)
AXES = [frozenset(i for i in V if i & (1 << j)) for j in range(p.W)]
LEGAL = faces(V, AXES)
UNIONS = bank(AXES)
LOSS = {("loss", i, j): (common(((i,), "10"), 25) if not j else
                         common(((i, j), "1101"), 4))
        for i in I for j in V if i != j}
J = {("union", U): p.pack([O]+[((i,), "01") if i in U else Z for i in I])
     for U in subsets(INDEX) if U}
ROWS = D | LOSS | J | {("query", 0): common(NEG, 0)}
INVERSE = {v: k for k, v in ROWS.items()}
assert len(ROWS) == len(INVERSE)
Q = [INVERSE[common(((i,), "10"), 0)] for i in V]
MASK = [len(p.HEADER)+2+i for i in range(p.W)]
TOKEN = POSITIONS[1:]
RAW = {j: {x: int(v[j]) for x, v in ROWS.items()} for j in MASK+POSITIONS}
AUX = {x for x in W if frozenset(i for i, _ in x[2]) in LEGAL}
OUT = ROWS.keys() - T.keys() - LOSS.keys() - AUX
TESTS = {x: target(ROWS[x]) for x in OUT}
assert all(q in AUX or q in T for ts in TESTS.values() for q, _ in ts)


def smaller(x):
    _, h, f = x
    U = frozenset(i for i, _ in f)
    # Fix one split using only the numerical support.
    a, b = min(LEGAL[U][1], key=lambda ab: tuple(sorted(ab[0])))
    return tuple(("match", h, tuple(item for item in f if item[0] in A)) for A in (a, b))


def unions(U):
    if U not in UNIONS:
        return []
    K = UNIONS[U]
    if len(K) == 1:
        return [("loss", min(U), 0)]
    H = min(K, key=min)
    return [("union", H), ("union", frozenset().union(*(K-{H})))]


def reads(x):
    q = CONTROL | {("union", INDEX)}
    if x in T or x in LOSS:
        q.update((Q[0], Q[-1]))
        if x in LOSS:
            q.update((Q[x[1]], Q[x[2]]))
        if x[0] in ("bit", "name"):
            q.add(("pending", x[1]))
        if x[0] == "pending" and x[1]:
            q.add(("token", x[1]))
        if x[0] == "name" and x[3]:
            q.add(("token", x[3]))
    elif x in AUX:
        if x in SINGLE:
            q.update((SINGLE[x][0], ("pending", x[2][0][0])))
        else:
            q.update(smaller(x))
    else:
        q.update(row for row, _ in TESTS[x])
        if x in J:
            q.update(unions(x[1]))
    assert q <= ROWS.keys()
    return q | {x}


PERMITTED = {x: reads(x) for x in ROWS}


def startup(data, stale):
    # Start from the ready base with arbitrary stale auxiliary bits.
    a = {x: stale for x in ROWS}
    for x in T.keys() | LOSS.keys():
        a[x] = int(x == ("tag", 1))
    for i in V:
        for h in F:
            row, want = condition(i, h, data[i, h])
            a[row] = want
    return a


def step(a, u, op):
    # Successful phases, plus the failed early mark tests. The incoming
    # operand u is always an actual unsigned column.
    assert tag(a) == (0, 1, 0) and tag(u) not in ((0, 1, 0), (1, 0, 1))
    old = sum(a["phase", j] << (4-j) for j in range(5))
    sig = signature(u)
    if sig == (0, 0, 0, 0):
        assert not u[Q[0]] and u[Q[-1]] and not op and old in (0, COLLECT)
        phase = COLLECT
    else:
        assert sig in [(0, 1, 0, 0), (0, 0, 0, 1)]
        if op:
            if old == TEST and not a["union", INDEX]:
                return None, set()
            assert old in (TEST, MARK)
            phase = MARK
        else:
            assert old in (COLLECT, TEST, MARK, BUILD)
            phase = TEST if old in (COLLECT, TEST) else BUILD

    merge = max if op else min
    exact = {x: merge(a[x], u[x]) for x in ROWS}
    c = exact.copy()
    for x in T:
        if x[0] == "flip":
            c[x] = 1-exact[x]
        elif x[0] == "phase":
            c[x] = (phase >> (4-x[1])) & 1
        elif x[0] == "pending" and phase == MARK:
            i = x[1]
            mark = u["token", i] if i else sig[-1]
            c[x] = mark | (a[x] if old == MARK else 0)
        else:
            c[x] = a[x]
    for x in LOSS:
        c[x] = a[x]
        if phase == COLLECT:
            c[x] |= u[Q[x[1]]] & (1-u[Q[x[2]]])
    if phase == TEST:
        for x in J:
            qs = unions(x[1])
            c[x] = int(bool(qs) and (len(qs) == 1 or old == TEST)
                       and all(a[q] for q in qs))
            assert not exact[x]
    if phase == BUILD:
        for x in AUX:
            if x in SINGLE:
                q, want = SINGLE[x]
                c[x] = int(a[q] == want and a["pending", x[2][0][0]])
            else:
                c[x] = int(old == BUILD and all(a[q] for q in smaller(x)))
            assert not exact[x]
        if old == BUILD:
            for x in OUT:
                if all(a[q] == v for q, v in TESTS[x]):
                    c[x] = 1-exact[x]
    hit = {x for x in ROWS if exact[x] != c[x]}
    return c, hit

def walk(data, stale, missing=0, digits=MASK):
    a = startup(data, stale)
    for j in digits:
        a, _ = step(a, RAW[j], 0)
    for _ in range(p.W):
        a, _ = step(a, RAW[TOKEN[0]], 0)
    if len(set(digits)) < p.W:
        assert step(a, RAW[TOKEN[1]], 1)[0] is None
        return set()
    for i in I:
        a, _ = step(a, RAW[TOKEN[0 if i == missing else i]], 1)
    hit = set()
    for r in range(1, p.W+3):
        a, now = step(a, RAW[TOKEN[0]], 0)
        hit |= now
        for x in AUX:
            _, h, f = x
            U = frozenset(i for i, _ in f)
            want = (LEGAL[U][0] < r and missing not in U and
                    all(data[i, h] == v for i, v in f))
            assert a[x] == int(want)
        if r <= p.W+1 or missing:
            assert not now & OUT
    return hit


def run():
    budget = max(len(s)-1 for s in PERMITTED.values())
    assert budget <= 47
    reached = set()
    for j, x in enumerate(sorted(OUT, key=ROWS.get)):
        data = extract(ROWS[x])
        h = walk(data, j % 2)
        assert h & OUT == {x}
        reached |= h
    for j, f in enumerate(product(V, repeat=len(I))):
        data = {(i, h): f[i-1] if h in NAME else f[i-1] % 2 for i in V for h in F}
        reached |= walk(data, j % 2)
    assert (AUX | OUT) <= reached
    data = extract(ROWS["query", 0])
    for j in MASK:
        walk(data, 1, digits=[j]*(p.W+2))
    for i in I:
        walk(data, 1, missing=i)
    print(f"{len(ROWS)} test rows, {len(AUX)} eligible and {len(OUT)} outside "
          f"individually hit, prefetch maximum {budget}")
    print(f"{len(MASK)} missing-axis and {len(I)} missing-mark cases")


if __name__ == "__main__":
    run()
