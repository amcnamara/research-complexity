"""Finite checks of pin charges, null sections and the product comparison."""
from fractions import Fraction as F
from itertools import product, combinations
from math import cosh, log, prod, sqrt


def normalized(w):
    s = sum(w.values())
    return {x: t/s for x, t in w.items() if t > 0}


def kl(p, q):
    return sum(float(t)*log(float(t/q[x])) for x, t in p.items())


def check(d, r):
    n = d*r
    words = list(product((0, 1), repeat=n))
    blocks = list(product((0, 1), repeat=d))
    def get(x, i):
        return x[d*i:d*i+d]

    def record(x):
        return sum((i+1)*x[i*d] for i in range(r))

    def rest(x, j):
        return sum(x[i*d+1] for i in range(r))*j - 2*sum(x)

    def score(x):
        return 3*sum(prod(get(x, i)) for i in range(r))

    p = normalized({x: F(2)**(score(x)+rest(x, record(x))+x[0]*x[-1]) for x in words})
    # Rivals have hard zero sections.
    q = normalized({x: F(2)**(2*x[1]*x[-1]) for x in words if x[0] == 0})
    common = {x: min(t, q.get(x, 0)) for x, t in p.items() if x in q}
    labels = set(map(record, words))
    levels = {j: [x for x in words if record(x) == j] for j in labels}
    R = {j: normalized({x: F(2)**(score(x)+rest(x, j)) for x in sub})
         for j, sub in levels.items()}
    probs = {j: sum(p[x] for x in sub) for j, sub in levels.items()}
    H = -sum(float(x)*log(float(x)) for x in probs.values())
    defect = sum(float(probs[j])*kl(normalized({x: p[x] for x in sub}), R[j])
                 for j, sub in levels.items())
    assert defect > 0
    full = {}
    for x in words:
        for i in range(r):
            w = [p[x[:i*d]+t+x[(i+1)*d:]] for t in blocks]
            full[x, i] = min(w)/sum(w)
    s = sorted(full.values())[len(full)//2]
    positive = null = zero_q = 0
    for m in range(1, r+1):
        for free in combinations(range(r), m):
            def code(x, free=free):
                return tuple(get(x, i) for i in range(r) if i not in free)

            sections = {}
            for x in words:
                sections.setdefault(code(x), []).append(x)
            tc = du = dq = dr = 0.
            retained = cost = F(0)
            for z, sub in sections.items():
                mass = sum(p[x] for x in sub)
                target = normalized({x: p[x] for x in sub})
                marg = {i: {t: sum(v for x, v in target.items() if get(x, i) == t)
                            for t in blocks} for i in free}
                U = {x: prod(marg[i][get(x, i)] for i in free) for x in sub}
                assert sum(U.values()) == 1
                tc += float(mass)*kl(target, U)
                Q = normalized({x: q[x] for x in sub if x in q})
                zero_q += not Q
                for i in free:
                    g = sum(common.get(x, 0) for x in sub if full[x, i] >= s)
                    retained += g/m
                    cost += g*min(marg[i].values())/m
                    assert min(marg[i].values())*mass >= s*g
                for j in labels:
                    local = normalized({x: t for x, t in R[j].items() if code(x) == z})
                    if not local:
                        null += 1
                        continue
                    positive += 1
                    exponent = 0.
                    for i in free:
                        delta = sum((-1)**(d-sum(t))*log(float(v))
                                    for t, v in marg[i].items())
                        exponent += float(min(marg[i].values()))*(1-1/cosh(
                            (delta-3*log(2))/2))/2**d
                    affinity = sum(sqrt(float(U[x]*t)) for x, t in local.items())
                    assert -2*log(affinity) + 1e-10 >= exponent
                    part = {x: common[x] for x in local if x in common}
                    if part:
                        mu = normalized(part)
                        a = float(sum(part.values()))
                        du += a*kl(mu, U)
                        dr += a*kl(mu, local)
                        dq += a*kl(mu, Q)
            assert cost >= s*retained**2
            assert du <= tc + log(2) + H + 1e-10
            assert dr <= defect + log(2) + 1e-10
            assert dq <= log(2) + H + 1e-10
    print(f"d={d} r={r}: {positive} positive, {null} null target sections, "
          f"{zero_q} null rival sections, KL defect {defect:.6g}")


if __name__ == "__main__":
    check(3, 3)
    check(5, 2)
