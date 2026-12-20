"""Exact omission price bounds and numerical checks at fixed membership chains."""
from fractions import Fraction as F
from itertools import product
from math import lcm, log1p, log
from random import Random


def kl(x, y):
    # Use log1p for very small changes, then convert to bits.
    return (float(x)*log1p(float((x-y)/y)) +
            float(1-x)*log1p(float((y-x)/(1-y))))/log(2)


def levels(L):
    t = F(1, 2**(6*(L+1)))
    data = []
    for i in range(1,L+1):
        d, h = F(1, 2**(2*(L+1)+i)), F(1, 2**(3*i))
        assert d**3 == t*h and 4*d <= h <= F(1,8) and d <= F(1,32)
        data.append((d,h,(1+d)/(1-h)))
    return t, data


def omission():
    count = 0
    for L in range(1, 49):
        t, data = levels(L)
        B = L.bit_length()+1
        c = lcm(*(m.denominator for _,_,m in data)) * 200*B/data[-1][0]
        assert c.denominator == 1 and (4*c/t).denominator == 1
        prefix = F(0)
        for i,(d,h,m) in enumerate(data, 1):
            count += 1
            assert (m*c).denominator == 1 and m*(1-h-2*d) < 1
            assert (2*d)**2 * F(3,2) / (h*(1-h-2*d)) <= 8*t/d
            prefix += 8*t/d
            assert prefix*d/2 <= 8*t
            s = d/4
            lower = 1 - (1+2*B/c)/(m*(1-s))
            assert lower >= h+d/2
            p, v = h+d/2, h+s*d/(2*(1+s))
            assert d/16 * (p-v)**2 / (2*p*F(7,10)) >= t/256
            if L <= 10:
                assert d/16 * kl(p,v) > float(t/256)
                assert max(kl(h,h+2*d),kl(h+2*d,h)) <= 8*t/d
    print("Exact level bounds", count)


def menu():
    rng = Random(314159)
    hist = [0]*10
    for L in range(1, 10):
        t, data = levels(L)
        for _ in range(400):
            chosen = rng.randrange(L)
            width = data[chosen][0]
            a = rng.randrange(21)*width/16
            g = 1-rng.randrange(21)*width/16
            mixed = [rng.randrange(11) for _ in data]
            mixed[chosen] += rng.choice([1, 10**6])
            weights = [g*v/sum(mixed) for v in mixed]
            prices = [4-2*a + sum(m*(1-h - (2*d if i < j else 0))*p
                                   for i,((d,h,m),p) in enumerate(zip(data, weights)))
                      for j in range(L+1)]
            j = next(j for j,v in enumerate(prices) if v <= 5)
            hist[j] += 1
            if j:
                assert a+1-g < data[j-1][0]
                assert (a+1-g)*sum(8*t/d for d,_,_ in data[:j])/2 <= 8*t
    assert min(hist)
    print("Mixed prefix counts", hist)


def latent():
    count = 0
    for L in range(1, 12):
        t, data = levels(L)
        for j,(d,h,m) in enumerate(data):
            for a in (F(0), d/1000):
                # Exact transitions for the degraded binary observation chain.
                rows = {}
                for s in (0, 1):
                    for v,w in product(range(2),repeat=2):
                        b = 0 if j+1 == L else d/8
                        strong = (1-b)*(a if s else 1)
                        weak = (1-d/4)/(1-b)
                        if j+1 == L:
                            # Terminal strong symbol is the nonrequest indicator.
                            strong = F(1-s)
                            weak = (1-d/4)*(a if s else 1)
                        amount = (strong if w else 1-strong)
                        vprob = weak if j+1 == L else w*weak
                        amount *= vprob if v else 1-vprob
                        rows[s,v,w] = amount/2
                assert sum(rows.values()) == 1
                for s in (0,1):
                    assert sum(rows[s,1,w] for w in (0,1))*2 == (1-d/4)*(a if s else 1)
                if not a:
                    assert rows[1,0,1] == 0 and rows[0,0,1] >= d/16
                count += 1
    print("Latent tables (terminal observation recoded as nonrequest)", count)


if __name__ == '__main__':
    omission()
    menu()
    latent()
