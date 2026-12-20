"""Finite transport checks with colliding two-dimensional summaries."""
from collections import Counter
from itertools import product

D = 4
letters = range(2**D)
def feat(t):
    return t.bit_count(),int(t&3==3)

def add(u,v,m=1):
    return u[0]+m*v[0],u[1]+m*v[1]


def huge(y):
    a,b = y
    return 10**120*(a**3 - 17*a + b)


def bounded(y):
    return (y[0]+3*y[1])%5


def logscore(x,t):
    y = add(feat(x),feat(t))
    polynomial = int(x==15)+int(t==15)+huge(y)
    tilt = bounded(y)-huge(y)
    return polynomial+tilt


# Query the second letter, keeping the first as the exterior.
mu = Counter()
local = [Counter() for _ in letters]
for x,t in product(letters,repeat=2):
    y = add(feat(x),feat(t))
    mass = 2**logscore(x,t)
    local[t][y] += mass
    mu[y] += mass
assert len(mu) < 16**2
assert max(map(lambda x: abs(huge(x)),mu))>10**120
cases = 0
off = 0
for v,w in product(letters,repeat=2):
    shift = add(feat(w),feat(v),-1)
    shifted = Counter({add(y,shift):p for y,p in mu.items()})
    off += sum(y not in mu for y in shifted)
    for bound in (1,2,4,8,16,32):
        tail = sum(2**logscore(x,v) for x in letters
                   if 2**logscore(x,v) > bound*2**logscore(x,w))
        # Optimize over every event E for the shift estimate, exactly.
        lhs = sum(max(0,m-bound*mu[y]) for y,m in shifted.items())
        start = sum(max(0,m-16*local[v][y]) for y,m in mu.items())
        end = sum(max(0,16*m-mu[y]) for y,m in local[w].items())
        assert lhs <= start + 16*tail + bound*end
        cases += 1
assert off
print("summary values, shifted outside, optimized inequalities",len(mu),off,cases)

# Verify cancellation on the extrapolation word as an actual list of
# forward and inverse moves. Double the argument rather than taking a
# square of a noncommuting product.
def word(j,k):
    if j==1:
        return [(t,k*(-1)**(D-t.bit_count())) for t in letters]
    return word(j-1,k)*(2**j)+[(t,-a) for t,a in reversed(word(j-1,2*k))]


def extension(y):
    return bounded(y)-huge(y) if y in mu else 10**200*(y[0]-13*y[1])+7


for k in (-2,1,3):
    steps = word(D,k)
    start = next(iter(mu))
    y,acc,full = start,0,0
    for t,power in steps:
        full += (t==15)*power
        nxt = add(y,feat(t),power)
        acc += extension(nxt)-extension(y)
        y = nxt
    assert acc==0 and y==start and full==168*k
print("extrapolated word runs, nonzero full-feature multiplier",3,168)
