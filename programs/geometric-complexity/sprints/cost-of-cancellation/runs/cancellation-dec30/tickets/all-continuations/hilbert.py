"""Exact comparisons for triangular pivot reductions and the fractional vertices."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod
from readout import vertices


def bool_rank(rows):
    # Only used for the {-1,0,+1} character matrix, over the field of three elements.
    # Store its two signs in separate bit sets.
    basis = {}
    for row in rows:
        x = sum(1<<k for k,a in enumerate(row) if a == 1)
        y = sum(1<<k for k,a in enumerate(row) if a == -1)
        while x | y:
            i = (x | y).bit_length()-1
            if y >> i:
                x,y = y,x
            if i not in basis:
                basis[i] = (x,y)
                break
            a,b = basis[i]
            zero, other = ~(x|y), ~(a|b)
            x,y = ((x&other)|(b&zero)|(y&a)), ((y&other)|(a&zero)|(x&b))
    return len(basis)


def finite(b, j):
    pairs = list(combinations(range(b), 2))
    columns = []
    for s in range(min(b-3,4,j)+1):
        for S in combinations(range(3,b),s):
            allowed = [k+b for k,(i,l) in enumerate(pairs) if l>=3 and i not in S and l not in S]
            for r in range(s%2,s+1):
                for J in combinations(S,r):
                    for E in combinations(allowed,j-s):
                        columns.append((S,J+E))
    assert len(columns) == lower(b,j)
    def row(v):
        return [prod(v[i] for i in J_E) if all(v[i] for i in S) else 0
                for S,J_E in columns]
    def anchor(v):
        return v[:3]==(0,0,0) and all(v[b+pairs.index(e)] == -1 for e in combinations(range(3),2))
    vs = [v for v in vertices(b) if anchor(v)]
    assert bool_rank(row(v) for v in vs) == len(columns)
    print(b,j,len(vs),"rows, rank",len(columns))


def lower(b,j):
    return sum(comb(b-3,s)*(2**s-s%2)*comb(comb(b-s,2)-3,j-s)
               for s in range(min(b-3,j,4)+1))


def pair_test():
    count = 0
    for v in vertices(5):
        for k,(i,j) in enumerate(combinations(range(5),2),5):
            x,y,c = v[i],v[j],v[k]
            assert x*c == abs(x)*y
            assert 2*abs(x*y) == c**2 - 1 + x*x + y*y
            count += 1
    print("paired flag tests",count)


def triangular():
    # Take all bit resolutions with signed, later-dependent incoming coefficients.
    # Evaluate monomials before and after reductions, without requiring an input graph.
    k = 6
    linear = [[(3*i+7*j)%5-2 if i<j else 0 for j in range(k)] for i in range(k)]
    points = []
    for mask in product((0,1),repeat=k):
        z = [0]*k
        for i in reversed(range(k)):
            z[i] = mask[i]*(1+sum(a*t for a,t in zip(linear[i],z)))
        points.append(z)
    from functools import lru_cache
    @lru_cache(None)
    def reduce(powers):
        for i,n in enumerate(powers):
            if n < 2:
                continue
            p = list(powers)
            p[i] -= 1
            out = dict(reduce(tuple(p)))
            for j,a in enumerate(linear[i]):
                if a:
                    p[j] += 1
                    for q,t in reduce(tuple(p)).items():
                        out[q] = out.get(q,0)+a*t
                    p[j] -= 1
            return out
        return {powers:1}
    def evaluate(z,p):
        return prod(x**i for x,i in zip(z,p))
    from itertools import combinations_with_replacement
    n = 0
    for d in range(5):
        for indices in combinations_with_replacement(range(k),d):
            p = tuple(indices.count(i) for i in range(k))
            result = reduce(p)
            assert all(max(q)<=1 and sum(q)<=d for q in result)
            for z in points:
                assert evaluate(z,p)==sum(t*evaluate(z,q) for q,t in result.items())
                n += 1
    print("reductions evaluated", n)


def compare():
    z = Q(1,10)*sum(Q(-1,10)**i/factorial(i) for i in range(6))
    u = Q(1023,10000)
    left = sum((2**s-s%2)*z**s/factorial(s) for s in range(5))
    right = sum(u**j/factorial(j) for j in range(6))+2*u**6/factorial(6)
    assert left-right > Q(1,20000)
    b = 40000
    j = b//20
    k = b*(b+1)//2 + 23*b//1000
    assert lower(b,j)*(k-2*j+1) > comb(k,j)*(k-j+1)
    print("finite exclusion at", b, "rank at most", 23*b//1000)


if __name__ == "__main__":
    pair_test()
    for case in [(5,2),(5,3),(6,2),(6,3)]:
        finite(*case)
    triangular()
    compare()
