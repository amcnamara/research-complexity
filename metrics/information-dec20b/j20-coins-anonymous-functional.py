"""Exact even/odd projection multisets and price comparisons in bits."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

directions = [(1,0),(0,2),(0,3),(1,2),(1,3),(2,3)]
halves = [[], []]
for bits in product((0,1), repeat=6):
    p = [80,61,40,19]
    for b,(i,j) in zip(bits,directions):
        p[i] -= 4*b
        p[j] += 4*b
    x,y,z,w = p
    assert x > y > z > w > 0 and 3*x > 200 > 3*y and sum(p)==200
    assert (x+2*y>200) == (sum(bits[:-1]) == 0)
    # Exponentiate the one-cap formula to base 2 after scaling by 200.
    h0 = Fraction((200-x)**(200-x),
                  2**(200-x)*prod(t**t for t in (y,z,w)))
    h = Fraction((z+w)**(z+w), z**z*w**w) if x+2*y>200 else h0
    halves[sum(bits)%2].append((tuple(p), h0, h))

for i,j in combinations(range(4),2):
    def counts(rows):
        return Counter((p[i],p[j],200-p[i]-p[j]) for p,_,_ in rows)
    assert counts(halves[0]) == counts(halves[1])
assert all(len(rows)==32 for rows in halves)
assert prod(h for _,_,h in halves[0]) == prod(h for _,_,h in halves[1])
special = []
for rows in halves:
    ((_,base,actual),) = [row for row in rows if row[1]!=row[2]]
    special.append((base,actual/base))
assert special[0][0] < special[1][0] and 1 < special[0][1] == special[1][1]
expensive = [[p for p,_,h in rows if h > 2**70] for rows in halves]
assert expensive == [[], [(72,53,44,31)]]
assert all(h != 2**70 for rows in halves for _,_,h in rows)
print("six equal projection multisets, equal means and strict variance gap")
print("rows above 7/20 bit, numerators over 200", expensive)
