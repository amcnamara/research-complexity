"""Finite tests of the singleton degree argument inside the path span."""
from itertools import product
from random import Random

def check(d, funcs, gate):
    # Function bit i is the coefficient on the monomial with support mask i.
    def evaluate(f):
        u = v = 0
        while f:
            if f & 1:
                v ^= monomials[d][u]
            f >>= 1
            u += 1
        return v
    def degree(f):
        return max((j.bit_count() for j in range(f.bit_length()) if (f >> j) & 1), default=0)
    def linear(f):
        return f & sum(1 << j for j in range(1 << d) if j.bit_count() < 2)
    # Each defining equation is zero at the origin and all unit vectors.
    assert all(linear(f) == 0 for f in funcs)
    assert gate & 1
    solutions = (1 << (1 << d))-1
    basis = {}
    costs = []
    chosen = solutions
    for f in funcs:
        solutions &= ~evaluate(f)
        row = f
        while row:
            i = row.bit_length()-1
            if i in basis:
                row ^= basis[i]
            else:
                basis[i] = row
                costs.append(degree(f))
                chosen &= ~evaluate(f)
                break
    assert solutions == chosen
    if solutions & evaluate(gate) != 1:
        return 0
    assert d <= degree(gate) + sum(costs)
    assert d <= (1+len(basis))*max([degree(gate), *costs])
    return 1

def masks(d):
    return [sum(1 << x for x in range(1 << d) if x & t == t)
            for t in range(1 << d)]

def trials():
    exact = total = 0
    for d in (1,2,3):
        eqs = [f for f in range(1 << (1 << d))
               if all(not (f >> j & 1) for j in range(1 << d) if j.bit_count() < 2)]
        for f,h in product(eqs, repeat=2):
            for g in range(1, 1 << (1 << d), 2):
                exact += check(d,[f,h,f^h],g)
                total += 1
    rng = Random(123)
    larger = 0
    for d in range(4,9):
        for _ in range(80):
            # Impose all pair monomials, up to a change of basis.
            funcs = [1 << j for j in range(1 << d) if j.bit_count() == 2]
            for _ in range(3*len(funcs)):
                i,j = rng.sample(range(len(funcs)),2)
                funcs[i] ^= funcs[j]
            g = 1 + sum(1 << (1 << i) for i in range(d))
            assert check(d,funcs,g)
            larger += 1
    return total, exact, larger

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    monomials = {d:masks(d) for d in range(1,9)}
    print("small families, singleton intersections, larger cases", *trials())
