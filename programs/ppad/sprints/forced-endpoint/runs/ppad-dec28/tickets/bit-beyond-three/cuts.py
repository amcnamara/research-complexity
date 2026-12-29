"""First-stop accounting on finite DAGs. No functional synthesis."""
from collections import Counter
from itertools import combinations
from random import Random


def audit(n, gates, terminal):
    # An external argument is a control port. All retained data gates
    # have at least one data parent. Terminals are separate one-bit ports.
    size = n+len(gates)
    child = [[] for _ in range(size+len(terminal))]
    u = 0
    for i, (a, b) in enumerate(gates, n):
        assert 0 <= a < i and -1 <= b < i
        child[a].append(i)
        if b == -1:
            u += 1
        else:
            child[b].append(i)
    for i, t in enumerate(terminal, size):
        child[t].append(i)
    assert all(child[i] for i in range(size))

    def follow(i):
        while len(child[i]) == 1:
            i = child[i][0]
        return i

    owner = {follow(i): i for i in range(n)}
    if len(owner) != n:
        return Counter({"pair_cut": 1})
    A = {v for v in owner if v < size}
    two = {v for v in A if len(child[v]) == 2}
    b = sum(len(child[v]) > 1 for v in range(size) if v not in A)
    e = sum(len(child[v])-1 for v in range(size))
    assert n + len(gates) + e + u == 2*len(gates) + len(terminal)
    assert n <= len(A) + len(terminal)
    assert 2*len(A)+b <= e+len(two)
    count = Counter({"distinct": 1})
    for k in range(1, min(4, len(two))+1):
        for choice in combinations(sorted(two), k):
            U = set(choice)
            ends = {follow(y) for x in U for y in child[x]}
            W, H = (ends & A)-U, ends-A
            assert len(W) <= 2*k
            pins = {owner[v] for v in U | W}
            assert len(pins) == k + len(W)
            # Check the cut using direct reachability on the original
            # graph, independently of the contracted paths.
            hit = W | H
            reached = pins-hit
            for i in range(size):
                if i in reached:
                    reached.update(x for x in child[i] if x not in hit)
            assert not any(i >= size for i in reached)
            assert (len(hit) < len(pins)) == (len(H) < k)
            count["sets"] += 1
            count["used_owners"] += int(bool(W))
            count["too_small"] += int(len(H) < k)
            count["needs_enlargement"] += int(len(H) < k <= len(hit))
    return count


def sample(rng):
    n = rng.randrange(3, 10)
    gates = []
    pending = set(range(n))
    for _ in range(rng.randint(n, 4*n)):
        j = n+len(gates)
        a = rng.randrange(j)
        b = rng.choice([-1, rng.randrange(j)])
        gates.append((a, b))
        pending.difference_update((a, b))
        pending.add(j)
    # Retain every node by observing it or a descendant. Extra
    # observation ports allow both split and nonsplit first stops.
    terminal = sorted(pending) + rng.sample(range(n), rng.randrange(n))
    return n, gates, terminal


if __name__ == "__main__":
    rng = Random(541)
    records = Counter()
    for _ in range(2000):
        records.update(audit(*sample(rng)))
    assert records["needs_enlargement"] and records["used_owners"]
    print(sorted(records.items()))
