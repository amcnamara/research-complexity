"""Backward allocation on all short consuming and retained join traces."""
from itertools import permutations, product
from collections import Counter


def trace(pool, actions):
    # Assign a different occurrence index to each newly inserted bit.
    values = [[() for _ in range(pool)]]
    for t, (op, i, j) in enumerate(actions):
        w = values[-1].copy()
        if op == "add":
            w[i] += (t,)
        else:
            w[i] += w[j]
            if op == "consume":
                w[j] = ()
        values.append(w)
    result = sum(values[-1], ())
    mult = Counter(result)
    K = max(mult.values(), default=1)
    assert K <= 2**sum(op == "retain" for op, _, _ in actions)
    demand = [None]*(len(actions)+1)
    demand[-1] = [int(bool(row)) for row in values[-1]]
    for t in reversed(range(len(actions))):
        op, i, j = actions[t]
        d = demand[t+1].copy()
        if op == "add":
            assert mult[t] == d[i]
        else:
            d[j] = d[i] + (d[j] if op == "retain" else 0)
        demand[t] = [c if row else 0 for c, row in zip(d, values[t])]
        assert all(c <= K for c in demand[t])
    # Consume each allocated copy once, using empty lists where needed.
    lists = [[] for _ in range(pool)]
    for t, (op, i, j) in enumerate(actions):
        q = demand[t+1][i]
        targets = []
        for _ in range(q):
            u = lists[i].pop() if values[t][i] else ()
            if op == "add":
                targets.append(u+(t,))
            else:
                v = lists[j].pop() if values[t][j] else ()
                targets.append(u+v)
        assert not lists[i]
        lists[i] = targets
        for row, d, xs in zip(values[t+1], demand[t+1], lists):
            assert len(xs) == d
            assert all(z == row for z in xs)
    assert sum((w for group in lists for w in group), ()) == result
    return K


def cases(pool, length):
    ops = [("add", i, None) for i in range(pool)]
    ops += [(op, i, j) for op in ("retain", "consume") for i, j in permutations(range(pool), 2)]
    return Counter(trace(pool, row) for row in product(ops, repeat=length))


def transport():
    checks = 0
    for a in range(5, 25):
        for v in range(1, a+1):
            k = a*v
            if a+(k+1)*2*a*a > 2**a:
                continue
            ids = list(range(k))
            # Entry identity encodes its source insertion among the a lists.
            streams = [[(i, j) for j in ids] for i in range(a)]
            block = sum(streams, [])
            raw = block*v
            assert set(Counter(raw).values()) == {v}
            assert v-1 <= a-1 and v-1+a-1 < 2*a
            for r in range(k):
                copy = raw[k*r:k*(r+1)]
                assert [j for _, j in copy] == ids
                assert copy[r][1] == r
            checks += 1
    return checks


if __name__ == "__main__":
    for pool, length in ((2, 6), (3, 4)):
        c = cases(pool, length)
        print(sum(c.values()), "histories, largest observed multiplicity", max(c))
    print(transport(), "repeated-list layouts")
