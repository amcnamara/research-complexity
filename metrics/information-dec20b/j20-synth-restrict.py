"""Exact inclusion-weight and conditional prediction checks on finite masks."""
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def check(n,k,rng):
    # One free query, n other blocks, k of those free.
    p = F(2*k,n)
    q = 1-p
    masks = list(range(1<<n))
    actual = [u for u in masks if u.bit_count()==k]
    w = [p**u.bit_count()*q**(n-u.bit_count()) for u in masks]
    event = sum(a for u,a in enumerate(w) if u.bit_count()>=k)
    assert event >= F(1,6)
    # Visible weights conditioned on free set U and extra erasures V.
    extra = {u:[(v,w[v]*comb(n,k)/comb(v.bit_count(),k)/event)
                for v in masks if v&u==u] for u in actual}
    for arr in extra.values():
        assert sum(a for _,a in arr)==1
    for _ in range(12):
        terms = {t:rng.randrange(-9,10) for t in masks if t.bit_count()<=4}
        target = sum(terms.values())
        inv = [(t,c/q**t.bit_count()) for t,c in terms.items()]
        z = [sum(v for t,v in inv if not t&u) for u in masks]
        mean = sum(a*y for a,y in zip(w,z))
        assert mean==target
        mse = sum(a*(y-target)**2 for a,y in zip(w,z))
        coeff = {s:sum(c for t,c in terms.items() if t&s==s)
                 for s in masks if s}
        assert mse==sum((p/q)**s.bit_count()*c*c for s,c in coeff.items())
        estimates = [sum(a*z[v] for v,a in extra[u]) for u in actual]
        err = sum((v-target)**2 for v in estimates)/len(actual)
        assert err <= mse/event <= 6*p/q*sum(c*c for c in coeff.values())
    return len(actual)*12


def counter():
    count = 0
    for r in (4,6,8,10):
        for word in product((0,1),repeat=r):
            if sum(word)!=r//2:
                continue
            for i,j in product(range(r),repeat=2):
                if i==j:
                    continue
                x = -word[i]
                y = x+1-2*word[j]
                f = lambda t:t**4-(t+1)**4
                assert abs(f(x)-f(y))>=2
                count += 1
    return count


if __name__=='__main__':
    rng = Random(208)
    print(sum(check(n,k,rng) for n in range(4,9) for k in range(1,n//4+1)),
          'fixed-size pin tests')
    print(counter(),'paired conditional logits')
