"""Finite replay of (1) and (2). The two listed terminals need one code bit.
Only counts in the repetition groups and on the unused filler are relevant.
"""
from itertools import product

r, s, l = 2, 1, 3
w = r + 1
m = 7 + 2*w + 6
cap = m-l
V = (0b0000111, 0b0001011)
small = 0b0010001
F = (1 << 7)-1


def truth(x):
    return any(x & v == v for v in (*V, small))


def gates(x, a, b, filler, u, variant):
    # x denotes the restriction to F, the remaining input is three counts.
    wt = x.bit_count()
    total = wt + a+b+filler+u
    win = truth(x)
    if variant == 0:
        # Forced accepting heads.
        z, addr, p0, p1 = 0, 0, win, win
    elif variant == 1:
        # Oversized address interfering with the replay if not capped.
        z, addr, p0, p1 = x, m-2, False, win
    else:
        # A deletion with a different address and only the smaller
        # witness forced, including true inputs with nonminimal words.
        z, addr, p0, p1 = x & 15, cap, (x & small == small), win
    old_clip = z.bit_count()+addr > m+s
    old_ideal = old_clip or (z.bit_count()+addr >= m and truth(z))
    if total == m and win:
        assert p0 or p1 and old_ideal
    if total == m+r and not win:
        assert not (p0 or p1 and old_ideal)
    force = p0 or p1 and old_clip
    in_pool = not x & 1
    short = wt+a+b+filler > l or (wt+a+b+filler >= l-1 and x & small == small)
    guard = u >= cap+2 or (not in_pool and short)
    extra = total == m+r and in_pool and wt+a+b+filler == l+s and u == cap+1
    # Only the two required totals and lower replay are evaluated here.
    assert total <= m+r
    A = max(addr, min(u, m+s)*force, cap*(force or extra))
    Z = x if force or extra else z
    pad = a+b+filler if force or extra else 0
    A = A if guard else min(A, cap)
    one = p1 or extra
    low = (max(a, b) == w and wt+filler+u+w >= m and
           any(count == w and x & v == v for count, v in zip((a, b), V)))
    if low:
        assert min(a, b) < w and win
    high = total == m+r and in_pool and u < cap and wt == l+s
    old = (not in_pool or u >= cap) and (total > m or (total == m and not low))
    assert sum((low, high, old)) <= 1
    if low:
        return V[int(b == w)], 0, cap, True
    if high:
        return x, 0, cap, True
    if old:
        return Z, pad, A, one
    return 0, 0, 0, False


def test():
    counts = [0, 0]
    actual = traces = 0
    from math import comb
    for i, x, a, b, f in product(range(3), range(128), range(w+1), range(w+1), range(7)):
        win = truth(x)
        u = m-x.bit_count()-a-b-f+(0 if win else r)
        v, pad, addr, live = gates(x, a, b, f, u, i)
        assert not v & ~x and pad <= a+b+f
        score = v.bit_count()+pad+addr
        assert (live and (score > m+s or score >= m and truth(v))) == win
        counts[win] += 1
        actual += comb(w, a)*comb(w, b)*comb(6, f)
    for i, p in product(range(3), (7, 8)):
        for j, v in enumerate(V):
            assert gates(v, w*(1-j), w*j, p-l-w, m-p, i) == (v, 0, cap, True)
            assert gates(v, 0, 0, 0, cap, i) == (v, 0, cap, True)
            for _ in range(2*(r+1)):
                assert gates(v, 0, 0, 0, cap+1, i) == (v, 0, cap, True)
            traces += 1
        for j in range(0, 128, 2):
            if j.bit_count() != l+s:
                continue
            assert gates(j, 0, 0, p-l+1, m-p, i) == (j, 0, cap, True)
            for _ in range(2*(r+1)):
                assert gates(j, 0, 0, 0, cap+1, i) == (j, 0, cap, True)
            traces += 1
    assert actual == 3 * (1 << m)
    print("false and true count cases, weighted tests, root replays", counts, actual, traces)


if __name__ == "__main__":
    test()
