"""Finite tests for the two endpoints. Intended only for order at most six."""
from itertools import combinations
from math import factorial


def check(v, k):
    pairs = list(combinations(range(v), 2))
    cand = [[i for i, (a, b) in enumerate(pairs) if a in group and b in group]
            for group in combinations(range(v), k)]
    cliques = [sum(1 << i for i in indices) for indices in cand]
    triple = [(i, j, l) for i, j, l in combinations(range(v), 3)]
    unit = factorial(v)
    threshold = (k-1)*unit
    coeff = [unit//(v-d) for d in range(v)]
    active_yes = tight_no = tight_yes = 0
    for word in range(1 << len(pairs)):
        answer = any(word & group == group for group in cliques)
        edges = [0]*v
        for pos, (x, y) in enumerate(pairs):
            if word >> pos & 1:
                edges[x] |= 1 << y
                edges[y] |= 1 << x
        core = (1 << v)-1
        for _ in range(v):
            nxt = sum(1 << i for i in range(v)
                      if core >> i & 1 and (edges[i] & core).bit_count() >= k-1)
            if nxt == core:
                break
            core = nxt
        inside = sum((edges[i] & core).bit_count() for i in range(v) if core >> i & 1)
        many = inside >= k*(k-1)
        assert not answer or many
        assert not (many and not answer) or core.bit_count() >= k+1
        active_yes += answer and core.bit_count() == k

        degree = [line.bit_count() for line in edges]
        score = sum(coeff[d] for d in degree)
        assert answer or score <= threshold
        if score != threshold:
            continue
        neg = [0]*v
        for x, y in pairs:
            high = score
            if not edges[x] >> y & 1:
                high += sum(coeff[degree[i]+1]-coeff[degree[i]] for i in (x, y))
            if high > threshold:
                neg[x] |= 1 << y
                neg[y] |= 1 << x
        assert all((edges[i] ^ neg[i]) == (1 << v)-1-(1 << i) for i in range(v))
        defect = any(((neg[x] >> y) & (neg[y] >> z) & (edges[x] >> z) & 1)
                     for a, b, c in triple for x, y, z in ((a, b, c), (b, c, a), (c, a, b)))
        assert answer == defect
        tight_yes += answer
        tight_no += not answer
    return 1 << len(pairs), active_yes, tight_no, tight_yes


if __name__ == "__main__":
    cases = [check(v, k) for v in range(3, 7) for k in range(2, v+1)]
    print("cases, tight core yes, equality no and yes", tuple(map(sum, zip(*cases))))
    print("native six-vertex case", check(6, 3))
