"""Small controls for the OR connection and frozen-prefix comparison."""
from collections import Counter
from itertools import product
from supports import parity

counts = Counter()
# An odd triangle, two two-permission paths, a three-vertex contact tree.
edges = [(0,1),(1,2),(2,0),(0,3),(3,4),(1,5),(5,6),(2,7),(7,8),(8,9)]
incident = [sum(1 << i for i,e in enumerate(edges) if u in e) for u in range(10)]
universe = range(1 << len(edges))


def rows(x, state):
    ans = [set() for _ in incident]
    for u,I in enumerate(incident):
        for z in universe:
            if z & I != z:
                continue
            if u == 2:
                contact = (z >> 7) & 1
                valid = (state != -1 or contact == 0) and parity(z & 7) ^ (contact and state == 1)
            elif 3 <= u <= 6:
                valid = z == 0 or (z == I and (x >> (u-3)) & 1)
            else:
                valid = not parity(z)
            if valid:
                ans[u].add(z)
    return ans


def check():
    matrix = {(x,t):rows(x,t) for x in range(16) for t in (-1,0,1)}
    for (x,t), A in matrix.items():
        success = x & 3 == 3 or x & 12 == 12
        if t == -1:
            for j in (0,1):
                assert all(a <= b for a,b in zip(A,matrix[x,j]))
        for j in range(4):
            assert all(a <= b for a,b in zip(A,matrix[x | (1 << j),t]))
        reachable, flags, completions = set(),set(),0
        for z in universe:
            misses = [v for v,I in enumerate(incident) if z & I not in A[v]]
            if not misses:
                support = {v for v,I in enumerate(incident) if z & I}
                assert len(support) > 2
                assert sum((z >> j) & 1 for j in (3,5)) == 1
                completions += 1
            if len(misses) == 1:
                reachable.add(misses[0])
            values = [{parity(z & s) for s in row} for row in A]
            if all(len(V) == 1 for V in values) and sum(next(iter(V)) for V in values) % 2:
                assert z & 7 == 7
                assert (z >> 3) & 1 and (z >> 5) & 1
                assert z >> 7 in (0,7)
                flags.add(z >> 7 & 1)
            counts["edge_vectors"] += 1
        assert reachable >= {0,1,2}  # all regions of order at most two pass
        assert bool(completions) == success
        allowed = {0,1} if t == -1 else {t}
        assert flags == (set() if success else allowed)
        counts["failed" if not success else "successful"] += 1


def cut():
    # Suffix of cut inputs and cut output can be arbitrary upon mismatch.
    for k in range(7):
        for reference,truth in product(range(1 << k), repeat=2):
            gap = reference ^ truth
            for low in range(1 << max(0,gap.bit_length()-1)):
                cutbits = truth ^ low
                for out in (0,1):
                    tail = out
                    for j in range(k):
                        b = cutbits >> j & 1
                        tail = (tail & b) if reference >> j & 1 else (tail | b)
                    assert tail == (out if not gap else int(truth > reference))
                    counts["comparisons"] += 1


if __name__ == "__main__":
    check()
    cut()
    print(dict(counts))
