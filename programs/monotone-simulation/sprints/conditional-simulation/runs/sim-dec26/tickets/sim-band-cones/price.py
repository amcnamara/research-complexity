"""Finite padding arithmetic and interpolation on small fixed compatibility tables."""
from itertools import combinations
from math import comb


def cases():
    total = 0
    for u in range(32, 352):
        b = (u+1)//2
        w_min = comb(b, 2)
        top = comb(u, 2)-(2*u+3-3*b)
        for s in range(1, u//10):
            k = b-s-1
            for slots in range(s, 3*s+1):
                w = u-1-slots
                a, r = divmod(w, k)
                missed = (k-r)*comb(a, 2)+r*comb(a+1, 2)
                assert missed == max(w-k, 2*w-3*k)
                assert comb(k+slots+1, 2) <= w_min+2*s*u
                assert comb(u, 2)-missed-3*slots >= top-10*s
                assert top-10*s >= w_min+2*s*u+slots
                total += 1
    return total


def check(u, host, s):
    # Compare every candidate clique directly against two endpoint graphs
    # for each interpretation of the flags, using incidence bit masks.
    b = (u+1)//2
    k = b-s-1
    vertices = range(u)
    l = len(host)
    anchor = l
    pad = list(range(l+1, u))
    rep = pad[:k]
    bits = {e: 1 << i for i, e in enumerate(combinations(vertices, 2))}
    big = small = 0
    for (x, y), key in bits.items():
        if y < l:
            if all(a != c for a, c in zip(host[x], host[y])):
                small |= key
                big |= key
        elif y > l:
            if x <= l or (y-x) % k:
                big |= key
            if (x <= l or x in rep) and y in rep:
                small |= key
    assert small & big == small
    witnesses = [sum(bits[pair] for pair in combinations(group, 2))
                 for group in combinations(vertices, b)]
    delta = big ^ small
    extra = [key for key in bits.values() if delta & key]
    cases = 0
    for mask in range(1 << l):
        live = [i for i in range(l) if mask >> i & 1]
        chosen = [[host[i] for i in p] for p in combinations(live, s)]
        truth = any(len({x for x, _ in p}) == len({y for _, y in p}) == s for p in chosen)
        graph = small | sum(bits[i, anchor] for i in live)
        for offset, bit in enumerate([0]+extra):
            graph |= bit
            assert graph.bit_count() == small.bit_count()+len(live)+offset
            assert any(q & graph == q for q in witnesses) == truth
            cases += 1
        assert graph & big == big
    return cases


if __name__ == "__main__":
    print("padding bounds", cases())
    print("filled graphs", check(11, [(0,0), (0,1), (1,0), (1,1)], 2)
          + check(13, [(0,0), (0,1), (1,0), (1,2), (2,2)], 3))
