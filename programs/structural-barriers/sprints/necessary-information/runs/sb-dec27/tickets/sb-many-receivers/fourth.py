"""Two exact evaluations of the fourth moment before and after zero removal."""
from math import comb, prod
from moments import spaces


def terms(z, s):
    # Integer-valued scores. The transform is divisible by q on these inputs.
    q = len(z)
    assert sum(z) == 0
    signs = [sum(x*(-1)**((a & i).bit_count() % 2) for i, x in enumerate(z))
             for a in range(q)]
    assert all(x % q == 0 for x in signs)
    coeff = [x//q for x in signs]
    v = sum(x*x for x in coeff)
    assert q*v == sum(x*x for x in z)
    four = sum(x**4 for x in z)
    triple = sum(z[i]**2 * z[j] * z[i ^ j] for i in range(q) for j in range(q))
    assert abs(triple) <= q*q*v*v
    return (s*q*four + 3*s*(s-1)*v*v*q*q + 6*s*(s-1)*triple
            + s*(s-1)*(s-3)*sum(x**4 for x in coeff)*q*q)


def values(n, b, remove):
    q = 1 << n
    m = comb(n, b)
    return [q*((1 << b)*comb(n-i.bit_count(), b)-m)
            - remove*(1 << b)*m*(q*(i == 0)-1) for i in range(q)]


def check(n, k):
    q = 1 << n
    rows = [values(n, b, remove) for b in range(k, n) for remove in (0, 1)]
    expected = [terms(row, (1 << k)-1) for row in rows]
    actual = [0]*len(rows)
    size = 0
    for h in range(k+1):
        onto = prod(2**k-2**j for j in range(h))
        mult = 2**(k-h)
        for words in spaces(n, h):
            size += onto
            for j, row in enumerate(rows):
                score = (mult-1)*row[0] + mult*sum(row[w] for w in words)
                actual[j] += onto*score**4
    assert size == q**k
    assert [x*q*q for x in actual] == [size*x for x in expected]
    print(n, k, 'directions formula agrees with image count', len(rows))


if __name__ == "__main__":
    for params in ((5, 2), (6, 3), (7, 4), (8, 4)):
        check(*params)
