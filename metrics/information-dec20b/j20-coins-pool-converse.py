"""Exact controls for the public-pool comparison on the actual block lists."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, perm, prod

ZERO = (0, 0, 0)
B = 112


def plus(v, w):
    return tuple(x+y for x,y in zip(v,w))


def block_data(counts):
    # Store row probabilities as integers over denominator 12.
    rows = []
    for k, n in enumerate(counts,1):
        supports = list(combinations(range(4), k))
        assert n % len(supports) == 0
        rows.extend([tuple((12//k)*int(i in s) for i in range(3))
                     for s in supports] * (n//len(supports)))
    assert len(rows) == B

    @cache
    def power(v):
        return sum(prod(x**a for x,a in zip(row,v)) for row in rows)

    @cache
    def distinct(vs):
        if not vs:
            return 1
        v, rest = vs[0], vs[1:]
        # Sum over free first index, then subtract every possible collision.
        return power(v)*distinct(rest) - sum(
            distinct(tuple(sorted(rest[:j]+(plus(v,w),)+rest[j+1:])))
            for j,w in enumerate(rest))

    def moment(vs):
        active = tuple(sorted(v for v in vs if v != ZERO))
        return F(distinct(active), perm(B,len(active))*12**sum(map(sum,active)))

    return moment


LOW = block_data((4,0,108,0))
HIGH = block_data((0,48,0,64))


def slots(mask):
    return [i for i in range(3) if mask >> i & 1]


def projected(record_choices, letter, moment):
    # In each nonsingleton record, mark the plus-pool count of one letter by z.
    # Its plus pool is a subset of sites 0..2. All other variables are zero.
    terms = Counter({(ZERO,)*4: 1})
    for mask, a in record_choices:
        for i in slots(mask):
            extra = Counter()
            for v,c in terms.items():
                w = list(v)
                w[i] = plus(w[i], tuple(int(j == a) for j in range(3)))
                extra[tuple(w)] += c
            terms.update(extra)
    f = [F(0)]*10
    h = [[F(0)]*10 for _ in range(4)]
    for v,c in terms.items():
        k = sum(map(sum,v))
        if k >= 10:
            continue
        f[k] += c*moment(v)
        # Insert the designated singleton position. Site 3 represents
        # any one of the 109 exchangeable sites outside the first three.
        for i in range(4):
            w = list(v)
            w[i] = plus(w[i], tuple(int(j == letter) for j in range(3)))
            h[i][k] += c*moment(w)
    return f,h


def series(f, g):
    """Coefficients of g/f through degree nine."""
    assert f[0] == 1
    out = []
    for i,x in enumerate(g):
        out.append(x-sum(f[i-j]*u for j,u in enumerate(out)))
    return out


def check_blocks():
    pairs = count = surviving = 0
    for choices, a in [
        ([(1,0)]*4, 0),
        ([(3,0), (6,1), (5,2), (7,1)], 0),
        ([(3,1), (7,2), (1,1), (4,0), (2,2)], 2),
    ]:
        f0,h0 = projected(choices,a,LOW)
        f1,h1 = projected(choices,a,HIGH)
        assert f0[:4] == f1[:4]
        assert all(v[:3] == w[:3] for v,w in zip(h0,h1))
        for u in (F(0), F(1,3), F(1)):
            f = [(1-u)*x+u*y for x,y in zip(f0,f1)]
            d = [y-x for x,y in zip(f0,f1)]
            j = series(f,d)
            assert not any(j[:4])
            for k in range(9):
                assert d[k] == sum(f[k-i]*j[i] for i in range(k+1))
                count += 1

            def score(mask, outside):
                inserts = []
                for h in (h0,h1):
                    inserts.append([outside*h[3][k]+sum(h[i][k] for i in slots(mask))
                                    for k in range(10)])
                # Differentiate F*J = Delta in the singleton variable.
                v,w = inserts
                df = [(1-u)*x+u*y for x,y in zip(v,w)]
                rhs = [w[k]-v[k]-sum(df[k-i]*j[i] for i in range(k+1))
                       for k in range(10)]
                return series(f,rhs)

            for mask, outside in product(range(8), (0,1,54,109)):
                pos = score(mask, outside)
                neg = score(7-mask, B-3-outside)
                assert not any(pos[:3])
                surviving += int(pos[3] != 0)
                assert all(x+y == 0 for x,y in zip(pos,neg))
                pairs += 1
    assert surviving
    print("quotient identities, complement pairs, nonzero degree-four pairs",
          count,pairs,surviving)


@cache
def diff(l,h,t):
    return F(sum((-1)**(h-i)*comb(h,i)*comb(l,t-i)
                 for i in range(min(h,t)+1)), 2**l)


def tensor(l, A, terms):
    L = l+A
    weighted = total = F(0)
    for t in product(range(L+1), repeat=3):
        value = sum(c*prod(diff(l,j,k) for j,k in zip(a,t)) for a,c in terms.items())
        total += abs(value)
        weighted += value**2 * F(2**(3*L), prod(comb(L,i) for i in t))
    norm = F(0)
    for v in product(range(A+1), repeat=3):
        coeff = sum(c*prod(comb(A-j,k-j)*F(-1,2)**(k-j) for j,k in zip(a,v))
                    for a,c in terms.items() if all(j<=k for j,k in zip(a,v)))
        norm += coeff**2*prod(F(4**k,comb(L,k)) for k in v)
    assert total**2 <= weighted == norm


if __name__ == "__main__":
    check_blocks()
    for length in range(1,8):
        tensor(length, 3, {(1,1,2): 3, (3,1,0): -5, (0,2,3): 7})
        tensor(length, 2, {(0,0,0): 1, (1,0,1): -2, (2,2,2): 1})
    print("14 three-axis inflated binomial norm identities")
