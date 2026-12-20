"""Forward simulator with disagreeing rank-two fits.
Use true prefixes only as offline representative labels. The dictionary
tracking actual emitted words is test bookkeeping outside the simulator.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

letters = "CRDW"
middle = 6
cuts = range(1, middle+2)
eps = F(1,16)
delta = eps/(2*len(cuts))
theta = dict(C=F(0), R=F(0), D=F(1), W=F(1,3))


def row(p):
    return (1-p,p)


def scale(a,x):
    return tuple(a*z for z in x)


def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y,strict=True))/2


def representative(s,t):
    return s+"0"*(t-1)


def audit(k,mode):
    rare = F(1,2**k)
    mu = dict(C=F(1)-3*rare, R=rare, D=rare, W=rare)
    # Counts per letter aggregated over fair intervening bits. Future
    # bits are also fair, so each row distance reduces to its final bit.
    truth = {s:row(theta[s]) for s in letters}
    q, cost, error, weights = {}, {}, {}, {}
    fit_sum = F(0)
    raw = mode == "scaled"
    cap = F(3,2) if raw else F(1)
    for t in reversed(cuts):
        m = mu.copy()
        if t == 2:
            m["R"] = F(0)
            m["C"] += rare
        if t == 3:
            m["R"] *= 4
            m["C"] -= 3*rare
        assert min(m.values()) >= 0 and sum(m.values()) == 1
        alpha = sum(tv(scale(mu[s],truth[s]),scale(m[s],truth[s])) for s in letters)
        fit_sum += alpha
        for s in letters:
            if raw:
                ratio = m[s]/mu[s]
                q[t,s] = scale(ratio if ratio <= 2 else 0,truth[s])
            else:
                q[t,s] = truth[s] if m[s] else truth["D"]
            e = error[t,s] = tv(truth[s],q[t,s])
            future = error.get((t+1,s),0)+cost.get((t+1,s),0)
            cost[t,s] = min(cap,e+future)
        assert sum(mu[s]*error[t,s] for s in letters) <= (1 if raw else 2)*alpha
        for s in letters:
            if raw and t in (2,3):
                mix = {s:F(1)}
            else:
                low = "R" if mode == "blind" and t == 1 else "C"
                high = q[t,s][1]
                if s == "W" and t == 1 and mode != "blind":
                    high += delta
                mix = {a:w for a,w in zip((low,"D"),row(high)) if w}
            assert sum(mix.values()) == 1 and min(mix.values()) > 0
            approx = tuple(sum(w*q[t,a][i] for a,w in mix.items()) for i in (0,1))
            assert tv(q[t,s],approx) <= delta
            charge = sum(w*cost[t,a] for a,w in mix.items())
            if t == 1 and s == "W" and raw and k == 10:
                # A tighter initial interpolation attempt overspends
                # even though the fitted-row tolerance is respected.
                angle = theta[s]+delta/2
                trial = (1-angle)*cost[t,"C"] + angle*cost[t,"D"]
                assert trial > cost[t,s] + delta/2
            if mode != "blind":
                assert charge <= cost[t,s]+delta
            elif t == 1 and s == "C":
                assert charge > cost[t,s]+delta
            weights[t,s] = {representative(a,t):w for a,w in mix.items()}
    assert fit_sum == 4*rare
    # Only the selected representative enters the transition.
    hist = {(s,w):mu[s]*p for s in letters for w,p in weights[1,s].items()}
    mismatch = F(0)
    widths = []
    for t in cuts:
        assert sum(hist.values()) == 1
        states = {w for s in letters for w in weights[t,s]}
        widths.append(len(states))
        assert len(states) <= (4 if raw and t in (2,3) else 2)
        if t == 1:
            mismatch = sum(m for (_,w),m in hist.items() if w[0] == "R")
        nxt = defaultdict(F)
        for (prefix,w),m in hist.items():
            assert w in states
            if t == cuts[-1]:
                for bit,p in zip("01",truth[w[0]]):
                    nxt[prefix+bit] += m*p
            else:
                for bit in "01":
                    for state,p in weights[t+1,w[0]].items():
                        nxt[prefix+bit,state] += m*p/2
        hist = nxt
    assert sum(hist.values()) == 1
    actual = F(0)
    for s,inner,z in product(letters,product("01",repeat=middle),"01"):
        target = mu[s]*truth[s][int(z)]/2**middle
        actual += abs(target-hist[s+"".join(inner)+z])/2
    bound = eps+(2 if raw else 4)*fit_sum
    if mode == "blind":
        assert mismatch > 1-2*rare
        assert actual == 1-F(4,3)*rare > bound
    else:
        assert mismatch == 0 and actual == rare*delta <= bound
    print(k, mode, "widths", widths, "TV", actual, "budget", bound)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for k in (10,20,40):
        for mode in ("blind","normalized","scaled"):
            audit(k,mode)
