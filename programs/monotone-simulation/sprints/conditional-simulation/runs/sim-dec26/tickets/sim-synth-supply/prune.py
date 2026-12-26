"""Finite local checks for prune.md. No ordinary HC algorithm is used."""
from itertools import combinations, product
from math import comb, prod


def cuts():
    rows = 0
    for n in range(26):
        for true in range(n+1):
            for seen in range(true+1):
                for j in range(n+2):
                    hi, lo = seen >= j, n-true >= n-j+1
                    assert not (hi and lo)
                    if hi or lo:
                        assert hi == (true >= j)
                    rows += 1
    return rows


def payment():
    cases = 0
    for w, k in ((2, 4), (3, 3)):
        # The missing graph has a cover in the first w vertices.
        edges = [(i, j) for i in range(w) for j in range(i+1, k+w)]
        for flags in range(1 << len(edges)):
            missing = {e for i, e in enumerate(edges) if flags >> i & 1}
            paid = set()
            for i in range(w):
                paid.update(sorted(e for e in missing if i in e)[:w+1])
            assert len(paid) <= w*(w+1)
            free = sorted(missing-paid)
            for sub in range(1 << len(free)):
                seen = paid | {e for i, e in enumerate(free) if sub >> i & 1}
                kept = {i for i in range(k+w) if sum(i in e for e in seen) <= w}
                exact = {i for i in range(k+w) if sum(i in e for e in missing) <= w}
                assert kept == exact and set(range(w, k+w)) <= kept
                assert all(not set(e) <= kept for e in missing-seen)
                cases += 1
    return cases


def internal():
    # Consolidate internal degrees into missing links to the planted clique.
    checks = 0
    for s in range(2, 6):
        ell = s*s
        edges = list(combinations(range(s), 2))
        for flags in range(1 << len(edges)):
            hidden = [e for i, e in enumerate(edges) if flags >> i & 1]
            d = [sum(x in e for e in hidden) for x in range(s)]
            for z in range(s):
                a = [max(0, s-x-z) for x in d]
                before, after = len(hidden)+sum(a), sum(a)+sum(d)
                assert after-before == len(hidden) and after <= s*s
                old = prod(comb(ell, x) for x in a)
                new = prod(comb(ell, x+y) for x, y in zip(a, d))
                assert old*(ell-s)**sum(d) <= new*s**sum(d)
                checks += 1
    return checks


def matching():
    # All guesses on six names and all unordered matchings of size two.
    edges = [set(e) for e in combinations(range(6), 2)]
    pairs = [(i, j) for i, j in combinations(range(len(edges)), 2)
             if not edges[i] & edges[j]]
    hits = 0
    for mask in range(1 << len(edges)):
        cover = set()
        for i, e in enumerate(edges):
            if mask >> i & 1 and not cover & e:
                cover.update(e)
        for i, j in pairs:
            if mask >> i & 1 and mask >> j & 1:
                assert (cover & edges[i]) and (cover & edges[j])
                hits += 1
    assert hits == len(pairs) * 2**(len(edges)-2)
    return hits


def bins():
    # Every planted role has a distinct missing degree in the retained set.
    checks = 0
    for q in range(40, 401):
        y = q//2
        h, d = (y+1)//2, (y+1)//2+1
        degrees = [0, d-1, q-h, q-1]
        mids = [(x+y)//2 for x, y in zip(degrees, degrees[1:])]
        assert all(y-x >= q/5 for x, y in zip(degrees, degrees[1:]))
        for j, a in product(mids, degrees):
            for loss in range(min(a, q//16)+1):
                assert (a-loss > j) == (a > j)
                checks += 1
    return checks


if __name__ == "__main__":
    print("cuts, residuals, internal rows", cuts(), payment(), internal())
    print("guess contacts, class checks", matching(), bins())
