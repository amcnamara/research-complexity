"""Integer enumeration of four draws from each small deterministic pool."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def control(rows):
    law = Counter()
    for word in product(range(4), repeat=len(rows)):
        w = prod(r[a] for r, a in zip(rows, word))
        if w:
            law[tuple(word.count(i) for i in range(4))] += w
    delta = Counter()
    for a, wa in law.items():
        for b, wb in law.items():
            delta[tuple(x-y for x,y in zip(a,b))] += wa*wb
    mean = second = 0
    for (a,b,c,d), w in delta.items():
        for (_,f,g,h), v in delta.items():
            j = a*b*c*d - a*b*g*h - a*c*f*h - a*d*f*g
            mean += w*v*j
            second += w*v*j*j
    den = sum(law.values())**4
    q = sum(F(prod(row), sum(row)**4) for row in rows)
    assert F(mean,den) == -12*q
    assert second <= den * 16 * 4**8 * len(rows)**4
    return len(delta)**2


if __name__ == "__main__":
    low = [(1,0,0,0), (1,2,0,3), (0,1,2,3), (4,0,1,2)]
    high = [(1,1,1,1), (2,2,2,2), (3,1,1,1), (0,0,1,1)]
    print("four-draw difference pairs", sum(control(rows[:k])
          for rows in (low,high) for k in range(1,5)))
    for length in range(2,64):
        for n in (length**3, length**3+1, (length+1)**3-1):
            groups, tail = divmod(n,length)
            assert groups*length**4 + tail**4 <= n*length**3
            assert 4*(groups+int(tail>0)) < 4*(F(n,length)+1)
    print("186 group length and residual charges")
