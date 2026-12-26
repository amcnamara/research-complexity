"""Compare the direct open-path test with reachability on small pyramids.

At n=32 check that the two tests can give opposite signs on one and
the same admissible mixed refinement of a clause violation.
"""
from itertools import combinations, product

from joint import A, B, N, P, Q, EPS, positive


def graph(n):
    return {(i, i+k): ((i, i+k-1), (i+1, i+k)) if k else ()
            for k in range(n) for i in range(n-k)}


def open_path(dag, marked):
    live = set()
    for v, pred in dag.items():
        if v not in marked and (not pred or any(p in live for p in pred)):
            live.add(v)
    return v in live


def small(n):
    dag = graph(n)
    root = (0, n-1)
    singles = frozenset(v for v in dag if not dag[v])
    assert not open_path(dag, singles)
    assert all(open_path(dag, singles-{v}) for v in singles)
    for q in sorted({2*n//3, n-1}):
        # Build the move graph on *all* configurations within the budget.
        value = {frozenset(s): open_path(dag, s)
                 for k in range(q+1) for s in combinations(dag, k)}
        adj = {s: [] for s in value}
        edges = 0
        for s, v in value.items():
            if root in s:
                assert not v
            for z in s:
                if all(u in s for u in dag[z]):
                    prev = s-{z}
                    assert v == value[prev]
                    adj[s].append(prev)
                    adj[prev].append(s)
                    edges += 1
        seen = {frozenset()}
        todo = list(seen)
        while todo:
            for s in adj[todo.pop()]:
                if s not in seen:
                    todo.append(s)
                    seen.add(s)
        assert all(value[s] and root not in s for s in seen)
        diff = sum(value.values())-len(seen)
        if n >= 4:
            assert diff > 0
        print(n, q, len(value), edges, len(seen), diff)


def signed(f, yes, no):
    return sum((-1)**sum(bits) * f(yes+[x for x, bit in zip(no, bits) if bit])
               for bits in product(range(2), repeat=len(no)))


def joint_case():
    dag = graph(N)
    parents = dag[0, N-1]
    assert set(parents) <= set(P)
    assert 6 <= Q < N-1
    cut = signed(lambda s: int(open_path(dag, set(s))), [], parents)
    peb = signed(lambda s: positive("P", s), [], parents)
    assert (cut, peb) == (-1, 1)
    chain = signed(lambda s: positive("A", s), A[:1], A[1:3])
    holes = signed(lambda s: positive("B", s), [], B[:1])
    assert chain == EPS/(2*N) and holes == -1/N
    print("open path, reachable", cut*chain*holes, peb*chain*holes)


if __name__ == "__main__":
    print("n, budget, states, legal insertions, reachable, open but unreachable")
    for size in range(2, 7):
        small(size)
    joint_case()
