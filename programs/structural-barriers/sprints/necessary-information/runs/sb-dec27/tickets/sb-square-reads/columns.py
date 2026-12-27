"""Finite check of the equal-size column selections and the row tests."""
from collections import Counter, deque
from itertools import product


def graph(b, cols):
    adj = {v: set() for v in product(range(b), repeat=2)}
    for i, j in adj:
        if j + 1 < b:
            adj[i,j].add((i,j+1))
            adj[i,j+1].add((i,j))
        if i + 1 < b and j in cols:
            adj[i,j].add((i+1,j))
            adj[i+1,j].add((i,j))
    d = {(0, 0): 0}
    queue = deque(d)
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in d:
                d[v] = d[u] + 1
                queue.append(v)
    assert d == {(i,j): i+j for i,j in adj}
    return adj, Counter(map(len, adj.values()))


def check(s):
    b = 3**s
    spread = [0, *range(2, b-1, s)]
    packed = list(range(0, 2*len(spread), 2))
    x, deg = graph(b, spread)
    y, deg2 = graph(b, packed)
    assert deg == deg2
    assert packed[-1] < b-1 and b-1-spread[-1] <= s
    assert all(2 <= b1-a <= s for a,b1 in zip(spread, spread[1:]))
    # Every suffix past the last packed column changes precisely one reply.
    # Check a top, middle and bottom row.
    for i in (0, b//2, b-1):
        for j in range(packed[-1]+1, b):
            tail = {(i,c) for c in range(j, b)}
            assert (0,0) not in tail
            assert [(u,v) for u in tail for v in y[u] if v not in tail] == [((i,j), (i,j-1))]
    # Count the initial vote mistakes required for a wrong accepted prefix.
    for length in (2, s):
        for mask in range(1 << length):
            if mask.bit_count() % 2 == 0:
                wrong = any((mask & ((1 << t)-1)).bit_count() % 2 for t in range(1,length))
                assert not wrong or mask.bit_count() >= 2
    print(b, len(spread), "edges", sum(map(len, x.values()))//2,
          "degrees", dict(sorted(deg.items())), "radius", 2*b-2,
          "tail lengths", b-1-spread[-1], b-1-packed[-1])


if __name__ == "__main__":
    for s in (3, 4, 5):
        check(s)
