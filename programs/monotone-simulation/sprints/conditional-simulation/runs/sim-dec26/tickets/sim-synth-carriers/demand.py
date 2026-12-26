"""Finite incidence, guard and message-space checks. Python standard library."""
from itertools import combinations, product
from math import comb


def forests():
    # Test every labelled star forest, including empty, against all two-edge prices.
    v = 6
    edges = list(combinations(range(v), 2))
    match = [set((e, f)) for e, f in combinations(edges, 2)
             if set(e).isdisjoint(f)]
    ksets = [set(combinations(s, 2)) for s in combinations(range(v), v // 2)]
    n = len(edges)
    load = comb(v - 2, 2)
    records = seen = masks = 0
    for size in range(v):
        for row in combinations(edges, size):
            deg = [sum(x in e for e in row) for x in range(v)]
            if any(min(deg[x], deg[y]) > 1 for x, y in row):
                continue
            F = set(row)
            K = next(K for K in ksets if K.isdisjoint(F))
            assert len(K) <= n//3 and n-len(F) >= 2*n//3
            assert sum(len(F & m) for m in match) == load * size
            for m in match:
                retained = F & m
                for flags in product([False, True], repeat=len(m)):
                    mask = set(e for e, d in zip(sorted(m), flags) if d)
                    accepted = not (F & mask)
                    if accepted:
                        assert retained <= F-mask
                    if retained and m == mask:
                        assert not accepted
                        masks += 1
                    records += 1
            seen += 1
    print("labelled forests, price/mask tests, vetoed full masks", seen, records, masks)


def messages():
    # Exactly count failures to realize every two-bit message on four free
    # positions. Account for all four offsets from fixed columns.
    bad = total = 0
    for col in product(range(4), repeat=4):
        for offset in range(4):
            words = {offset}
            for value in col:
                words |= {x ^ value for x in words}
            bad += len(words) < 4
            total += 1
    assert bad * 2**4 <= (2**2 - 1) * total
    print("deficient, total translated column lists", bad, total)


def finite():
    # gamma = 1/4. Compute R=floor(N^(3/4)/16) exactly.
    ok = fail = 0
    for k in range(16, 105):
        for v in [2**k, 2**k + 1]:
            n = comb(v, 2)
            lo, hi = 0, n
            while hi > lo + 1:
                r = (lo + hi) // 2
                if (16*r)**4 <= n**3:
                    lo = r
                else:
                    hi = r
            r = lo
            t = r * n.bit_length()
            d = 2*(v//128)
            reserve = d*v//2
            free = d*(v//2)//2 - r
            assert comb((v+1)//2, 2)+reserve <= n//3
            assert n-r-reserve >= 2*n//3
            if v + 2*t < free and r >= v:
                ok += 1
            else:
                fail += 1
    assert ok and fail
    print("even/odd orders inside, outside explicit union margin", ok, fail)


if __name__ == "__main__":
    forests()
    messages()
    finite()
