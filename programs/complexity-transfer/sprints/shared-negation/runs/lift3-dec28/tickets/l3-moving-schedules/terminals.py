"""Finite checks of terminal recognition and path compression.
These start after the local tree-pattern certificates of trees.py.
"""
from itertools import product
from collections import Counter


def classify(table):
    # Two sides. A displayed leaf has (socket side, varies at tuple).
    return all(any(i == side and varies for i, varies in table)
               for side in (0, 1))


def role_tests():
    c = Counter()
    for transmitted, parity in product((0, 1), repeat=2):
        if transmitted and parity:
            continue
        for side, count in product((0, 1), range(1, 6)):
            # Include the mistaken identification that would result
            # from reading the parity interior on an unused leaf.
            actual = [(side, True)]*count
            if transmitted:
                actual += [(1-side, True)]
            else:
                actual += [(1-side, False)]
            assert classify(actual) == transmitted
            if parity:
                assert classify(actual[:-1]+[(1-side, True)])
                c["false channel if using interior"] += 1
            c["certificates"] += 1
    return c


def partners(edges, ends):
    # Reachability on two copies, no route labels in the query.
    adj = {}
    for a, b, bit in edges:
        for x, y in ((a, b), (b, a)):
            for i in range(2):
                adj.setdefault((x,i), []).append((y,i^bit))
    ans = {}
    for t in ends:
        reached = {(t,0)}
        todo = list(reached)
        while todo:
            for p in adj[todo.pop()]:
                if p not in reached:
                    todo.append(p)
                    reached.add(p)
        pair, = [(z, k) for z, k in reached if z in ends and z != t]
        assert (t,1) not in reached
        ans[t] = pair
    return ans


def test_paths():
    # Two channels and one, two or three relays per path. Endpoints
    # expose one channel each, internal equations two. Labels change.
    c = Counter()
    for a, b in product(range(1,5), repeat=2):
        for labels in product((0,1), repeat=a+b):
            paths = (list(range(a+1)), list(range(a+1,a+b+2)))
            gates = []
            ends = []
            for path, shifts in zip(paths, (labels[:a], labels[a:])):
                gates.extend(zip(path, path[1:], shifts))
                ends += [path[0], path[-1]]
            match = partners(gates, set(ends))
            assert len(match) == 4
            for path, shifts in zip(paths, (labels[:a], labels[a:])):
                t, u = path[0], path[-1]
                assert match[t] == (u, sum(shifts)%2)
                assert match[u] == (t, sum(shifts)%2)
                for x in (0,1):
                    y = x
                    for z in shifts:
                        y ^= z
                    assert x ^ match[t][1] == y
                    c["path extensions"] += 1
            c["assignments"] += 1
    return c


def test_counts():
    # Recover multiplicities after choosing among candidate terminal
    # locations. Several terminals can share a representative socket.
    c = Counter()
    for slots in product(range(3), repeat=6):
        for active in product((0,1), repeat=6):
            if sum(active) not in (2,4,6):
                continue
            seen = {i for i, b in zip(slots, active) if b}
            inferred = sum(any(t == s and b for t, b in zip(slots, active))
                           for s in range(3))
            assert len(seen) == inferred
            for i in range(6):
                a = sum(active[:i]+active[i+1:]) >= sum(active)
                assert a == (not active[i])
            c["endpoint configurations"] += 1
    return c


if __name__ == "__main__":
    print(dict(role_tests() + test_paths() + test_counts()))
