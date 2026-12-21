"""Exact comparison of terminal run recursions with the signed realization."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

n, limit = 100000, 8
lam, c = F(99, 100), F(199, 200)
a = F(n-1, n)
gamma = lam/c
assert gamma/(1-gamma) <= n*(1-c)
assert gamma/(1-gamma)**2 <= n*c/2


def data(rank, side):
    k = 2*rank-3
    atoms = {a**(j+1): F(comb(k, j), n*2**(k-1))/a**(j+1)
             for j in range(side, k+1, 2)}
    atoms[F()] = 1 - sum(atoms.values())
    assert min(atoms.values()) > 0 and len(atoms) == rank
    det = prod(atoms.values())*prod((x-y)**2 for x, y in combinations(atoms, 2))
    assert det > 0
    moment = [sum(p*x**j for x, p in atoms.items()) for j in range(limit+1)]
    return {x: x*w for x, w in atoms.items() if x}, moment


def compare(rank, side):
    weights, moment = data(rank, side)
    # q_t is the noisy density. z is scaled by beta times the site weight vector.
    values = {}
    def extend(path, densities, z):
        if len(path) == limit:
            return
        prev = densities[-1]
        for y in (-1, 1):
            word = path+(y,)
            direct = prev + y*lam*sum(weights[x]*z[x] for x in z)
            new = {x: prev+y*lam*x*z[x] for x in z}
            tail = F(1)
            q = prev
            for h, last in enumerate(reversed(word), 1):
                tail *= last*lam
                q += tail*moment[h]*densities[max(0, len(word)-h-1)]
            assert q == direct and q/prev >= c
            values[word] = q/prev
            extend(word, densities+[q], new)
    extend((), [F(1)], {x:F(1) for x in weights})
    return values


if __name__ == "__main__":
    for r in (3, 4, 5):
        left, right = [compare(r, i) for i in (0, 1)]
        k = 2*r-3
        delta = max(abs(left[w]-right[w]) for w in left)
        direct = sum(gamma**h*h**k for h in range(1, limit+1))/n**(k+1)
        assert 0 < delta <= 2*direct
        print("r, history updates, power", r, 2*len(left), 2*k+1)
    eps = F(1, 10**8)
    sep = F(3, 1000)
    assert F(1, 40)*F(3, 5)**4 > sep
    assert sep**2/40 > 2*eps
    assert F(1, 16*11**5) > 2*eps
