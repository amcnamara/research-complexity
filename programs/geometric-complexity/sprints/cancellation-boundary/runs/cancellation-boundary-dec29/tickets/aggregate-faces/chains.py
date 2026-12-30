"""Ordinary matching control. Test nested tight odd sets and every optional edge."""
from itertools import combinations


def edge(a, b):
    return 1 << a | 1 << b


def completions(n):
    # Grow a chain by adjoining one unordered pair. Each prefix leaves
    # exactly one vertex free. Finally pair that vertex to the spare.
    states = [(0, ())]
    for a in range(1, n-1, 2):
        b = a+1
        states = [(w, m+(edge(i, j),)) for root, m in states
                  for w, i, j in ((root, a, b), (a, b, root), (b, root, a))]
    return {m+(edge(root, n-1),) for root, m in states}


def deficiency(subset, matching):
    return subset.bit_count()-2*sum(e & subset == e for e in matching)


def all_perfect(v):
    if not v:
        yield frozenset()
        return
    first, *others = v
    for j in others:
        for rest in all_perfect([x for x in others if x != j]):
            yield rest | {edge(first, j)}


def check(n):
    universe = {edge(i, j) for i, j in combinations(range(n), 2)}
    forced = {edge(i, n-1) for i in range(n-1)}
    for a in range(1, n-1, 2):
        forced.update((edge(0, a), edge(0, a+1), edge(a, a+1)))
        if a+2 < n-1:
            forced.add(edge(a+1, a+2))
    prefix = {(1 << k)-1 for k in range(3, n, 2)}
    tight = {w for w in range(1 << (n-1)) if w.bit_count() >= 3 and w.bit_count() % 2}
    dense = completions(n)
    assert {frozenset(m) for m in dense} == {
        m for m in all_perfect(list(range(n))) if all(deficiency(v, m) == 1 for v in prefix)}
    assert len(dense) == 3**((n-2)//2)
    sparse = [m for m in dense if forced.issuperset(m)]
    for m in sparse:
        tight = {w for w in tight if deficiency(w, m) == 1}
    assert tight == prefix
    assert {e for m in sparse for e in m} == forced
    # With no other added edge, each individual new edge is supported.
    for e in universe-forced:
        assert any(e in m and forced.union({e}).issuperset(m) for m in dense)
    optional = sorted(universe-forced)
    cases = 0
    if n <= 8:
        for mask in range(1 << len(optional)):
            keep = forced | {e for j, e in enumerate(optional) if mask >> j & 1}
            winners = [m for m in dense if keep.issuperset(m)]
            assert set().union(*winners) == keep
            assert set(sparse) <= set(winners)
            cases += 1
    print("vertices, mandatory, optional, dense winners, exhaustively checked masks",
          n, len(forced), len(optional), len(dense), cases)


if __name__ == "__main__":
    assert __debug__
    for n in (4, 6, 8, 10, 12):
        check(n)
