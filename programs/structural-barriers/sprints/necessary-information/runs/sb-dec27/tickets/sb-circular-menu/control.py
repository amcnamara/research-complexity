"""Rational threshold checks, parity timing, exhaustive short paths, full finite cap."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, log


def log_bounds(x):
    """Bound ln(x) by a positive atanh series with a geometric remainder."""
    assert 1 <= x <= 3
    y = (x - 1) / (x + 1)
    a = 2 * sum(y**i / i for i in range(1, 61, 2))
    return a, a + 2 * y**61 / (61 * (1 - y*y))


def exponent(k, x, goal):
    """Certified sign of F(k,x) - goal."""
    k, x, goal = map(F, (k, x, goal))
    u, v = (k + x)/2, (k - x)/2
    l, h = log_bounds(4*u/k)
    m, n = log_bounds(4*v/k)
    b, d = log_bounds(F(3))
    if u*l + v*m > (u+goal)*d:
        return 1
    assert u*h + v*n < (u+goal)*b
    return -1


def thresholds():
    for a, x, sign in [
        ("8.199", "1.35044", -1), ("8.200", "1.35055", 1),
        ("8.1993075486", "1.35045038744", -1),
        ("8.1993075488", "1.35045038744", 1),
    ]:
        assert exponent(a, x, "0.5") == sign
        assert exponent(a, F("1.5") - F(x), 1) == sign
    assert exponent(1, "0.1", "0.09") < 0
    assert exponent(1, 0, "0.1309") > 0
    assert exponent("8.199", "1.35", "0.5") > 0
    print("certified a/2 in (4.0996537743,4.0996537744)")
    a, x = 8.1993075487, 1.35045038744
    y = 1.5-x
    def lam(v):
        return log(3*(a-v)/(a+v), 3)/2
    def slope(v):
        return log(4*(1-(v/a)**2)/3, 3)/2
    d = slope(x)*lam(y) + slope(y)*lam(x)
    print("approximate K/2 coefficients", a/2, -(lam(x)+lam(y))/(4*d),
          lam(y)*(1-lam(x))/(2*d))


def risk(p):
    return min(p, 1-p)


def parity():
    trials = 0
    for p, q, w in product([F(i, 16) for i in range(17)], repeat=3):
        a, b = (1-p)*(1-q), p*q
        c, d = (1-p)*q, p*(1-q)
        z = w*(a+b) + (1-w)*(c+d)
        late = min(a,b) + min(c,d)
        assert late == min(risk(p), risk(q))
        if z:
            conditional = (w*min(a,b) + (1-w)*min(c,d))/z
            assert conditional >= risk(w)*late
            trials += 1
    print("positive parity cells", trials)
    for v in (2, 5, 10):
        p, r = F(1, 1+3**(2*v)), F(1, 1+3**v)
        z = (1-r)*((1-p)**2+p**2) + r*2*p*(1-p)
        conditional = ((1-r)*p**2 + r*p*(1-p))/z
        assert r*p <= conditional <= 4*r*p
        print("weak pair, third gap", 2*v, v, "conditioned / late", conditional/p)


def timing():
    # Two independent top paths with two unknown consecutive differences each.
    # Optimize over the two possible placements of one extra sample.
    def noise(x, y):
        return 3 if x == y else 1
    def cost(votes, parity, choice):
        total = 0
        for last in (0, 1):
            weight = Counter()
            for x in product((0, 1), repeat=4):
                if (x[0]^x[1], x[2]^x[3]) != parity:
                    continue
                m = noise(x[2*choice], last)
                for i in range(4):
                    m *= noise(x[i], votes[i])
                for i in range(2):
                    weight[i,x[2*i]] += m
            total += sum(min(weight[i,0], weight[i,1]) for i in range(2))
        return total
    early = late = 0
    for votes in product((0,1), repeat=4):
        costs = [[cost(votes, ps, c) for c in (0,1)]
                 for ps in product((0,1), repeat=2)]
        early += sum(min(row) for row in costs)
        late += min(map(sum, zip(*costs)))
    scale = 16 * 2 * 4**5
    assert F(early,scale) == F(89,512) < F(late,scale) == F(13,64)
    print("closure before / after choice", F(early,scale), F(late,scale))


def bit(x, i):
    return (x >> i) & 1


def disp(x):
    return bit(x,0) ^ bit(x,2)


def labels(x):
    return x | ((bit(x,0) ^ bit(x,1)) << 4)


def short_paths():
    # A path has two crossings and a single interior rung.
    truths = [x for x in range(16) if x.bit_count() % 2 == 0]
    sizes = (2,2,2,2,1)
    laws = [Counter(), Counter()]
    witness = {}
    checked = 0
    for obs in product(*(range(k+1) for k in sizes)):
        score = {x: sum(k-s if bit(labels(x),i) else s
                        for i,(k,s) in enumerate(zip(sizes,obs))) for x in truths}
        fit = min(truths, key=score.get)
        gap = min(score[x] for x in truths if disp(x^fit)) - score[fit]
        for x in truths:
            checked += 1
            delta = x^fit
            signs = [(2*s-k)*(2*bit(labels(x),i)-1)
                     for i,(k,s) in enumerate(zip(sizes,obs))]
            moves = {}
            for i,j in combinations(range(4),2):
                move = labels((1<<i)|(1<<j))
                moves[i,j] = sum(v for r,v in enumerate(signs) if bit(move,r))
            assert min(moves.values()) <= gap
            if disp(delta):
                assert min(s for (i,j),s in moves.items() if (i-j)%2) <= -gap
                witness.setdefault((disp(x),gap), (x,obs,fit))
            m = 3**(9-score[x])
            for k,s in zip(sizes,obs):
                m *= comb(k,s)
            laws[disp(x)][delta,gap] += m
    assert checked == 1296
    print("checked path fits", checked)
    for b in range(2):
        if (b,4) in witness and (b,0) in witness:
            print("miss at gaps 4 and 0", witness[b,4], witness[b,0])
            break
    else:
        raise AssertionError("missing simultaneous wrong moves")
    # Two independent paths conditional on a common true displacement.
    assert all(sum(law.values()) == 4*4**9 for law in laws)
    scale = 2*(4*4**9)**2
    losses = [Counter() for _ in range(4)]
    fresh = Counter()
    menus = [set() for _ in losses]
    for law in laws:
        for ((a,g),p),((b,h),q) in product(law.items(), repeat=2):
            odd = disp(a^b)
            buy = 3 if odd else int(g<=3) + 2*int(h<=3)
            for j,mask in enumerate((0, 3*odd, buy, 3 if g+h<=4 else buy)):
                menus[j].add(mask)
                fresh[j] += mask.bit_count()*p*q
                errors = (0 if mask&1 else a) | ((0 if mask&2 else b)<<4)
                for row in (0,1):
                    e = 0
                    for i in range(3):
                        e ^= bit(errors,2*i+row)
                        losses[j][row,i] += e*p*q
    risks = []
    for i,name in enumerate(("first", "odd", "single", "pair")):
        risks.append(F(max(losses[i].values()),scale))
        print(name, "lists", len(menus[i]), "mean paths", F(fresh[i],scale),
              "worst site", risks[-1])
    assert risks[-1] < risks[-2]


def finite():
    n, B, t, g, r = 10, 20, 27, 59, 5
    m, paths = 2*n*B, B//r
    def tail(k,u):
        return F(sum(comb(k,j)*3**j for j in range((k+u)//2+1)), 4**k)
    def A(u):
        return r*tail(2*t,u)+4*sum((r-d)*tail(2*t+d,u) for d in range(1,r))
    # Menu at most one whole ladder and up to three individual paths.
    menu = (1+n)*sum(comb(n*paths,j) for j in range(4))
    assert (menu-1).bit_length() == 17
    assert 89**2 <= m*m//20 < 90**2
    # 2^(m(1-H2(1/3)+1/20)) = 2^(m(1+2/3+1/20))/3^m
    power = 5*m+3*(m//20)
    assert 2**(3*52)*3**(3*m) <= 2**power < 2**(3*53)*3**(3*m)
    assert 2**52*comb(m,128) >= (m+1)*2**m
    base = m*t + n*((1+paths)*g + B-paths)
    cap = base + g*(2*B+3*2*r)
    print("menu bound",menu,"first",base,"cap",cap)
    assert (base,cap)==(13910,18040)
    charges = {
        "strong": (m+n*(1+paths))*tail(g,0),
        "whole": comb(n,2)*(paths*A(0))**2,
        "path": comb(n*paths,4)*A(3)**4,
        "local": A(0),
        "pair": paths*(paths-1)*A(-3)*A(0),
    }
    total = F(128,m)+sum(charges.values())
    assert total + F(m,2**20) < F(1,3)
    for label,x in list(charges.items()) + [("total",total)]:
        print(label,"at most", -((-x*10**9)//1),"in 10^9")


if __name__ == "__main__":
    thresholds()
    parity()
    timing()
    short_paths()
    finite()
