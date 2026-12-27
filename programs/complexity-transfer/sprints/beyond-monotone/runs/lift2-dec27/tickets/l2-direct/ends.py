"""The final rank guard and disjoint exterior paths on a small host."""
from fractions import Fraction
from itertools import combinations, product


def last_rank():
    cases = intervals = 0
    for m in range(2, 10):
        for h in range(2, min(m, 5)+1):
            u = 2*m - h
            pins = list(map(set, combinations(range(m), h)))
            for s in pins:
                # Only the designated ends in s stay fixed. Zero works
                # before and after either set of restrictions.
                free = set(range(2*m)) - s
                assert len(free) == u
                for t in pins:
                    assert (len(free - t) >= u) == (s == t)
                    assert len(set(range(2*m)) - t) < u+1
                    cases += 1
            for start in range(2*m+1):
                for w in range(1, 2*m-start+2):
                    if w >= h and start <= u:
                        continue
                    assert w <= h and (w < h or start+w == 2*m+1)
                    intervals += 1
    print("rank guard pairs", cases, "surviving intervals", intervals)


V = set(range(8))
neigh = {i: {(i+j) % len(V) for j in (-2, -1, 1, 2)} for i in V}


def subsets(s):
    for i in range(len(s)+1):
        yield from map(set, combinations(sorted(s), i))


def separator(U, H):
    # Minimize directly over all deleted sets, including terminals.
    for W in subsets(V):
        seen = U-W
        while True:
            new = set().union(*(neigh[u] for u in seen)) - W - seen
            if not new:
                break
            seen |= new
        if not seen & H:
            return len(W)


def paths(U, H):
    # Unit capacities even on the extra arcs suffice on this example.
    source, sink = 16, 17
    arcs = {(source, 2*u) for u in U} | {(2*h+1, sink) for h in H}
    arcs |= {(2*i, 2*i+1) for i in V}
    arcs |= {(2*i+1, 2*j) for i in V-H for j in neigh[i]-U}
    residual = {i: set() for i in range(18)}
    for i, j in arcs:
        residual[i].add(j)
    value = 0
    while True:
        before = {source: None}
        queue = [source]
        for i in queue:
            for j in residual[i]:
                if j not in before:
                    queue.append(j)
                    before[j] = i
        if sink not in before:
            break
        j = sink
        while j != source:
            i = before[j]
            residual[i].remove(j)
            residual[j].add(i)
            j = i
        value += 1
    used = {(i, j) for i, j in arcs if j not in residual[i]}
    starts = [j for i, j in used if i == source]
    next_node = {i: j for i, j in used if i != source}
    assert len(starts) == value
    taken = set()
    for i in starts:
        assert i//2 in U
        while True:
            assert i % 2 == 0 and next_node[i] == i+1
            v = i//2
            assert v not in taken
            taken.add(v)
            i = next_node[i+1]
            if i == sink:
                assert v in H
                break
            assert v not in H and i//2 in neigh[v]
    return value


def exterior():
    alpha = min(Fraction(sum(len(neigh[u]-S) for u in S), len(S))
                for S in subsets(V) if 0 < len(S) <= len(V)//2)
    cases = 0
    for flags in product(range(3), repeat=len(V)):
        U = {i for i in V if flags[i] == 1}
        H = {i for i in V if flags[i] == 2}
        if U and H:
            k = paths(U, H)
            assert k == separator(U, H)
            assert (4+alpha)*k >= alpha*min(len(U), len(H))
            cases += 1
    print("exterior pairs", cases, "edge expansion", alpha)


if __name__ == "__main__":
    last_rank()
    exterior()
