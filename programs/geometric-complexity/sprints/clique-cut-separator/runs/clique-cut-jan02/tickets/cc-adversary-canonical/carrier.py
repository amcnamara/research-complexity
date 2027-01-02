"""Exact comparisons for carrier.md. Uses the canonical cycle from
the cited precursor, with no generated files or citable numeric fits."""
import importlib.util
from itertools import combinations, product
from math import comb
from pathlib import Path


path = Path(__file__).resolve().parents[2]/"reports"/"canonical_slice.py"
spec = importlib.util.spec_from_file_location("canonical_slice",path)
precursor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(precursor)


def g(j):
    return (j-1)*(j-2)//2


def local():
    # A mask contains positive and negative copies of u,v,x_i,x_j,w_ij.
    # We use the minimum number of always-on hits compatible with each
    # slope, plus any number of extra hits up to three in total.
    checked = active = 0
    for a in range(4):
        for e,f,i,j,b in product(range(-3,5),repeat=5):
            if sum(max(0,-d) for d in (e,f,i,j,b)) > a:
                continue
            if not all(g(v)==0 for v in (a+e,a+f,a+e+f,a+e+i,a+e+j,a+f+i,a+f+j)):
                continue
            assert g(a) in (0,1)
            assert e*i in (0,g(a)) and e*j in (0,g(a))
            assert g(a+e+i+j+b) >= (e*i)*(e*j)
            active += e*i*e*j
            checked += 1
    print("Admissible mask patterns, pairs with two mixed units",checked,active)


def readings():
    # Reduced data of size 4 and mask size 3 for the identity alone.
    # Four varying edges on a balanced square. Two arrangements with
    # fixed row sums and total give a purely unary difference.
    R = 3
    pairs = list(combinations(range(4),2))
    varied = [(0,1),(0,3),(1,2),(2,3)]
    theta = 100
    K = R*(R-1)
    def word(x):
        return dict(zip(pairs,[x,4,6-x,6-x,4,x]))
    def changed(t,z,B):
        u,v = t[-2:]
        x = t[:-2]
        a = sum(w*(2*(1-u)*(1-v)+R*(u+v-1)*(x[i]+x[j])+K*x[i]*x[j])
                for (i,j),w in B.items())
        c = p = 0
        for (i,j),bit in zip(varied,z):
            d = bit-x[i]*x[j]
            penalty = x[i]*x[j]+bit*(3-2*x[i]-2*x[j])
            assert penalty >= abs(d)
            assert penalty+d == 2*bit*((1-x[i])+(1-x[j]))
            c += B[i,j]*d
            p += penalty
        result = a+K*(c+theta*p)
        assert (result == a) if p == 0 else (result > a)
        return result
    count = 0
    for t in product(range(2), repeat=6):
        for z in product(range(2),repeat=4):
            base = word(0)
            for i in range(7):
                B = word(i)
                assert changed(t,z,B)-changed(t,z,base) == K*sum(
                    (B[e]-base[e])*v for e,v in zip(varied,z))
                count += 1
    print("Unary differences including inconsistent choices",count)


def layouts():
    # One unsigned term has eight copies in the precursor.
    # Compare exact digits at all shifts and both signs. The high
    # center is an arbitrary common integer with enough trailing zeros.
    R = 128
    S = 8*R+1
    scale = comb(S,2)
    def field(s,t):
        return 2-S*(s+t)+2*scale*s*t
    def star(q):
        return [(S-1)*R**2*q,(S-1)*R*q]
    def square(q,cap):
        return [w*t for w in (R**2,R) for t in (q,cap-q,cap-q,q)]
    def h(x,y):
        return sum((a^b).bit_count() for a,b in zip(x,y))
    checked = signs = 0
    for b in range(1,6):
        for shift,sign in product(range(3),(-1,1)):
            cap = ((1<<b)-1)<<shift
            raw = []
            for q in range(1<<b):
                cycle = precursor.cycle(q,b,shift,sign)
                vals = [v for (i,j),v in cycle.items() if i//4 == j//4]
                assert len(vals)==8 and sum(vals)==4*cap
                raw.append(vals)
            high = 7<<46
            def mapping(q,fn):
                z = [v for digit in raw[q] for v in fn(digit)]
                assert all(high+v == high|v for v in z)
                return [high+v for v in z]
            for i,j in combinations(range(1<<b),2):
                d = (i^j).bit_count()
                assert h(mapping(i,star),mapping(j,star)) == 16*d
                assert h(mapping(i,lambda v:square(v,cap)),
                         mapping(j,lambda v:square(v,cap))) == 64*d
                checked += 1
            for q in range(1<<b):
                for z in product(range(2),repeat=8):
                    f = g0 = desired = 0
                    for x,y,t in zip(raw[q],raw[0],z):
                        desired += 2*scale*R*(R-1)*(x-y)*t
                        f += sum((u-v)*field(l,0) for u,v,l in zip(
                            star(x),star(y),(1-t,t)))
                        labels = [(a,b) for endpoint in (t,1-t)
                                  for a,b in product((1,0),(endpoint,0))]
                        g0 += sum((u-v)*field(*edge) for u,v,edge in zip(
                            square(x,cap),square(y,cap),labels))
                    assert f==g0==desired
                    signs += 1
    print("Distance pairs, joint physical readings",checked,signs)


if __name__ == "__main__":
    local()
    readings()
    layouts()
