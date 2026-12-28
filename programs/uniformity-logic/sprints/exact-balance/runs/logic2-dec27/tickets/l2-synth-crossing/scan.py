"""Finite controls for ordered routes, a transpose mask and local strides.

All graph instances here are toys. No numerical expansion constant for
the continuous theorem is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def interval_routes(s):
    # Three monotone rational maps with derivatives bounded away from 0.
    maps = (lambda x: x, lambda x: 2*x/(1+x), lambda x: x/(2-x))
    edges, channels = [], 0
    for f in maps:
        left, right = defaultdict(list), defaultdict(list)
        pts = [s*f(Q(i,s)) for i in range(s+1)]
        for i in range(s):
            for j in range(s):
                if pts[i] < j+1 and j < pts[i+1]:
                    left[i].append(j)
                    right[j].append(i)
        split = defaultdict(dict)
        for i in left:
            for p,j in enumerate(left[i]):
                split[p,right[j].index(i)][i] = j
        for route in split.values():
            targets = list(route.values())
            assert targets == sorted(set(targets))
            edges.append(route)
            channels += len(route)
    return edges, channels


def walk_routes(s, routes, a):
    options = []
    for route in routes:
        options.extend([route, {j:i for i,j in route.items()}])
    base = 1 << (2*len(options)-1).bit_length()
    # Pad by identity steps. Paired actual steps have reverse port u^1.
    options += [dict(enumerate(range(s))) for _ in range(base-len(options))]
    powers, right = defaultdict(dict), set()
    for port in product(range(base),repeat=a):
        for i in range(s):
            x, back, replaced = i, [], []
            for u in port:
                miss = x not in options[u]
                replaced.append(miss)
                x = options[u].get(x,x)
                back.append(u if miss else u^1)
            rev = tuple(reversed(back))
            assert (x,rev) not in right
            right.add((x,rev))
            y = x
            for v in rev:
                y = options[v].get(y,y)
            assert y == i
            powers[port,rev,tuple(replaced)][i] = x
    assert len(right) == s*base**a
    for route in powers.values():
        assert list(route.values()) == sorted(set(route.values()))
    return len(right)


def transpose(s, bits):
    # Complete bipartite graph. One all-ones check at each endpoint.
    return sum((((bits >> i) ^ (bits >> (s+j))) & 1) << (i*s+j)
               for i in range(s) for j in range(s))


def sign(x):
    return 1-2*(x.bit_count() & 1)


def supports(s):
    rows = [transpose(s,1 << i) for i in range(2*s)]
    alive = 0
    for w in range(1,1 << (s*s)):
        tests = [(w & row).bit_count() & 1 for row in rows]
        if any(tests):
            flip = 1 << tests.index(1)
            assert sign(w & transpose(s,flip)) == -1
            continue
        alive += 1
        u,v = (sum(bool(w & row) for row in half)
               for half in (rows[:s],rows[s:]))
        assert 2*max(u,v) <= w.bit_count() <= u*v
        assert w.bit_count() >= 4  # exact mixing, local distance 2
    assert alive == (1 << ((s-1)**2))-1
    return (1 << (s*s))-1, alive


def strides():
    # n=8, B=2, q=2. Both windows use the same source.
    dist = Counter((x & 15) | (((x >> b) & 15) << 4)
                   for x in range(256) for b in range(2))
    biases = []
    for w in range(1,256):
        a = Q(sum(p*sign(w & y) for y,p in dist.items()),sum(dist.values()))
        # Independent calculation via the polynomial cancellation criterion.
        u,v = w & 15,w >> 4
        assert a == Q((u == v)+(u == 2*v),2)
        assert 0 <= a <= Q(1,2)
        # On K_2,2 each surviving plane is constant on all four edges.
        assert a**4 <= Q(1,16)
        biases.append(a)
    return len(biases),sum(a != 0 for a in biases)


def small_law():
    # Four one-bit blocks, with independent toy noise of bias 1/2.
    # Check the entire increment law and all one-event intersections.
    dist = Counter()
    for seed in range(16):
        y = transpose(2,seed)
        for u in range(16):
            dist[y^u] += 3**(4-u.bit_count())
    total = sum(dist.values())
    chars = [sum(q*sign(t & x) for x,q in dist.items()) for t in range(16)]
    assert chars == [total]+[0]*14+[total//16]
    classes = 0
    for event in range(1 << 16):
        A = [i for i in range(16) if event >> i & 1]
        actual = sum(dist[i^j] for i in A for j in A)
        diff = Q(actual,16*total) - Q(len(A)**2,16**2)
        assert diff == Q(sum(sign(i) for i in A)**2,16**3)
        classes += 1
    return classes


def budget():
    hits = 0
    for k,J,r in product([2,3,7,33,80,1024],range(1,601),[0,3,14]):
        B = 1 << (32*k-1).bit_length()
        D = B << r
        h = D//(32*k)
        N,s = 1 << J, 1 << (2*J//3)
        m = s*D
        n = 2*N//m
        if n < B**2:
            continue
        q = n//B**2
        c = 2*(n//B)+q.bit_length()-1
        assert m*n == 2*N and 32*k*c <= 3*n
        assert 32*k*h <= D
        assert 2*N+k*(m*c+2*s*h*n) <= 4*N
        hits += 1
    return hits


if __name__ == "__main__":
    terms = links = 0
    for size in [3,5,8,13,16]:
        routes, count = interval_routes(size)
        terms += count
        for power in [1,2]:
            links += walk_routes(size, routes, power)
    print("interval edges and powered ports", terms, links)
    print("masks and survivors", *(supports(s) for s in (2,3,4)))
    print("local stride masks and nonzero biases", *strides())
    print("one-event checks and budgets", small_law(), budget())
