"""Checks for spread.md using exact signed sums and integer flows."""
from fractions import Fraction
from itertools import combinations, product
from collections import Counter


def polynomial(n,q,h):
    # The listed moduli are primes with q >= n*h.
    assert all(q%d for d in range(2,q)) and q>=n*h
    labels = []
    for x in product((0,1),repeat=n):
        labels.append([sum(b*a**i for i,b in enumerate(x))%q for a in range(q)])
    pairs = 0
    for v,w in combinations(labels,2):
        c = sum(i==j for i,j in zip(v,w))
        assert c<=n-1 and c*h <= q
        pairs += 1
    print("Evaluation labels and tested pairs", n,q,pairs)


def arc_test(w,b):
    return (2+sum((j+1)*w[j] for j in range(b))) if b else 1


def assembly(n):
    # For a small explicit test omit two digits at a time. Keep all
    # remaining digits as one symbol. A single flow arc then depends on
    # at most n-1 digits, as does a final symbol times any single bit.
    words = list(product((0,1),repeat=n))
    omissions = list(combinations(range(n),2))
    h = n//2
    q = 1<<n
    y = words[0]
    histories = {}
    for pair in omissions:
        for x in words:
            history = []
            state = 0
            for i,v in enumerate(x):
                history.append((i,state,v))
                if i not in pair:
                    state = (state + (v<<i))%q
            histories[pair,x] = state,history
    for x,z in combinations(words,2):
        assert h*sum(histories[pair,x][0]==histories[pair,z][0]
                     for pair in omissions)<=len(omissions)
    checked = 0
    # The alternating relation gives exactly the omitted path at y.
    # Then add positive mass on a neighbor to hit prescribed distances.
    for neighbor in [x for x in words if sum(x)==1]:
        for d in (0,1,2,3,4):
            signs = {x:(4-d)*(1 if sum(x)%2 else -1)+d*int(x==neighbor)
                     for x in words[1:]}
            assert sum(signs.values()) == 4
            assert sum(max(v,0) for v in signs.values()) >= h*(4-d)
            for pair in omissions:
                arcs = Counter()
                values = Counter()
                for x,c in signs.items():
                    label,path = histories[pair,x]
                    for edge in path:
                        arcs[edge] += c
                    for i,bit in enumerate(x):
                        values[i,label] += c*bit
                good = Counter()
                for x,c in ((y,4-d),(neighbor,d)):
                    for edge in histories[pair,x][1]:
                        good[edge] += c
                assert arcs == good
                for i,label in values:
                    assert values[i,label] == d*neighbor[i]*int(label==histories[pair,neighbor][0])
            for k in range(n+1):
                mass = [v*arc_test(x,k) for x,v in signs.items()]
                total = sum(mass)
                positive = sum(max(v,0) for v in mass)
                err = d*arc_test(words[-1],k)
                assert h*total <= positive+h*err
                assert -positive <= h*min(mass) and h*max(mass)<=positive+h*err
                checked += 1
    print("Assembly dimension and weighted tests",n,checked)


def powers(n,t):
    values = [Fraction(x,2**n) for x in range(2**n)]
    count = 0
    for r in range(t+1):
        for I in combinations(values,r):
            coeff = [Fraction(1)]
            for v in I:
                for _ in range(2):
                    coeff = [a-v*b for a,b in zip([0]+coeff,coeff+[0])]
            assert len(coeff)<=2*t+1
            for x in values:
                total = sum(a*x**j for j,a in enumerate(coeff))
                assert total>=0 and (total==0)==(x in I)
                count += 1
    print("Sparse support polynomials",count)


if __name__ == "__main__":
    for n,q,h in ((4,11,2),(6,19,3),(8,37,4)):
        polynomial(n,q,h)
        assembly(n)
    powers(4,3)
