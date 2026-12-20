"""Exact controls for weak posterior motion and unnormalized overlap flags."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def tv(a, b):
    return sum(abs(a[x]-b[x]) for x in a.keys() | b.keys())/2


def urn(b, k):
    # b blank sites, b revealed, total input weight supplied.
    # Re-erase a known one. k of the initial blanks are ones.
    n = 2*b
    p, u = F(k, b), F(k+1, b+1)
    assert 0 < p < u < 1
    old = Counter({0: F(b-1, n), p: F(b, n), 1: F(1, n)})
    new = Counter({0: F(b-1, n), u: F(b+1, n)})
    matched = (b*abs(p-u)+1-u)/n
    assert tv(old, new) == F(b+1, n) and matched <= F(2, n)
    # Compute pair TV among distinct blank positions and compare to the
    # corresponding refinement including null conditional cells.
    r = (1-p, p)
    conditional = ((1-F(k, b-1), F(k, b-1)),
                   (1-F(k-1, b-1), F(k-1, b-1)))
    joint = Counter({(i, j): r[i]*conditional[i][j] for i, j in product(range(2), repeat=2)})
    ref = Counter({(i, j): r[i]*r[j] for i, j in joint})
    refine = sum(r[i]*abs(conditional[i][1]-p) for i in range(2))
    assert tv(joint, ref) == refine == 2*p*(1-p)/(b-1)
    assert not any(w < 0 for w in joint.values())
    return tv(old, new), matched


def flag(eps):
    # Good branch sends the baseline input word. Bad branch uses an
    # impossible baseline symbol. At least one baseline is requested.
    # The alternative inputs are independent Bernoulli(eps).
    alpha = F(2, 5)
    row = (1-eps, eps)
    report = {(i, j): F(4 if i == j else 1, 10)
              for i, j in product(range(2), repeat=2)}
    assert sum(report.values()) == 1
    prior = {ij: row[ij[0]]*row[ij[1]] for ij in report}
    sub = {ij: alpha*prior[ij]*report[ij] for ij in report}
    beta = alpha/10
    for ij in report:
        assert beta*prior[ij] <= sub[ij] <= prior[ij]*report[ij]
        assert report[ij] >= beta
    # Input posterior ceases to be independent after flag normalization.
    determinant = sub[0, 0]*sub[1, 1]-sub[1, 0]*sub[0, 1]
    assert determinant > 0
    assert min(sub[k]/prior[k] for k in sub) == beta
    return beta, min(prior.values())


if __name__ == "__main__":
    for b in (4, 128, 2**16):
        for k in (1, b//2):
            print("blanks, ones, empirical TV, matched mean", b, k, *urn(b, k))
    for eps in (F(1, 2), F(1, 97), F(1, 2**30)):
        print("unscaled floor, least input-pair probability", *flag(eps))
