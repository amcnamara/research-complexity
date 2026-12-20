"""Two readout rotations and noisy crossing witnesses. Exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

def ratio(x,y):
    t = F(abs(x), abs(x)+abs(y))
    return t*t/(t*t+(1-t)**2)

rotations = 0
for x,y in product(range(-18, 19), repeat=2):
    if x == y == 0:
        continue
    a, b = 3*x-4*y, 4*x+3*y
    # Second rotation adds pi/4. Common factors cancel in the ratios.
    c = 2*ratio(a,b)-1
    d = 2*ratio(a-b,a+b)-1
    assert (-7*c-24*d)/25 == 2*ratio(x,y)-1
    rotations += 1

# Two nonincident child-parent pairs and either side for each parity.
# Enumerate the full height-two tree except the three independent padding bits.
edges = [(2,4),(3,7)]
dist = {s:Counter() for s in product(range(2), repeat=2)}
mass = words = 0
for raw in product(range(2), repeat=13):
    x = (0,)+raw[:7]
    z = (0,0)+raw[7:]
    err = sum(x[i//2]^x[i]^z[i] for i in range(2,8))
    wt = 15**(6-err)
    for sides, table in dist.items():
        left = tuple(x[u] ^ (z[v] if s == 0 else 0) for (u,v),s in zip(edges,sides))
        right = tuple(x[v] ^ (z[v] if s == 1 else 0) for (u,v),s in zip(edges,sides))
        table[left,right] += wt
    mass += wt
    words += 1
assert mass == 128 * 16**6
for table in dist.values():
    assert len(table) == 16
    for (a,b), wt in table.items():
        err = sum(i^j for i,j in zip(a,b))
        assert wt * 4*16**2 == mass * 15**(2-err)

# Against the uniform product, test the separation on both sides of a
# rounded likelihood threshold. The rare side is measured in each law.
for t in [64,128,256,512]:
    out_p = sum(comb(t,j)*15**(t-j) for j in range(t+1)
                if 15**(t-j)*2**t < 16**t*2**(t//8))
    in_r = sum(comb(t,j) for j in range(t+1)
               if 15**(t-j)*2**t >= 16**t*2**(t//8))
    assert in_r * 2**(t//8) <= 2**t
    assert out_p * 2**(t//8) <= 16**t
print(rotations,"rotations", words,"positive words", len(dist)*16,"paired masses",
      "512 edges",float(F(out_p,16**t)),float(F(in_r,2**t)))
