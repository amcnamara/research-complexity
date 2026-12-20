"""Exact checks for the alternative analytic transfer and local interpolation."""
from fractions import Fraction as F
from math import comb, prod, factorial
from random import Random


def choose(a, k):
    return prod(a-r for r in range(k))/F(factorial(k))


def centered(n, p, r):
    return sum(comb(r, k)*(-p)**(r-k)*choose(n*p, k)/comb(n, k) for k in range(r+1))


def generating(n, p, r):
    return sum(choose(n*p, k)*choose(n*(1-p), r-k)*(1-p)**k*(-p)**(r-k)
               for k in range(r+1))/comb(n, r)


def shells():
    count = 0
    for n in (1, 3, 5, 10, 14):
        for k in range(-1, 2*n+2):
            p = F(k, 2*n)
            for r in range(n+1):
                assert generating(n, p, r) == centered(n, p, r)
                count += 1
    return count


def discrete():
    rng = Random(357)
    count = 0
    for n in (6, 22, 71):
        for r in range(1, min(n, 11)):
            for _ in range(4):
                x = [rng.randrange(-1000, 1001) for _ in range(n)]
                diff = x
                coeff = []
                for _ in range(r):
                    coeff.append(diff[0])
                    diff = [b-a for a, b in zip(diff, diff[1:])]
                for i in range(n):
                    predicted = sum(a*comb(i, j) for j, a in enumerate(coeff))
                    remainder = sum(comb(i-1-j, r-1)*diff[j] for j in range(i-r+1))
                    assert x[i] == predicted+remainder
                    assert abs(remainder) <= comb(i, r)*max(map(abs, diff))
                    count += 1
    return count


def adversary(n):
    # One site can delete a one. The alternating input cancels everywhere
    # except the far endpoint without the bit.
    total = n+n//10
    vec = [(-1)**i*comb(total, i) for i in range(n+1)]+[0]
    image = [(total-i)*vec[i]+(i+1)*vec[i+1] for i in range(n+1)]
    assert not any(image[:-1])
    assert image[-1] != 0
    # A paired record with mean sign measuring that site. At each k the
    # joint masses split between keep-1 and the rest.
    bit = [2*(total-n)*i*vec[i]-n*image[i] for i in range(n+1)]
    assert max(map(abs, bit)) >= (total-n)*n*max(map(abs, vec))
    return F(abs(image[-1]), total*max(map(abs, vec)))


if __name__ == "__main__":
    print("centered coefficients", shells(), "Newton remainders", discrete())
    for n in (40, 80, 160, 320):
        print(n, "unassisted max ratio", float(adversary(n)))
