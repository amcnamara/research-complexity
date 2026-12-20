"""Check retained densities and integer resource splits using exact rationals."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb


def agree(k, labels):
    return F(labels, labels-1+F(4, 3)**k)


def one_site():
    # n=1, two labels. Condition on each fixed valid z and each threshold.
    orders = list(permutations(product(range(4), range(2))))
    for x in range(4):
        for z in range(4):
            if z == x:
                continue
            totals = [[F(0), F(0)] for _ in range(2)]
            for order in orders:
                u, j = next((a,b) for a,b in order if a != x)
                v = next(a for a,b in order if b == j)
                k = int(z == u)
                # Reveal always succeeds. On blank the first hit must be u.
                density = F(2 if v == u else 0) if k else F(1, 2)
                for cut in range(k, 2):
                    totals[cut][0] += density
                    totals[cut][1] += density**2
            for cut in range(2):
                for power in (1, 2):
                    predicted = sum(
                        F(2**k,3)*agree(k,2)*F(2)**((power-1)*(2*k-1))
                        for k in range(cut+1)
                    )
                    assert totals[cut][power-1] / len(orders) == predicted


def finite(n, bits, seed):
    # d*k <= label bits iff 4^k <= 3^k * label count.
    feasible = [(k,p) for p in range(bits+1) for k in range(n+1)
                if 2*k-n <= seed+p and 4**k <= 3**k * 2**(bits-p)]
    k0 = max(k for k,p in feasible)
    paid = max(0, 2*k0-n-seed)
    assert (k0, paid) in feasible
    labels = 2**(bits-paid)
    tables = 2**(seed+paid)
    masses = [F(comb(n,k)*2**k, 3**n) for k in range(n+1)]
    low = [masses[k]*agree(k, labels) for k in range(k0+1)]
    mean = sum(low)
    second = sum(v * F(2)**(2*k-n) for k,v in enumerate(low))
    assert 0 <= sum(masses[:k0+1])-mean <= 4*max(masses)
    assert mean**2 <= second <= tables * F(4,3)*max(masses)
    return paid


if __name__ == "__main__":
    one_site()
    result = [finite(n,b,s) for n in range(1,18)
              for b in range(n+1) for s in range(n+1)]
    assert min(result) == 0 < max(result)
    print("12 valid pairs x 8! orders, two cutoffs and both moments passed.")
    print(len(result), "integer budgets passed, maximum paid bits", max(result))
