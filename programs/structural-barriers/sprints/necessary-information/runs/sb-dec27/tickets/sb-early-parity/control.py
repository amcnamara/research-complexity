"""Exact support for the noisy-early-parity transfer. Only two displayed correction coefficients use floats."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, log


def logs(t):
    assert 1 <= t <= 3
    u = (t-1)/(t+1)
    low = 2*sum(u**j/j for j in range(1, 61, 2))
    return low, low + 2*u**61/(61*(1-u*u))


def sign(k, x, goal):
    """Bound F(k,x)-goal before division by ln 3."""
    k, x, goal = map(F, (k,x,goal))
    u, v = (k+x)/2, (k-x)/2
    a, b = logs(4*u/k)
    c, d = logs(4*v/k)
    e, f = logs(F(3))
    if u*a+v*c > (goal+u)*f:
        return 1
    assert u*b+v*d < (goal+u)*e
    return -1


def thresholds():
    for t, lo in [
        ("0","4.3184765087"), ("0.01","4.3039270615"),
        ("0.05","4.2456138207"), ("0.1","4.1724557697"),
        ("0.125","4.1357623433"), ("0.149","4.1004630039"),
    ]:
        x, a = F("1.5")-F(t), 2*F(lo)
        assert sign(a,x,"0.5") < 0 < sign(a+F(2,10**10),x,"0.5")
        print("alpha",t,"coefficient between",lo,"and this plus 1e-10")
    for k,sgn in [("8.1993075486",-1),("8.1993075488",1)]:
        assert sign(k,"1.35045038744","0.5") == sgn
        assert sign(k,"0.14954961256",1) == sgn
    # Bracket the second root over the entire preceding k interval.
    assert sign("8.1993075486","0.1495496125",1) > 0
    assert sign("8.1993075488","0.1495496126",1) < 0
    assert sign(1, 0, "0.1309") > 0 and F("0.1309")*F("8.19") > F("1.07")
    assert sign(1,"0.1","0.09") < 0
    print("floor (4.0996537743,4.0996537744) at (0.1495496125,0.1495496126)")
    a, x, y = 8.1993075487, 1.35045038744, 0.14954961256
    def slopes(v):
        return log(4*(1-(v/a)**2)/3,3)/2, log(3*(a-v)/(a+v),3)/2
    dx,lx = slopes(x)
    dy,ly = slopes(y)
    det = dx*ly+dy*lx
    print("approximate z correction coefficients", (dx-dy)/(2*det), dy*(1-lx)/det)


def channel(x, y, e=F(1,4)):
    return e if x != y else 1-e


def risk(p):
    return min(p,1-p)


def posterior():
    """A,D and a single outside sign. Expose the latter and the exact total late."""
    plans = [(0,0,0), (0,0,2), (1,0,0), (0,1,0), (1,1,0), (1,1,1)]
    states = list(product((0,1), repeat=3))
    checks = 0
    for e in (F(0), F(1,8), F(1,4), F(1,2)):
        for h in (0,1):
            # Each first sign has a prior updated by one or two votes.
            for p,q,c in product((F(1,10),F(1,4),F(1,2),F(3,4),F(9,10)), repeat=3):
                prior = {(i,j,k):(p if i else 1-p)*(q if j else 1-q)*(c if k else 1-c)
                         for i,j,k in states}
                w = c if h else 1-c
                t = (1-e)*w + e*(1-w)
                Z = sum(v*channel(i^j^k,h,e) for (i,j,k),v in prior.items())
                assert 0 < Z <= 1-e
                previous = {}
                for a,b,d in plans:
                    reads = [0]*a + [1]*b + [2]*d
                    # Enumerate all true signs and noisy replies for the actual experiment.
                    exact = F(0)
                    for ys in product((0,1), repeat=len(reads)):
                        counts = Counter()
                        for x,v in prior.items():
                            i,j,k = x
                            m = v*channel(i^j^k,h,e)
                            for pos,ans in zip(reads,ys):
                                m *= channel(x[pos],ans)
                            counts[k,i^j^k,i] += m
                        exact += sum(min(counts[k,u,0],counts[k,u,1])
                                     for k,u in product((0,1),repeat=2))
                    # Independently compute the two product-law cell weights.
                    formula = base = F(0)
                    for ys in product((0,1), repeat=a+b):
                        mass = []
                        for prob,answers in [(p,ys[:a]),(q,ys[a:])]:
                            pair = [1-prob,prob]
                            for ans in answers:
                                for i in (0,1):
                                    pair[i] *= channel(i,ans)
                            mass.append(pair)
                        (l,r),(s,u) = mass
                        even,odd = min(l*s,r*u), min(l*u,r*s)
                        formula += t*even + (1-t)*odd
                        base += min(min(l,r)*(s+u), min(s,u)*(l+r))
                    assert exact == formula
                    factor = risk(w) + e/(1-e)*(1-risk(w))
                    assert max(risk(w), e/(1-e)) <= factor
                    assert exact/Z >= factor*base
                    if e == F(1,2):
                        assert exact/Z == base
                    if (a,b) in previous:
                        assert exact == previous[a,b]
                    previous[a,b] = exact
                    checks += 1
    print("first records and second designs",checks)


def timing():
    """Two open paths, one more read, exact XORs revealed after placement."""
    # Conditional on each raw two-vote record, the indicator of conflict
    # with the unobserved endpoint XOR is Bernoulli(3/8).
    pi = F(3,8)
    for e in (F(0),F(1,16),F(1,4),F(3,8),F(1,2)):
        def placement(flagged):
            good = 0
            # A flag lets us distinguish a fair replacement from a true hint.
            mass = Counter()
            for d,f,r in product(product((0,1),repeat=2), repeat=3):
                y = tuple(r[i] if f[i] else d[i] for i in range(2))
                a = F(1,4)
                for i in range(2):
                    a *= (pi if d[i] else 1-pi)*(2*e if f[i] else 1-2*e)
                key = (y,f if flagged else ())
                for i in range(2):
                    mass[key,i] += d[i]*a
            for key in {z[0] for z in mass}:
                good += max(mass[key,0], mass[key,1])
            return F(1,4)-good/8
        hidden, early = placement(False), placement(True)
        assert hidden == (89+30*e)/512
        assert early == (89+60*e*e)/512
        print("flip",e,"hidden",hidden,"visible",early)


def finite():
    """n=10, B=20, alpha=1/10. Upper bounds via ideal independent paths."""
    m, g, t = 400, 61, 27
    assert F(1,20) < F(3,4)**10
    def tail(k,u):
        return F(sum(comb(k,j)*3**j for j in range((k+u)//2+1)), 4**k)
    def A(z):
        return 5*tail(2*t,z)+4*sum((5-d)*tail(2*t+d,z) for d in range(1,5))
    menu = sum(comb(40,j) for j in range(4))
    assert (menu-1).bit_length() == 14
    assert 89**2 <= m*m//20 < 90**2
    # 1-H2(1/3)+1/20 = 1+2/3+1/20-log2(3)
    assert 2**(3*52)*3**(3*m) <= 2**(5*m+3*m//20) < 2**(3*53)*3**(3*m)
    assert 2**52*comb(m,128) >= (m+1)*2**m
    base = 380*t+10*(6*g+15)
    cap = base+30*g
    print("lists",menu,"first",base,"maximum",cap)
    assert (base,cap)==(14070,15900)
    charges = {
        "strong": 440*tail(g,0),
        "overflow": comb(40,4)*A(4)**4,
        "local": A(0),
        "true agreement": 12*A(-3)*A(0),
        "false agreement": F(3,8)*4*A(-3),
        "disagreement": 4*A(-5),
    }
    total = F(128,m)+sum(charges.values())
    assert total+F(400,2**22) < F(1,3)
    weak = total + F(1,8)*4*A(-3)
    assert weak > F(1,3)
    for label,v in list(charges.items()) + [("total",total), ("using 1/2",weak)]:
        print(label,"at most", -((-v*10**9)//1),"in 10^9")


if __name__ == "__main__":
    thresholds()
    posterior()
    timing()
    finite()
