"""Exact paired-slack controls. These examples test the algebra only."""
from fractions import Fraction as F
from itertools import combinations


def pair_cost(d, m, t):
    labels = [((), 0)] + [((i,), 0) for i in range(d)]
    labels += [(ij, 0) for ij in combinations(range(d), 2)]
    labels += [(x, j) for j in range(1, m+1) for x in [()] + [(i,) for i in range(d)]]
    n = len(labels)
    h = [F(1, 2)] + [F(1)]*(d-1)
    phi = {(x, j): h[x[0]] if len(x)==1 and j else 0 for x, j in labels}
    phibar = sum(phi.values()) / n
    x = [[(i+j) % 3-1 for i in range(d)] for j in range(m)]
    recon = [[0 for _ in range(d)] for _ in range(m)]
    cost = 0
    original = 0
    for a in range(d):
        old = {(v, j): F(1+int(v==(a,) and j>0)) for v, j in labels}
        avg = sum(old.values()) / n
        plus, minus = {}, {}
        for s in labels:
            base = (t*avg+old[s])/(2*(1+t))
            noise = t*avg*(phi[s]-phibar)/(4*(1+t))
            plus[s], minus[s] = base+noise, base-noise
            assert plus[s]>=0 and minus[s]>=0 and plus[s]+minus[s]==2*base
        assert sum(plus.values())/n == sum(minus.values())/n == avg/2
        def mixed(z, i, j):
            return z[(i,), j]-z[(i,), 0]-z[(), j]+z[(), 0]
        lengths = 0
        weight = 0
        scalars = 0
        for j in range(m):
            eta = (1+t)*x[j][a]
            scalars += eta**2
            for i in range(d):
                mixed_mean = (mixed(plus, i, j+1)+mixed(minus, i, j+1))/2
                assert mixed_mean == F(i==a, 2*(1+t))
                recon[j][i] += 2*eta*mixed_mean
                weight += mixed_mean**2
                lengths += abs(eta*mixed_mean)
        original += 2*scalars*weight
        cost += 2*lengths**2
    assert recon == x and cost <= original
    return cost/(d*m), original/(d*m), d*n


if __name__ == "__main__":
    total = 0
    for d, m in ((2, 3), (4, 4), (7, 8)):
        runs = [pair_cost(d, m, t) for t in (0, 10**6, 10**12)]
        assert len(set(runs)) == 1
        total += sum(r[-1] for r in runs)
    print("paired component checks", total)
