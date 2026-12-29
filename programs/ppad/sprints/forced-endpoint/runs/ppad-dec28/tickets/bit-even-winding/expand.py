"""Expand both rounded formulas as raw binomial products and check the margin."""
from functools import cache
from math import comb


@cache
def J(v):
    return 0 if v == 0 else 4*J((v+1)//4) + v % 2


def plain(m, b, f, w, old=False):
    u = J(w+m) if old else 2*J((w+m)//2)
    c = (b+u)//m % 2
    i, j, a = b//m % 2, f//m % 2, w//m % 2
    x, y, t = b//(2*m), f//(2*m), w//(2*m) % 2
    return (1+x+t+a*(x+y)+(1+c)*(j+a+(i+j)*a+x+y+t)) % 2


def select(m, b, f, w):
    if w % 2:
        return 1-plain(m, f, b, 8*m-1-w)
    return plain(m, b, f, w)


def rounded(m):
    for x in range(3*m):
        for y in range(min(2*x+2, 3*m-x)):
            for r in range((x+y)//3, x+1):
                yield x, y, 4*m+r, 1
                yield y, x, 4*m-1-r, 0


def raw(q):
    # z = D-1, the two positive counts are F+z+1 and B-z.
    for z in range(-3*q, 3*q):
        for B in range(max(z, 0), 3*q):
            for F in range(max(-z-1, 0), min(3*q, 3*max(z, -1-z)+2)-B):
                yield B, F, 4*q+z, int(z >= 0)


ONE = {(0, 0, 0)}


def mul(*polys):
    p = ONE
    for a in polys:
        nxt = set()
        for i, j, k in p:
            for x, y, z in a:
                nxt ^= {(i | x, j | y, k | z)}
        p = nxt
    return p


def carry(m):
    # Digit at 2p is C_(2p)(w+m+2*(p-1)/3), for p a power of four.
    parts = {0: ONE}
    p = 1
    while 2*p <= m:
        k, shift = 2*p, m+2*((p-1)//3)
        factor = {(0, 0, j) for j in range(k+1) if comb(shift, k-j) % 2}
        for i, terms in list(parts.items()):
            if i+k <= m:
                parts[i+k] = mul(terms, factor)
        p *= 4
    ans = set()
    for i, terms in parts.items():
        ans ^= mul({(m-i, 0, 0)}, terms)
    assert all(l % 2 == 0 and i+j+l <= m for i, j, l in ans)
    return ans


@cache
def blocks(m):
    i, j, a = {(m,0,0)}, {(0,m,0)}, {(0,0,m)}
    x, y, t = {(2*m,0,0)}, {(0,2*m,0)}, {(0,0,2*m)}
    p = ONE ^ x ^ t ^ mul(a, x ^ y) ^ mul(ONE ^ carry(m), j ^ a ^ mul(i ^ j, a) ^ x ^ y ^ t)
    assert max(map(sum, p)) <= 3*m
    other = ONE.copy()
    for b, f, l in p:
        # Binomial bit on 8m-1-w checks that all selected bits are zero.
        other ^= {(f, b, r) for r in range(l+1) if r & l == r}
    sel = {(0, 0, 1)}
    return p ^ mul(sel, p ^ other)


def expansion(q, h):
    assert 2 <= h < q and q & (q-1) == h & (h-1) == 0
    p = {(h*i, h*j, h*l) for i, j, l in blocks(q//h)}
    assert all(l % h == 0 for _, _, l in p)
    assert max(map(sum, p)) == 3*q+h
    return p


@cache
def C(x, i):
    return comb(x, i) % 2


def direct(p, B, F, W):
    return sum(C(B, i)*C(F, j)*C(W, l) for i, j, l in p) % 2


def main():
    assert __debug__
    count = extra = 0
    for m in (2, 4, 8, 16, 32, 64):
        for b, f, w, ans in rounded(m):
            count += 1
            r = max(w-4*m, 4*m-1-w)
            extra += b+f == 3*r+2
            assert select(m, b, f, w) == ans
        assert plain(m, 2*m-1, m, 5*m-1, old=True) == 0
        assert select(m, 2*m-1, m, 5*m-1) == 1
    print(count, "rounded rows including", extra, "at the relaxed endpoint")
    total = supplied = tests = checked = equal = 0
    for n in range(2, 7):
        q = 2**n
        formulas = {h: expansion(q,h) for h in (2**j for j in range(1,n))}
        print(q, "scale and product count", {h:len(p) for h,p in formulas.items()})
        for B, F, W, ans in raw(q):
            assert min(F+W-4*q+1, B, B+4*q-W, F) >= 0 and B+F < 3*q
            assert 3*abs(2*(W-4*q)+1) >= 2*(B+F)+1
            total += 1
            supplied += F > 0
            equal += 3*abs(2*(W-4*q)+1) == 2*(B+F)+1
            for h, p in formulas.items():
                tests += 1
                assert select(q//h,B//h,F//h,W//h) == ans
                if q <= 16:
                    assert direct(p, B, F, W) == ans
                    checked += 1
    print(total, "profiles,", supplied, "allow the specified supply,", equal, "equalities")
    print(tests, "scale tests,", checked, "fully expanded evaluations")


if __name__ == "__main__":
    main()
