"""Exact finite probability tables and floating information checks for proof.md."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, e, exp, fsum, log, sqrt

TOL = 1e-10


@cache
def channel(s, theta, model):
    if model == "count":
        return tuple(comb(s, y) * theta**y * (1-theta)**(s-y) for y in range(s+1))
    if model == "dilution":
        empty = (1-theta)**s
    else:
        assert model == "post"
        empty = 1-theta if s else F(1)
    return empty, 1-empty


def bern(p):
    return 1-p, p


def kl(p, q):
    return fsum(float(x)*log(x/q[i]) for i, x in enumerate(p) if x)


def near(x, y):
    assert abs(x-y) <= TOL, (x, y)


def deletion():
    cases = 0
    for t in (F(1, 10), F(1, 2), F(9, 10)):
        for s in range(1, 51):
            gamma = t/(1-t)
            ref = channel(s, t, "count")
            true = channel(s-1, t, "count")+(F(0),)
            ratio = tuple(x/y for x, y in zip(true, ref))
            assert all(a == (s-i)/(s*(1-t)) for i, a in enumerate(ratio))
            assert sum(y*(a-1)**2 for y, a in zip(ref, ratio)) == gamma/s
            assert true[-1] == 0 < ref[-1]
            for model in ("count", "dilution", "post"):
                d = kl(channel(s-1, t, model), channel(s, t, model))
                assert s*d <= float(gamma)+TOL
                if model == "post" and s > 1:
                    near(d, 0)
                cases += 1
    print("deletion row cases", cases)


def affinity():
    # Two r-sets share r-h sites. Sum over independent mask counts in three regions.
    cases = 0
    for r in range(1, 11):
        pi = F(1, 2*r)
        for h in range(1, r+1):
            common = channel(r-h, pi, "count")
            split = channel(h, pi, "count")
            witness = 2*common[0]*split[0]*split[1]
            assert witness == F(h, r)*(1-pi)**(r+h-1)
            assert float(witness) >= h/(e*r)
            for theta in (F(1, 5), F(1, 2), F(4, 5)):
                for model in ("count", "dilution", "post"):
                    total = 0.0
                    for i, x in enumerate(common):
                        for j, y in enumerate(split):
                            for l, z in enumerate(split):
                                a = channel(i+j, theta, model)
                                b = channel(i+l, theta, model)
                                total += float(x*y*z)*fsum(sqrt(u*v) for u, v in zip(a, b))
                    assert total <= 1-float(witness)*(1-sqrt(1-theta))+TOL
                    cases += 1
    print("affinity cases", cases)


def batch(masks, j, t):
    """Index j is absent. The value None gives the restored reference."""
    out = {(): F(1)}
    for pool in masks:
        law = channel(len(pool)-int(j in pool), t, "count")
        out = {h+(y,): prob*p for h, prob in out.items() for y, p in enumerate(law)}
    assert sum(out.values()) == 1
    return out


def divergence(dist, ref):
    return fsum(float(p)*log(p/ref[h]) for h, p in dist.items())


def unconfirmed(sites, masks, y):
    return sites.difference(*(pool for pool, a in zip(masks, y) if a == len(pool)))


def named(sites, masks, dist):
    # A diagnostic event. Exactly one index lacks a full-mask certificate.
    prob = Counter()
    for h, p in dist.items():
        left = unconfirmed(sites, masks, h)
        if len(left) == 1:
            prob[next(iter(left))] += p
    assert sum(prob.values()) <= 1
    return prob


def joint(t, n=4):
    sites = frozenset(range(n))
    gamma = float(t/(1-t))
    first = (frozenset((0, 1)), frozenset((1, 2)), frozenset((3,)), frozenset())
    laws = [batch(first, j, t) for j in range(n)]
    restored = batch(first, None, t)
    mix = {h: sum(d.get(h, 0) for d in laws)/n for h in restored}
    assert sum(mix.values()) == 1
    info = fsum(divergence(d, mix) for d in laws)/n
    cost = fsum(divergence(d, restored) for d in laws)/n
    near(cost, info + fsum(float(p)*log(p/restored[h]) for h, p in mix.items() if p))
    assert cost <= gamma*len(first)/n+TOL
    size = cover = success = length = F(0)
    lengths = set()
    histories = 0
    for h, p in mix.items():
        if not p:
            continue
        histories += 1
        weights = [d.get(h, 0)/(n*p) for d in laws]
        assert sum(weights) == 1
        left = unconfirmed(sites, first, h)
        second = [frozenset((i,)) for i in sorted(left)] if len(left) >= 2 else []
        if len(left) > 2:
            second.append(left)
        lengths.add(len(second))
        length += p*len(second)
        qlaw = batch(second, None, t)
        q = named(left, second, qlaw)
        total_d = 0
        L = []
        for j in range(n):
            law = batch(second, j, t)
            a = named(left, second, law)[j]
            d = divergence(law, qlaw)
            assert kl(bern(a), bern(q[j])) <= d+TOL
            total_d += d
            success += p*weights[j]*a
            if a >= F(1, 3):
                L.append(j)
                cover += p*weights[j]
        size += p*len(L)
        assert total_d <= gamma*len(second)+TOL
        # Use a threshold with positive divergence charge even at this toy size.
        cut = 4
        assert len(L) <= exp(cut)*float(sum(q.values())) + total_d/(cut/3-log(2))+TOL
    assert len(lengths) >= 2
    assert success <= F(1, 3)+F(2, 3)*cover
    assert kl(bern(cover), bern(size/n)) <= info+TOL
    if success >= F(2, 3):
        assert cover >= F(1, 2)
        assert float(size/n) >= exp(-2*info)/4-TOL
    print(f"theta={t} histories={histories} lengths={sorted(lengths)} "
          f"EM2={float(length):.5f} success={float(success):.5f} "
          f"coverage={float(cover):.5f} I1={info:.5f}")


def list_at_scale():
    # In the one-deletion family query every candidate twice at theta=1/2.
    # The unconfirmed set U includes the deletion and Bin(N-1,1/4) other sites.
    # In batch two repeat every unresolved singleton b times. The diagnostic
    # event singles out j if and only if j alone is still unconfirmed.
    n, b = 4096, 12
    den = 4**(n-1)
    term = 3**(n-1)
    norm = 0
    miss = F(1, 2**b)
    info = length = size = cover = success = 0.0
    for u in range(1, n+1):
        norm += term
        w = term/den
        info += w*log(n/u)
        m = b*u if u > 1 else 0
        length += w*m
        p = (1-float(miss))**(u-1)
        q = float(miss)*p if u > 1 else 1.0
        assert u*q <= 1+TOL
        success += w*p
        if p >= 1/3:
            size += w*u
            cover += w
            if q < 1/sqrt(n):
                assert log(n)/12 <= kl(bern(p), bern(q))+TOL
                assert kl(bern(p), bern(q)) <= b*log(2)+TOL
            assert u <= sqrt(n)+12*m/log(n)
        if u < n:
            term, rem = divmod(term*(n-u), 3*u)
            assert rem == 0
    assert norm == den
    assert success >= 2/3 and cover >= 1/2
    assert size >= n*exp(-2*info)/4
    assert info <= 2
    assert sqrt(n)+12*length/log(n) >= n*exp(-4)/4
    print(f"N={n} I1={info:.6f} EM2={length:.6f} "
          f"coverage={cover:.6f} success={success:.6f}")


def failure_control():
    # Reusing (2) across rounds would be false. In the known candidate set,
    # singleton repetitions until all k present sites have hit cost at most
    # 2k/theta in expectation. The deletion is then known exactly.
    k, t = 1024, F(1, 2)
    wrong_cap = float(t/(1-t) * (2*k/t)/(k+1))
    assert log(k+1) > wrong_cap
    print(f"full adaptation: exact information={log(k+1):.6f} "
          f"invalid single-batch bound={wrong_cap:.6f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    deletion()
    affinity()
    for theta in (F(1, 5), F(1, 2), F(4, 5)):
        joint(theta)
    list_at_scale()
    failure_control()
