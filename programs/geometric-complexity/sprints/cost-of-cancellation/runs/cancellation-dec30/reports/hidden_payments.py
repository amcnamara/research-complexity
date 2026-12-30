"""Exact examples for the hidden-payment transfer. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import product


def hidden_box():
    # w=(1,x), beta=(u,v) in [-1,1]^2 with u+v=x/2.
    # A vertex gives (x coefficient, u coefficient); v coefficient is zero.
    vertices = ((3,-1), (-3,-1), (0,1))
    # (base mixture, multiplier). Include slack-producing and redundant labels.
    cases = [(a,b,k) for a,b in vertices for k in (0,1,-1)]
    cases += [(Q(s*3,2),0,0) for s in (-1,1)]
    # Take every midpoint too, with the convex average of the box costs.
    cols = [(a,b,k,abs(b+k)+abs(k)) for a,b,k in cases]
    cols += [tuple(Q(x+y,2) for x,y in zip(a,b)) for a,b in product(cols,repeat=2)]
    words = [(0,0),(-1,1),(-1,-1)]
    # Fix a presentation for each visible sum before any price is read.
    chosen = {}
    for word,col in product(words,cols):
        a,b,k,T = col
        key = word[0]-T, word[1]+a-Q(k,2)
        chosen.setdefault(key,(word,col))
    active = set()
    ties = 0
    total = 0
    for num in range(-60,61):
        x = Q(num,60)
        u = min(3*abs(x)/2, 1, 1+x/2)
        v = x/2-u
        assert max(abs(u),abs(v)) <= 1
        active.add((x,u))
        value = max(a*x+b*u for a,b in vertices)
        scores = [(a-Q(k,2))*x-T for a,b,k,T in cols]
        assert max(scores) == value
        ties += sum(a*x+b*u == value for a,b in vertices)>1
        for word,col in product(words,cols):
            a,b,k,T = col
            key = word[0]-T, word[1]+a-Q(k,2)
            for (c,d),(A,B,K,D) in [(word,col),chosen[key]]:
                loss = -(c+d*x)
                old = value-A*x-B*u
                # Positive and negative parts of B+K and K, with excess split equally.
                excess = D-abs(B+K)-abs(K)
                assert min(loss,old,excess) >= 0
                extra = (1+u)*(max(B+K,0)+Q(excess,2))+(1-u)*(max(-B-K,0)+Q(excess,2))
                extra += (1+v)*max(K,0)+(1-v)*max(-K,0)
                assert loss+old+extra == value-key[0]-key[1]*x
                total += 1
    assert {(Q(-1),Q(1,2)), (Q(0),Q(0)), (Q(1),Q(1))} <= active
    print("box",len(chosen),"sums",ties,"tied prices",total,"identities")


def hidden_totals():
    # Extreme signs include all vertices of each normalized cube.
    tests = 0
    for n in (1,2,3,4,5):
        for z in product((-1,1),repeat=2*n):
            mean = Q(sum(z),2*n)
            values = [Q(n,32)*(a-mean) for a in z]
            L,R = values[:n],values[n:]
            S = sum(L)
            M = [[(x-y-S/n)/n for y in R] for x in L]
            assert max(abs(u) for row in M for u in row) <= Q(3,16)
            assert [sum(row) for row in M] == L
            assert [-sum(col) for col in zip(*M)] == R
            tests += 1
    print("centered total cubes",tests)


def bad_rectangle():
    # Every 2 by 2 rectangle in 4 by 4 meets the marked cycle.
    from itertools import combinations
    sides = tuple(combinations(range(4),2))
    marked = {(i,(i+t)%4) for i in range(4) for t in (0,1)}
    assert all(marked.intersection(product(A,B)) for A,B in product(sides,repeat=2))
    print("rectangles hit",len(sides)**2)


if __name__ == "__main__":
    hidden_box()
    hidden_totals()
    bad_rectangle()
