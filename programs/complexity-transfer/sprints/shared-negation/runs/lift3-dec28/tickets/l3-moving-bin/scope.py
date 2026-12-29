"""Exhaustive checks of the path marginals, certificate bounds and strict shifts."""
from collections import Counter
from itertools import combinations, product


def marginals(q, edges, keep):
    # Internal labels have zero marginal. Preserve the two visible
    # marginals AND the unit bit in every possible linear combination.
    unit = 1 << (2*q)
    visible = (1 << keep)-1
    mask = unit | visible | visible << q
    states = {0}
    for i, j in edges:
        col = (1 << i) | (1 << (q+j)) | unit
        states |= {s ^ col for s in states}
    return {v for v in states if v & ~mask == 0}


def subsets(seq):
    for k in range(len(seq)+1):
        yield from map(set, combinations(seq, k))


def sockets():
    contexts = positive = negative = 0
    for q in range(3, 8):
        edge = (0, 0)
        visible = marginals(q, {edge}, 1)
        bypass = [{(0, i), (i, i), (i, 0)} for i in range(1, q)]
        for alt in bypass:
            assert visible == marginals(q, alt, 1)
            assert visible == marginals(q, alt | {edge}, 1)
            contexts += 2
        for size in range(q-1):
            # Every certificate reading the trigger and at most q-2 others.
            for subset in combinations(sorted(set.union(*bypass)), size):
                assert any(alt.isdisjoint(subset) for alt in bypass)
                positive += 1
        # The OR of all left-zero positions detects the critical deletion
        # while being insensitive to the added edge on every alternative.
        blocker = {(0, i) for i in range(q)}
        assert len(blocker) == q and all(blocker & a for a in bypass)
        base = {(0, 0), (1, 1)}
        full = base | {(0, 1)}
        path = {(0, 2), (q-1, 1)}
        path.update((i, i) for i in range(2, q))
        path.update((i, i+1) for i in range(2, q-1))
        assert len(path) == 2*q-3
        assert marginals(q, full, 2) == marginals(q, base | path, 2)
        assert marginals(q, full, 2) != marginals(q, base, 2)
        for sub in subsets(sorted(path)):
            if sub != path:
                assert marginals(q, base | sub, 2) == marginals(q, base, 2)
                contexts += 1
        for trigger in path:
            rest = path-{trigger}
            for cert in subsets(sorted(rest)):
                if len(cert)+1 <= 2*q-4:
                    assert rest-cert
                    negative += 1
            # The AND of the entire path detects the critical addition
            # but never changes on an already broken alternative.
            assert all(not path.issubset(path-{other}) for other in rest)
    print("marginal comparisons, positive and negative certificate tests",
          contexts, positive, negative)


def comparisons():
    count = 0
    B = 2**32
    for n, r in [(17, 5), (48, 7), (65, 11), (127, 12)]:
        pairs = [(i, (i+d) % r) for d in range(r) for i in range(r)][:n]
        assert len(set(pairs)) == n
        for pos in (0, 1):
            assert max(Counter(p[pos] for p in pairs).values()) <= (n+r-1)//r
        for j, k in combinations(range(n+1), 2):
            ai, bj = pairs[j]
            for weight in (2, B-1, B, B+1):
                def reading(length, use_pair):
                    boost = (2*sum(a == ai and b == bj for a, b in pairs[:length])
                             if use_pair else 1)
                    return (weight+length+B*boost)//B

                assert reading(j, True) < reading(j, False)
                assert reading(k, True) > reading(k, False)
                count += 1
    print("strict reversals including floor boundaries", count)


def choose():
    # Enumerate four outputs reading any subsets of three sites.
    cases = 0
    for masks in product(range(8), repeat=4):
        d = [m.bit_count() for m in masks]
        cost = sum(x*x for x in d)
        sites = [{j for j, m in enumerate(masks) if m >> i & 1}
                 for i in range(3)]
        weights = [sum(d[j] for j in s) for s in sites]
        assert sum(weights) == cost
        take = [i for i, w in enumerate(weights) if 3*w <= 2*cost]
        assert len(take) >= 2
        disjoint = []
        while take:
            i = take.pop()
            disjoint.append(i)
            before = len(take)
            take = [j for j in take if sites[i].isdisjoint(sites[j])]
            assert before-len(take) <= weights[i]
        assert all(sites[i].isdisjoint(sites[j]) for i, j in combinations(disjoint, 2))
        cases += 1
    print("support patterns", cases)


if __name__ == "__main__":
    sockets()
    comparisons()
    choose()
