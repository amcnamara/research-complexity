"""Exact arithmetic checks for the two supervisor controls, 20 December 2026."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

def rank(rows):
    basis = {}
    for row in rows:
        for j in sorted(basis):
            row = [x-row[j]*y for x,y in zip(row,basis[j])]
        for j, value in enumerate(row):
            if value:
                basis[j] = [x/value for x in row]
                break
    return len(basis)

for b in (3, 4):
    points = [(Q(1), Q(1,2**i), Q(1,b**i)) for i in range(10)]
    pairs = [tuple(u*v for i,u in enumerate(p) for v in p[i:]) for p in points]
    assert rank([list(p) for p in points]) == 3
    assert all(rank(list(rows)) == (6 if b==3 else 5) for rows in combinations(pairs,6))
    print(b, '210 restrictions of rank',rank(pairs))
    if b==4:
        for k in range(101):
            t=Q(1,2**k)
            assert (1+t/2)**2+3*(t/2)**2 == 1+t+Q(1,b**k)

stay = (Q(1, 2), Q(1, 3), Q(1, 5))
initial = tuple(Q(v, 19) for v in (8, 6, 5))
cycle = prod(1-v for v in stay)


def mass(word):
    p = initial
    for bit in word:
        if bit == '0':
            p = tuple(p[j] * stay[j] for j in range(3))
        else:
            p = tuple(p[j-1] * (1-stay[j-1]) for j in range(3))
    return sum(p)


assert sum(initial) == 1
assert {p*(1-q) for p, q in zip(initial, stay)} == {Q(4, 19)}
assert cycle == Q(4, 15)
checked = 0
for m in range(1, 5):
    for r in range(6):
        for blocks in product(('000', '111'), repeat=2*m):
            k = blocks.count('000')
            conditional = [prod(1-stay[(j+s)%3] for s in range(r)) for j in range(3)]
            formula = sum(initial[j]*conditional[j]*(stay[j]/stay[0])**(3*k)
                          for j in range(3))
            assert mass(''.join(blocks)+'1'*r) == cycle**(2*m-k)*stay[0]**(3*k)*formula
            checked += 1
print(checked, 'stationary submatrix checks')
