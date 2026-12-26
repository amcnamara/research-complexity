"""Check complete unions, the weighted comparison and capacity at odd/even graph orders."""
from itertools import product
from math import comb


def address(j, L, W, u, y):
    c = (j+1)*L
    return min(u, c-1) if y else c+min(u, W-1-c)


def unions():
    cases = excluded = 0
    for d, L in product(range(1, 5), (1, 3, 6)):
        W = (d+1)*L
        q = 4
        words = {}
        for i, j in product(range(q), range(d)):
            keys = {(e, y) for e in (i, q+W+i) for y in (0, 1)}
            for u, y in product(range(W+1), (0, 1)):
                keys.add((q+address(j, L, W, u, y), y))
            assert len(keys) == W+4
            words[i, j] = keys
        for mask in range(1, 2**(d*q)):
            used = [ij for index, ij in enumerate(words) if mask >> index & 1]
            keys = sorted(set.union(*(words[ij] for ij in used)))
            blocks = len({i for i, _ in used})
            offsets = [j for _, j in used]
            span = max(offsets)-min(offsets)
            count = 1+sum(a[1] > b[1] for a, b in zip(keys, keys[1:]))
            assert count == 2*blocks+span*L
            if count < L:
                assert count == 2*len(used)
                excluded += len(used) > 1
            cases += 1
    return cases, excluded


def segments():
    cases = 0
    for d, L in ((2, 5), (3, 3), (4, 8)):
        n, length = 12, 5
        W = (d+1)*L
        q = n//d+1
        words = []
        for w in range(n):
            r = w//length
            i, j = divmod(w, d)
            start = r*(2*q+W)
            keys = {(start+e, y) for e in (i, q+W+i) for y in (0, 1)}
            for u, y in product(range(W+1), (0, 1)):
                keys.add((start+q+address(j, L, W, u, y), y))
            words.append(keys)
        for mask in range(1, 2**n):
            used = [w for w in range(n) if mask >> w & 1]
            keys = sorted(set.union(*(words[w] for w in used)))
            count = 1+sum(a[1] > b[1] for a, b in zip(keys, keys[1:]))
            total = 0
            for r in {w//length for w in used}:
                row = [w for w in used if w//length == r]
                js = [w % d for w in row]
                total += 2*len({w//d for w in row})+(max(js)-min(js))*L
            assert count == total
            assert count >= L or count == 2*len(used)
            cases += 1
    return cases


def gates():
    n, d, L, T = 10, 3, 1, 8
    W, q = (d+1)*L, n//d+1
    rows = inside = unguarded = 0
    for x in range(1 << n):
        w = x.bit_count()
        z = (x & 63).bit_count()
        u = (x & 15).bit_count()
        F = w+z
        y = int(bool(x & 256) or x & 192 == 192)
        if F == T:
            for k in range(n):
                pin = F - (1+(k < 6))*((x >> k) & 1) >= T
                assert pin != bool(x >> k & 1)
                inside += 1
        i, j = divmod(w, d)
        mid = q+address(j, L, W, u, y)
        a = i if F < T else mid if F == T else q+W+i
        for b, fake in product(range(2*(2*q+W)+1), (0, 1)):
            low = 2*i+y >= b
            center = (2*mid+y >= b) if F == T else fake
            high = 2*(q+W+i)+y >= b
            weak = low or F >= T and center or F > T and high
            unguarded += weak != (2*a+y >= b)
            hit = low or (F >= T and high and (center or F > T))
            assert hit == (2*a+y >= b)
            rows += 1
    assert unguarded > 0
    return rows, inside, unguarded


def capacity():
    cases = 0
    for v in range(14, 301):
        B = (v+1)//2
        H = (comb(v-B, 2)-1)//8
        n = 8*v*v
        Q = comb(v, 2)
        assert 8*H+1 <= comb(v-B, 2)
        assert n//2+2*H <= 2*n//3
        for d in (1, 2, 3, 4, 7, 16):
            L = H//(d*(d+1))
            if not L:
                continue
            W = (d+1)*L
            for z, y in product((H-1, H, 2*H, 3*H, 3*H+1), (0, 1)):
                e = 4*H+1-z-y
                assert 0 <= e <= 4*H and 0 <= z <= 4*H
                assert comb(B, 2)-1+y+z+e == comb(B, 2)+4*H <= Q
                if H <= z <= 3*H:
                    # Both endpoints suffice for every count in [0,W].
                    for u in (0, W):
                        assert 0 <= z-u <= 4*H-W
                cases += 1
    return cases


if __name__ == "__main__":
    print("unions, nontrivial small unions", unions())
    print("segmented unions", segments())
    print("comparisons, complement checks, unguarded errors", gates())
    print("capacity rows", capacity())
