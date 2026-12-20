"""Finite exact controls for localizing bounded-turn count channels."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb


def transform(n, d):
    """Direct two-zero contrasts vs uncentered transform on every level."""
    m = n-1
    q = Q(1, 2**d)
    h = [[0]*(n*d+1) for _ in range(n+1)]
    size = [0]*(n+1)
    for x in product((0, 1), repeat=n*d):
        k = sum(all(x[i:i+d]) for i in range(0, n*d, d))
        size[k] += 1
        h[k][sum(x)] += (1-x[0])*(x[d]-x[1])
    cases = 0
    for v in (Q(1, 2), Q(1), Q(6, 5), Q(3)):
        R = (((1+v)/2)**d-q*v**d)/(1-q)
        z = v**d/R
        pref = v**d*((1+v)/2)**(d-2)*R**(n-2)
        for k in range(n+1):
            obs = sum(a*v**j for j, a in enumerate(h[k]))/size[k]
            t = Q(k, m)
            rhs = ((1-q+q*z)*(t-q)+q*(1-q)*(1-z))*z**k
            assert z*obs == Q(n-k,n)*pref*rhs/(4*(1-q)**2)
            cases += 1
    return cases


def moments():
    """The polynomial pays for every deviation from the unknown mean."""
    cases = 0
    m = 5
    for g in product(range(3), repeat=m+1):
        for p in ([2,0,1,4,0,5], [1]*(m+1)):
            a = Q(sum(x*y for x,y in zip(g,p)),sum(p))
            live = [k for k,x in enumerate(g) if x != a]
            roots = [i for i,j in zip(live,live[1:]) if (g[i]-a)*(g[j]-a)<0]
            poly = [1]
            for i in roots:
                poly = [x-(2*i+1)*y for x,y in zip([0]+[2*t for t in poly],poly+[0])]
            assert sum(map(abs,poly)) <= (2*m+2)**len(roots)
            val = [sum(c*k**j for j,c in enumerate(poly)) for k in range(m+1)]
            terms = [w*y*(x-a) for x,y,w in zip(g,val,p)]
            assert abs(sum(terms)) == sum(map(abs,terms))
            assert abs(sum(terms)) >= sum(w*abs(x-a) for x,w in zip(g,p))
            cases += 1
    return cases


def signs():
    """Correlations via matched rotations of two assignments of last bits."""
    n = 5
    cases = 0
    for L in (2,4,6):
        for missing in combinations(range(L),L//2):
            for perm in permutations(range(n)):
                h = sum(i != j for i,j in enumerate(perm))
                if h < 3:
                    continue
                # A moved edge matching has size at least h/3.
                left = set(range(n))
                matching = []
                for i in range(n):
                    if perm[i] != i and {i,perm[i]} <= left:
                        left -= {i,perm[i]}
                        matching.append(i)
                assert 3*len(matching) >= h
                # For d=2 and a prefix vector, count last-bit assignments
                # by the common and exclusive prefix sets.
                corr = 0
                for pre in product(range(2), repeat=n):
                    u = sum(pre)
                    v = sum(pre[i]*pre[perm[i]] for i in range(n))
                    for j in range(v+1):
                        mean = sum(comb(u-v,l)*(1-2*((j+l)%L in missing))
                                   for l in range(u-v+1))
                        corr += comb(v,j)*mean**2*2**(n-2*u+v)
                # A weaker rational majorant of the exponential estimate.
                a = Q(1,2)
                assert 0 <= Q(corr,4**n) <= (L-1)**2*(1-2*a*(1-a)/L**2)**len(matching)
                cases += 1
                if L == 2:
                    cycles = 0
                    todo = set(range(n))
                    while todo:
                        i = min(todo)
                        cycles += 1
                        while i in todo:
                            todo.remove(i)
                            i = perm[i]
                    assert Q(corr,4**n) == Q(2)**(cycles-n)
    return cases


if __name__ == "__main__":
    print("transforms",sum(transform(*pair) for pair in [(2,2),(3,2),(4,2),(3,3),(3,4)]))
    print("moments",moments())
    print("residue signs",signs())
