"""Exact tests for fixed extra coincidences. No target support is computed."""
from itertools import product, combinations
from math import gcd

edges = ((0,1),(2,3),(4,5))


def middle(t):
    z = tuple(max(0,a) for a in t)
    w = max(z[0]+z[1], z[0]+z[2], z[1]+z[2]) - max(z)
    assert w == sorted(z)[1]
    return w


def charts():
    tested = near = 0
    for d in range(6,9):
        words = tuple(frozenset(range(k,d,2)) for k in (0,1))
        for i,e in product(range(d),range(2)):
            free = tuple(j for j in range(d) if j != i)
            f = tuple((j,) for j in free) + tuple(combinations(free,2))
            lost = tuple(q for q in edges if i in q)
            retained = tuple(q for q in edges if i not in q)
            b,other = sorted(words,key=lambda z: (i in z) != bool(e))
            x = b - {i}
            assert len(x) >= 2 and not any(set(q)<=x for q in edges)
            # Fixed strict linear inequalities sufficient for the claimed side.
            for star in product((-1,0,1),repeat=d-1):
                u = dict(zip(free,star))
                t = 1 + sum(max(0,-v) for v in star) if e else -1-sum(max(0,v) for v in star)
                center = tuple(sum(u[j] for j in q if j!=i) if i in q else 0 for q in edges)
                assert middle(center) == 0
                sc = lambda z: ((i in z)-e)*sum(u[j] for j in z if j!=i)+int(i in z)*t
                assert sc(b) == e*t and sc(other) < e*t
                first = bool(lost and max(center)>0)
                p,q,*rest = retained
                tested += 1
                for L in (1,7,31):
                    K = (1<<L)+1
                    assert gcd(K,2) == 1
                    # Normalized by K*R. The p-coordinate is 1/R.
                    for R in (4,1009):
                        y = dict.fromkeys(f,0)
                        y.update({(j,): (4 if j in x else -4)*K*R for j in free})
                        y[p] = K
                        y[q] = (-1 if first else 1)*K*R
                        if rest:
                            y[rest[0]] = -K*R
                        # Each flipped single costs 4KR, exceeding all pair effects.
                        assert sum(abs(y[q]) for q in f if len(q)==2) < 4*K*R
                        score = sum(v for q,v in y.items() if set(q)<=x)
                        a = score - 2
                        assert K*(a-score)+2*y[p] == 0
                        # At this finite scale verify both readings in the original chart.
                        n = 2*sum(map(abs,y.values()))+1
                        w = middle(tuple(n*v+y.get(edge,0) for edge,v in zip(edges,center)))
                        assert w == K
                        vals = [n*sc(z)+sum(v for q,v in y.items() if set(q)<=z)
                                for z in (b,other)]
                        assert vals[0]>vals[1] and K*(n*e*t+a-vals[0])+2*w == 0
                        near += 1
    print(tested, 'chart centers,', near, 'tilted witnesses')


def wrappers():
    checks = 0
    for u,v,p,q in product(range(-4,5),repeat=4):
        r,s = max(2*u,2*v),u+v
        t,z = max(2*p,2*q),p+q
        gap = (r+t)-max(r+z,t+s)
        assert gap == min(abs(u-v),abs(p-q))
        assert (gap == 0) == (u==v or p==q)
        checks += 1
    # All combinations, including independent choices in repeated slots.
    plus = lambda a,b: {x+y for x in a for y in b}
    ev,od = {0,2,6},{1,3,7}
    tests = 0
    for L in (1,2,17,65):
        p,q = {0},{(1<<L)+1}
        r,s = plus(ev,ev)|plus(od,od),plus(ev,od)
        t,z = plus(p,p)|plus(q,q),plus(p,q)
        assert all(a%2==0 for a in plus(r,t))
        assert all(a%2==1 for a in plus(r,z)|plus(t,s))
        assert {a%2 for a in plus(ev|od,ev|od)} == {0,1}
        tests += 1
    print(checks, 'gap identities,', tests, 'height-set checks')


def volumes():
    n = 0
    for L in (1,2,7,31,100):
        K = (1<<L)+1
        for r,c,u,v in product((1,3,7),(-1,1),range(8),range(8)):
            k = r*K
            p,q = (u+k,v),(u,v+k)
            if c < 0:
                p,q = q,p
            assert (p[0]-q[0])%2 == 1
            assert abs(p[0]*q[1]-p[1]*q[0]) >= K*K > (1<<(2*L))
            n += 1
    print(n,'simultaneous determinant checks')


if __name__=='__main__':
    charts()
    wrappers()
    volumes()
