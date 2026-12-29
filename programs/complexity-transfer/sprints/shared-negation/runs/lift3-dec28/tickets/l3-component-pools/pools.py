"""Adversarial finite check of the partition and one aggregate slot."""
from itertools import product, combinations
from functools import lru_cache


def subsets(n):
    i = n
    while i:
        yield i
        i = (i - 1) & n


def check(w, rows):
    s, c, b = zip(*rows)
    z = [min(a // w, d) for a, d in zip(s, c)]
    e = [int(f and a >= w*(d+1)) for a, d, f in rows]
    ns = range(len(rows))
    all_sets = [frozenset(t) for i in range(len(rows)+1)
                for t in combinations(ns, i)]
    roots = all_sets[:len(rows)+1]

    def compute(slots):
        @lru_cache(None)
        def union(I):
            return frozenset().union(*(a for i, a in enumerate(slots) if I >> i & 1))

        def cost(I, h):
            J = union(I)
            return min(sum(s[i] for i in J) // w,
                       sum(c[i] for i in J) + h*any(b[i] for i in J))

        @lru_cache(None)
        def table(I, h):
            if I == 0:
                return 0
            return min(cost(B, h) + table(I ^ B, h)
                       for B in subsets(I) if B & (I & -I))

        mask = (1 << len(slots))-1
        return union(mask), table(mask, 0), table(mask, 1)

    scores = []
    for slots in product(roots, repeat=3):
        J, a, d = compute(slots)
        assert a == sum(z[i] for i in J)
        assert int(any(e[i] for i in J)) <= d-a <= sum(e[i] for i in J)
        scores.append((a, d))
    assert max(t for _, t in scores) - max(a for a, _ in scores) >= int(any(e))
    for H in all_sets:
        base = min(sum(s[i] for i in H)//w, sum(c[i] for i in H))
        bank = []
        for R in roots:
            J, a, d = compute([H, R])
            assert a == base + sum(z[i] for i in J-H)
            assert d >= a + int(any(e[i] for i in J-H))
            if not any(b):
                assert d == a
            bank.append((a, d))
        if any(e[i] and all(z[j] <= z[i] for j in set(ns)-H)
               for i in set(ns)-H):
            assert max(d for _, d in bank) > max(a for a, _ in bank)


if __name__ == "__main__":
    count = 0
    for w in (2, 3, 5):
        cases = [(1, 0, 0), (w-1, 3, 0), (w, 0, 1), (w, 2, 1),
                 (2*w-1, 1, 0), (2*w, 1, 1), (2*w+1, 4, 0), (3*w, 2, 1)]
        for rows in product(cases, repeat=3):
            check(w, rows)
            count += 1
    print("component tables", count, "triples", count*64, "aggregate pairs", count*32)
