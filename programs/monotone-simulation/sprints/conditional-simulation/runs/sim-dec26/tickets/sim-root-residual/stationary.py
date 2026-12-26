"""Two caps and high and low marker guards at both possible gaps for r=3."""
from itertools import product
from math import comb, prod

r, s, l = 3, 2, 3
length = r+1
w = 2*length
m = 7 + 2*w + 6
al = m-l
small = 3
low = (13, 22)


def truth(x):
    return any(x & a == a for a in (*low, small))


def check(g):
    q = l+g
    aq = m+s-q
    high = tuple(((1 << (q-1))-1) * 8 + a for a in (1, 2))
    assert all(y < 128 and not truth(y) for y in high) and truth(high[0] | high[1])
    book = low + high
    # A two-bit list suffices in this example. The first bit names the
    # side and the second bit chooses one of two terminals there.
    def supplier(x, groups, filler, u, old):
        k = x.bit_count()
        pad = sum(groups)+filler
        total = u+k+pad
        assert total <= m+r
        win = truth(x)
        tiny = x & small == small
        if old == 0:
            z, addr, p0, p1 = 0, 0, win, win
        elif old == 1:
            z, addr, p0, p1 = x, m-2, False, win
        else:
            z, addr, p0, p1 = x & 31, al, tiny, win
        overflow = z.bit_count()+addr > m+s
        ideal = overflow or (z.bit_count()+addr >= m and truth(z))
        if total == m and win:
            assert p0 or p1 and ideal
        if total == m+r and not win:
            assert not (p0 or p1 and ideal)
        c = p0 or (p1 and overflow)
        d = q-r >= 2 and tiny
        e = total == m+r and u == aq+1 and not d
        short = k+pad > l or (k+pad >= l-1 and tiny)
        a = max(addr, c*min(u, m+s), c*al, e*aq)
        if not (u >= aq+2 or d):
            a = min(a, aq)
        if not (u >= al+2 or short):
            a = min(a, al)
        retained, extra = (x, pad) if c or e else (z, 0)
        b0, b1, j0, j1 = groups
        idx = 2*int(b1 > 0) + int(j1 > 0)
        # On required totals inconsistent all-repetition signs cannot
        # pass the low precondition. Any-repetition conflicts force G.
        low_ok = (u+k+filler+w >= m and b0 == length and max(j0, j1) == length)
        t = low_ok and x & low[int(j1 == length)] == low[int(j1 == length)]
        if t:
            assert b1 < length and min(j0, j1) < length and win
        guard = (u+k+filler >= m-w+r+1 or (b0*b1 > 0 or j0*j1 > 0) or
                 ((b0+b1 > 0 and j0+j1 > 0) and
                  (idx < 2 or truth(book[idx]) or x & ~book[idx] != 0)))
        if total == m and win:
            assert guard
        hi = total == m+r and not guard and u < al and k == q
        keep = (guard or u >= al) and (total > m or (total == m and not t))
        assert sum((hi, keep, t)) <= 1
        if t:
            return low[int(j1 == length)], 0, al, True
        if hi:
            return x, 0, aq, True
        if keep:
            return retained, extra, a, p1 or e
        return 0, 0, 0, False

    reduced = total = replayed = 0
    for groups in product(range(length+1), repeat=4):
        weight = prod(comb(length, i) for i in groups)
        for x, f, old in product(range(128), range(7), range(3)):
            win = truth(x)
            u = m-x.bit_count()-f-sum(groups)+r*(not win)
            z, pad, a, accept_one = supplier(x, groups, f, u, old)
            assert not z & ~x and pad <= f+sum(groups)
            score = z.bit_count()+pad+a
            assert win == (accept_one and (score > m+s or score >= m and truth(z)))
            reduced += 1
            total += weight*comb(6, f)
    assert total == 3*(1 << m)
    for p, old, idx in product((12, 13, 14), range(3), range(4)):
        code = tuple(length*int(j == idx//2 or j == 2+idx % 2) for j in range(4))
        word = book[idx]
        a = al if idx < 2 else aq
        f = p-l-w+(0 if idx < 2 else r-g)
        assert supplier(word, code, f, m-p, old) == (word, 0, a, True)
        assert supplier(word, (0,)*4, 0, a+1, old) == (word, 0, a, True)
        replayed += 1
    return reduced, total, replayed


if __name__ == "__main__":
    for gap in (1, 2):
        print("gap", gap, "count classes, weighted tests, replays", check(gap))
