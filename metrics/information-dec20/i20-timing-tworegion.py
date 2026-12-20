"""Two-message first-turn accounting and exact binary symmetric gap."""
from fractions import Fraction as Q
from itertools import product


def allocations():
    cases = rejects = final = 0
    for s,r,f,c,d in product(range(9),repeat=5):
        # s seed, r and f spare traffic, c and d genuine random labels.
        first, total = c<=s+r, c+d<=s+r+f
        good = first and total
        possible = any(c<=s+b and c+d<=s+b+a
                       for b in range(r+1) for a in range(min(f,d)+1))
        assert possible==good
        if good:
            a = max(0,c+d-s-r)
            assert 0<=a<=min(d,f) and c+d-a<=s+r
            final += a>0
        rejects += total and not first
        cases += 1
    return cases,rejects,final


def upper_phi(x):
    # Natural logs. Omitted terms starting at degree 14 have
    # coefficients <=1, so a geometric tail suffices.
    assert 0<=x<1
    return sum(x**(2*i)/(2*i*(2*i-1)) for i in range(1,7))+x**14/(1-x*x)


def bsc():
    p,t = Q(1,16),Q(1,64)
    root = Q(1,4)
    a,b = Q(3,40),Q(3,10)
    low,high = p*(1-t),p*(1+t)
    delta = (1+t)*a*b/2
    assert delta==Q(117,10240)
    # Mixture of low and high cells, splitting the high cell by sign.
    cells = [(Q(1,2),low,Q(0),Q(0)),(Q(1,4),high,a,b),(Q(1,4),high,-a,-b)]
    for x,z in product((-1,1),repeat=2):
        assert sum(w*q*(1+x*u)*(1+z*v)/4 for w,q,u,v in cells)==p*(1+delta*x*z)/4
        assert sum(w*(1-q)*(1+x*u)/2 for w,q,u,v in cells)==(1-p)/2
    rev = p*upper_phi(t)+(1-p)*upper_phi(p*t/(1-p))
    top = (upper_phi(a)+high*upper_phi(b))/2+rev
    # Lower bound on a putative optimizer whose first report cost vanishes.
    coeff2 = (1+delta*root/3)*(1+delta/(3*root))
    lower_coeff = Q(100806,100000)
    assert lower_coeff**2 < coeff2 and coeff2*delta**2 < 4*p
    bottom = lower_coeff*delta*root-(1+p)*delta**2/12
    assert top<Q(28662,10**7)<Q(28672,10**7)<bottom
    return delta,float(top),float(bottom)


def collapse():
    # U may distinguish different BSC noises at one membership posterior.
    # W=(U,V) with V a noisy copy of X. Sending only Q first leaves U,V
    # to be sampled by Alice. Test the conditional kernel exactly, incl Q=0,1.
    count = 0
    for q1,q2,d1,d2 in product((Q(0),Q(1,4),Q(1,2),Q(1)),repeat=4):
        qs = (q1,q1,q2)
        for x,s in product(range(2),repeat=2):
            joint = {}
            for u,q in enumerate(qs):
                noise = (d1,d2,Q(1,5))[u]
                for v in range(2):
                    joint[u,v] = (q if s else 1-q)*(noise if x!=v else 1-noise)/6
            for q in set(qs):
                mass = sum(w for (u,v),w in joint.items() if qs[u]==q)
                for u in range(3):
                    noise = (d1,d2,Q(1,5))[u]
                    if qs[u]==q:
                        for v in range(2):
                            posterior = (noise if x!=v else 1-noise)/qs.count(q)
                            assert joint[u,v]==mass*posterior
            count += 1
    return count


if __name__ == "__main__":
    print("Budgets, first rejects, final private labels:",*allocations())
    print("BSC correlation, upper, lower (exact comparisons):",*bsc())
    print("Posterior regroupings:",collapse())
