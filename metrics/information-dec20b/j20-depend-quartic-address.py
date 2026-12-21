"""Exact finite checks of the logarithmic inverse heat equation and four-spin bounds."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod
from random import Random


def add(a, b, c=1):
    out = a.copy()
    for e, v in b.items():
        out[e] = out.get(e, 0) + c*v
        if not out[e]:
            del out[e]
    return out


def mul(a, b):
    out = {}
    for e, v in a.items():
        for h, w in b.items():
            k = tuple(x+y for x, y in zip(e, h))
            out[k] = out.get(k, 0) + v*w
    return {k: v for k, v in out.items() if v}


def deriv(a, i):
    return {e[:i]+(e[i]-1,)+e[i+1:]: v*e[i] for e, v in a.items() if e[i]}


def inverse(a):
    """Imaginary Gaussian moments. Time exponent is the initial coordinate."""
    out = {}
    for e, v in a.items():
        assert not e[0]
        for r in product(*(range(k//2+1) for k in e[1:])):
            idx = (sum(r),) + tuple(k-2*j for k, j in zip(e[1:], r))
            scalar = prod(Q(factorial(k), factorial(k-2*j)*factorial(j)*(-2)**j)
                          for k, j in zip(e[1:], r))
            out[idx] = out.get(idx, 0) + v*scalar
    return {k: v for k, v in out.items() if v}


def check_log(f, degree):
    # Construct the inverse of exp(lambda F) termwise, then take the formal log.
    # The proof runs in the reverse direction, using only the log equation.
    m = len(next(iter(f)))
    one = {(0,)*m: Q(1)}
    power = one
    b = [{}]
    p = [one]
    count = 0
    for k in range(1, degree+1):
        power = mul(power, f)
        p.append(inverse({e: Q(v, factorial(k)) for e, v in power.items()}))
        x = p[k]
        for j in range(1, k):
            x = add(x, mul(b[j], p[k-j]), -Q(j, k))
        b.append(x)
        assert all(sum(e[1:]) <= 2*k+2 and e[0] >= k-1 for e in x)
        assert {e: v for e, v in x.items() if not e[0]} == (f if k == 1 else {})
        residual = deriv(x, 0)
        for i in range(1, m):
            residual = add(residual, deriv(deriv(x, i), i), Q(1, 2))
            for j in range(1, k):
                residual = add(residual, mul(deriv(b[j], i), deriv(b[k-j], i)), Q(1, 2))
        assert not residual
        count += len(x)
    return count


def moments():
    observations = 0
    for n in range(4, 13):
        for x in product([-1, 1], repeat=n):
            r = sum(x)
            e = sum(prod(w) for w in combinations(x, 4))
            assert 24*e == r**4-(6*n-8)*r**2+3*n*(n-2)
            observations += 1
    return observations


def product_bounds():
    rng = Random(1845)
    n = 6
    words = list(product([-1, 1], repeat=n))
    tensor = {e: rng.randrange(-9, 10) for e in combinations(range(n), 4)}

    def energy(y):
        return sum(v*prod(y[i] for i in e) for e, v in tensor.items())

    def gradient_squared(y):
        return sum(sum(v*prod(y[i] for i in e if i != j)
                       for e, v in tensor.items() if j in e)**2 for j in range(n))

    table = [(w, energy(w), gradient_squared(w)) for w in words]
    for _ in range(90):
        b = [Q(rng.randrange(-3, 4), 3) for _ in range(n)]
        weights = [prod((1+a*c)/2 for a, c in zip(b, x)) for x in words]
        avg = sum(p*f for p, (_, f, _) in zip(weights, table))
        assert avg == energy(b)
        assert sum(p*(f-avg)**2 for p, (_, f, _) in zip(weights, table)) <= sum(
            p*g for p, (_, _, g) in zip(weights, table))
        assert 2**n * sum(p*p for p in weights) == prod(1+a*a for a in b)
    return len(table)*90


if __name__ == "__main__":
    print("inverse log coefficients, diagonal signs",
          check_log({(0, 4, 0): 2, (0, 0, 4): -3, (0, 3, 1): -1, (0, 1, 3): 2}, 7))
    print("inverse log coefficients, distinct sites", check_log({(0, 1, 1, 1, 1): 1}, 6))
    print("distinct quadruple expansions", moments())
    print("product atoms", product_bounds())
