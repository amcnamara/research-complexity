"""One-input law and exact product-posterior tests. Run with python3.13 -B."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
from runpy import run_path


parent = run_path(str(Path(__file__).with_name("j20-coins-explicit.py")))
power, answer = parent["power"], parent["answer"]


def reply(model, x, j):
    return answer(model.canonical(x), model.n, j+1)


def mass(model, x, mask, labels, tags):
    assert labels & ~mask == 0
    parity = reply(model,x,model.index(mask))
    agree = tags.bit_count() % 2 == parity
    t = mask.bit_count()
    w = ((labels ^ x) & mask).bit_count()
    return F((3 if agree else 1)*(2**2048-1)**(t-w),1 << (2*model.n+1+2048*t))


def generate(model, x, mask, labels, random_bits):
    # First transmission is by Bob. Only x, model and j enter Alice's step.
    j = model.index(mask)
    bit = reply(model,x,j)
    head = random_bits(model.n-1)
    final = (head.bit_count()+bit+(random_bits(2)==0))%2
    return mask, labels, (head<<1)|final


def exact_bias():
    # All posterior centers on eight raw bits at crossover 1/4.
    words = range(256)
    signs = [[(-1)**answer(x,8,j+1) for j in range(4)] for x in words]
    weights = [[3**(8-(x^w).bit_count()) for x in words] for w in words]
    checks = 0
    for subset in range(1,16):
        d = subset.bit_length()
        vals = []
        for u in range(16):
            v = 0
            for j in range(4):
                if subset>>j&1:
                    v ^= power(u,j+1,4)
            vals.append(v)
        assert max(Counter(vals).values()) <= d
        sq = [prod(row[j] for j in range(4) if subset>>j&1) for row in signs]
        for w in words:
            xbias = F(sum(s*p for s,p in zip(sq,weights[w])),4**8)
            # Conditional average over v first, retaining the center sign.
            cond = sum(F(3**(4-(u^(w&15)).bit_count()),4**4)
                       * F((-1)**((w>>4)&v).bit_count(),2**v.bit_count())
                       for u,v in enumerate(vals))
            assert xbias == cond
            assert xbias**3 <= d*(F(3,4)*(1+F(1,2)**3))**4
            checks += 1
    # Exponent zero leaks a raw coordinate even as the dimension grows.
    for w in words:
        assert abs(sum((-1)**answer(x,8,0)*p for x,p in zip(words,weights[w])))==4**8//2
    return checks


def aligned():
    # Two possible orderings. The minimum chooses a permutation after seeing x.
    words = range(256)
    swap = lambda x: (x>>4)+16*(x&15)
    signs = [[(-1)**answer(x,8,j+1) for j in range(4)] for x in words]
    cases = 0
    for w in words:
        post = [[0]*256 for _ in range(3)]
        for x in words:
            for tape in [0,1]:
                m = (x*x+(x>>3)+tape)%3
                post[m][x] += 3**(8-(x^w).bit_count())
        for row in post:
            pref = [sum(p*signs[min(x,swap(x))][j] for x,p in enumerate(row))
                    for j in range(4)]
            test = [prod(16+(1 if b>=0 else -1)*v for b,v in zip(pref,s))
                    for s in signs]
            assert all(test[min(x,swap(x))] <= test[x]+test[swap(x)] for x in words)
            cases += 1
    return cases


def toy():
    # A small auxiliary design from the parent, not a limiting size.
    m = parent["Projective"](3,2)
    for i in range(64):
        x = (167*i+1)%1024
        mask = (93*i+7)%1024
        labels = x & mask
        a,b = [mass(m,x,mask,labels,t) for t in range(2)]
        assert max(a,b)==3*min(a,b)
        expect = int(a<b)
        for coin in range(4):
            _,_,tags = generate(m,x,mask,labels,lambda t: 3 if t==9 else coin)
            assert tags.bit_count()%2 == expect^(coin==0)
    return 256


if __name__ == "__main__":
    print("posterior products",exact_bias(),"aligned tests",aligned(),"tag samples",toy())
