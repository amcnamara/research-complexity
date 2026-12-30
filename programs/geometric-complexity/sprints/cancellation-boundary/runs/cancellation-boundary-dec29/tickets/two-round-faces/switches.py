"""Check fixed switching wires and the zeros of a small quadratic face score."""

from itertools import permutations, product
from math import factorial
from random import Random


def route(perm):
    """Each list gives destination ports of an enabled layer, in input order.
    Fixed interstage wiring is incorporated in those destinations."""
    n = len(perm)
    if n == 2:
        return [list(perm)]
    inv = [0]*n
    for i,j in enumerate(perm):
        inv[j] = i
    # Alternate on the cycles of input-pair and output-pair edges.
    color = [None]*n
    for start in range(n):
        if color[start] is not None:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            i = stack.pop()
            for k in (i^1,inv[perm[i]^1]):
                if color[k] is None:
                    color[k] = 1-color[i]
                    stack.append(k)
                assert color[i] != color[k]
    m = n//2
    first = [c*m+i//2 for i,c in enumerate(color)]
    last = [None]*n
    half = [[None]*m for _ in range(2)]
    for i,j in enumerate(perm):
        c = color[i]
        half[c][i//2] = j//2
        last[c*m+j//2] = j
    middle = [a+[v+m for v in b] for a,b in zip(route(half[0]),route(half[1]),strict=True)]
    return [first]+middle+[last]


def wires(n):
    if n == 2:
        return [[{0,1},{0,1}]]
    m = n//2
    first = [{i//2,m+i//2} for i in range(n)]
    middle = [a+[{v+m for v in b} for b in a] for a in wires(m)]
    last = [{2*(i % m),2*(i % m)+1} for i in range(n)]
    return [first]+middle+[last]


def layers():
    count = 0
    rng = Random(5483)
    for a in range(1,9):
        n = 1 << a
        fixed = wires(n)
        assert len(fixed) == 2*a-1
        assert 2*a*n+sum(len(u) for layer in fixed for u in layer)+n-1 <= 6*a*n
        cases = permutations(range(n)) if a <= 3 else (rng.sample(range(n),n) for _ in range(40))
        for p in cases:
            trace = list(range(n))
            for layer,allowed in zip(route(p),fixed,strict=True):
                assert sorted(layer) == list(range(n))
                assert all(k in js for k,js in zip(layer,allowed,strict=True))
                trace = [layer[i] for i in trace]
            assert trace == list(p)
            count += 1
    assert count == sum(factorial(n) for n in (2,4,8))+200
    print(count,"fixed-network routes checked through 256 wires")


def enabled(d,x,y,z):
    return d*(x+y)+5*z-3*d*z-2*z*(x+y)


def proxy(d,x,y):
    return x-2*x*y+d*y+2*(1-d)*x


def penalty(w):
    # Two buckets, three blocks. The third leaves a bucket idle.
    f,g,h,x,y,z,b,c,p,q,u,v,s,t,r = w
    return (proxy(f+h,x,b)+proxy(g,y,b)+proxy(f+g,z,c)+h*c
            +enabled(f+h,b,p,u)+enabled(g,b,q,v)
            +enabled(g,c,p,s)+enabled(f+h,c,q,t)+enabled(f+g,p,q,r))


def face():
    n = 15
    # Recover the multiaffine polynomial from weights 0,1,2 and
    # test the penalty multiplier even on inconsistent control flags.
    def value(*args):
        return penalty(tuple(int(i in args) for i in range(n)))
    assert value() == 0
    linear = [value(i) for i in range(n)]
    pairs = [(i,j,value(i,j)-linear[i]-linear[j]) for i in range(n) for j in range(i)]
    pairs = [(i,j,a) for i,j,a in pairs if a]
    big = 1+sum(map(abs,linear))+sum(abs(a) for _,_,a in pairs)
    zeros = []
    for w in product(range(2),repeat=n):
        cost = sum(a*b for a,b in zip(linear,w))+sum(w[i]*w[j]*a for i,j,a in pairs)
        assert cost == penalty(w)
        cost += big*(1-sum(w[:3]))**2
        if cost == 0:
            assert sum(w[:3]) == 1
            zeros.append((w[:3].index(1),w[3:6]))
        else:
            assert cost >= 1
    assert sorted(zeros) == sorted([(i,(0,0,0)) for i in range(3)]
                                   +[(0,(1,0,1)),(1,(0,1,1)),(2,(1,0,0))])
    print(2**n,"quadratic scores,",len(zeros),"zeros, one-hot multiplier",big)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    layers()
    face()
