"""Exact tests for the shared observation. Run with ordinary Python, no -O."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


# The rational log enclosure is adapted from sb-early-parity/control.py
# at d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4.
def logs(t):
    assert 1 <= t <= 3
    u = (t-1)/(t+1)
    low = 2*sum(u**j/j for j in range(1, 61, 2))
    return low, low + 2*u**61/(61*(1-u*u))


def sign(k, x, goal):
    """Bound F(k,x)-goal before division by ln 3."""
    k, x, goal = map(F, (k,x,goal))
    u, v = (k+x)/2, (k-x)/2
    a, b = logs(4*u/k)
    c, d = logs(4*v/k)
    e, f = logs(F(3))
    if u*a+v*c > (goal+u)*f:
        return 1
    assert u*b+v*d < (goal+u)*e
    return -1


def thresholds():
    for k, val in [("8.1993075486",-1), ("8.1993075488",1)]:
        assert sign(k, "1.35045038744", "0.5") == val
        assert sign(k, "0.14954961256", 1) == val
    assert sign("8.1993075486", "0.1495496125", 1) > 0
    assert sign("8.1993075488", "0.1495496126", 1) < 0
    for x, price in [("1.4", "4.1724557697"), ("1.5", "4.3184765087")]:
        k = 2*F(price)
        assert sign(k, x, "0.5") < 0 < sign(k + F(2,10**10), x, "0.5")
    gap = F("4.1724557697") - F("4.0996537743")
    assert gap-F(1,10**10) == F("0.0728019953")
    assert gap+F(1,10**10) == F("0.0728019955")
    assert F("4.09965") < F("4.0996537743") < F("4.0996537744") < F("4.09966")
    assert sign(1, 0, "0.1309") > 0 and F("0.1309")*F("8.19") > F("1.07")
    assert sign(1, "0.1", "0.09") < 0
    assert (4*(1-(F("1.5")/F("8.19"))**2)/3)**5 > 3
    print("price intervals width 10^-10, improvement in (0.0728019953, 0.0728019955)")


def fit(length, copies):
    """Include every horizontal truth and first reply, with both boundary rungs correct."""
    size = 2*length
    vectors = list(product((0,1), repeat=size))
    records = 0
    for replies in product((0,1), repeat=size*copies):
        counts = [sum(replies[copies*i:copies*(i+1)]) for i in range(size)]
        def cost(v):
            return sum(copies-c if a else c for a,c in zip(v,counts))
        scores = {v:cost(v) for v in vectors}
        for truth in vectors:
            feasible = [v for v in vectors if sum(v)%2 == sum(truth)%2]
            opt = min(feasible, key=scores.get)
            top = sum(opt[:length])%2
            gap = min(scores[v] for v in feasible if sum(v[:length])%2 != top)-scores[opt]
            z = [(2*c-copies)*(2*a-1) for c,a in zip(counts,truth)]
            all_pairs = [z[i]+z[j] for i,j in combinations(range(size),2)]
            assert min(all_pairs) <= gap and gap%2 == 0
            bad = [i for i in range(size) if opt[i] != truth[i]]
            if bad:
                assert len(bad)%2 == 0
                assert max(z[i]+z[j] for i,j in combinations(bad,2)) <= 0
            if top != sum(truth[:length])%2:
                assert min(z[i]+z[j] for i in bad for j in bad if i < length <= j) <= -gap
            records += 1
    return records


def repairs():
    # One crossing per block, three votes per edge, all truths zero.
    # The only feasible horizontal words are 00 and 11.
    def original(n):
        return int(n > 3), abs(6-2*n), F(comb(6,n)*3**(6-n), 4**6)
    blocks = [original(n) for n in range(7)]
    witnessed = 0
    actual = 0
    high = sum(p for w,g,p in blocks if w and g > 3)
    low = sum(p for w,g,p in blocks if w and g > 1)
    for (wa,ga,pa),(wb,gb,pb) in product(blocks, repeat=2):
        if wa != wb or min(ga,gb) <= 1:
            continue
        after = [wa and ga > 3, wb and gb > 3]
        if any(after):
            actual += pa*pb
        if sum(after) == 1:
            witnessed += pa*pb
    # Both five and six incorrect votes clear the high cutoff.
    assert high == F(19,4**6) and low-high == F(135,4**6)
    assert witnessed == 2*F(19*135,4**12)
    assert actual == 2*high*low-high**2 and actual == witnessed+high**2
    print("uncapped surviving error",actual,"only one left",witnessed)


def placement(n, shared):
    # Given the raw first answers, d_i is the latent disagreement of
    # their XOR with the exact XOR. The observed hint gives d_i xor f_i.
    pi, e = F(3,8), F(1,4)
    width = 2 if shared else 1
    mass = defaultdict(lambda:[0]*n)
    for d in product((0,1), repeat=n):
        for f in product((0,1), repeat=n//width):
            pr = pi**sum(d)*(1-pi)**(n-sum(d))*e**sum(f)*(1-e)**(len(f)-sum(f))
            signal = tuple(d[i]^f[i//width] for i in range(n))
            for i in range(n):
                mass[signal][i] += pr*d[i]
    best = sum(max(row) for row in mass.values())
    return F(1,4)-best/(4*n)


def finite():
    # 10 ladders of width 20 with strong votes at boundary rungs only.
    k, g = 28,63
    def tail(n,u):
        return F(sum(comb(n,j)*3**j for j in range((n+u)//2+1)), 4**n)
    def A(u):
        return comb(10,2)*tail(2*k,u)
    menu = 6*sum(comb(40,i) for i in range(3))
    assert menu == 4926 and (menu-1).bit_length() == 13
    assert 89**2 <= 400**2//20 < 90**2
    assert 2**(3*52)*3**1200 <= 2**(5*400+60) < 2**(3*53)*3**1200
    assert 2**52*comb(400,128) >= 401*2**400
    first = 380*k+60*g
    cap = first + (76+20)*g
    assert (first, cap) == (14420,20468)
    print("list upper bound",menu,"first",first,"maximum",cap)
    charges = {
        "strong":440*tail(g,0),
        "two whole pairs":comb(5,2)*(8*A(0))**2,
        "three blocks":comb(40,3)*A(2)**3,
        "local":A(0),
        "surviving":8*7*A(-4)*A(-2),
    }
    total = F(128,400)+sum(charges.values())
    assert total+F(400,2**20) < F(1,3)
    for label,v in list(charges.items()) + [("total",total)]:
        print(label,"at most", -((-v*10**9)//1),"in 10^9")


if __name__ == "__main__":
    thresholds()
    count = sum(fit(l,k) for l,k in [(1,1),(1,2),(1,3),(2,1),(2,2)])
    assert count == 4688
    print("block records",count)
    repairs()
    assert placement(2,False) == placement(2,True) == F(193,1024)
    assert (placement(4,False),placement(4,True)) == (F(111569,524288),F(27521,131072))
    for n in (2,4):
        print(n,"paths, independent",placement(n,False),"shared",placement(n,True))
    finite()
