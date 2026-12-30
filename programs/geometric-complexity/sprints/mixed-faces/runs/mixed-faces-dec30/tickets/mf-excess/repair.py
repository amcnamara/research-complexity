"""Exact finite checks for the two-anchor comparison."""
from itertools import product

def powers(n):
    return product((0, 1), repeat=n)

def check_columns():
    # m=2, p=2. Each column may be tested on its own.
    matrices = readings = 0
    for weights in product(range(-2, 3), repeat=2):
        minimum = sum(min(w, 0) for w in weights)
        for coeff in product(range(-1, 6), repeat=2):
            good = all(c + sum(x*w for x, w in zip(bits, weights)) >= 0
                       for c in coeff for bits in powers(2))
            assert good == all(c + minimum >= 0 for c in coeff)
            matrices += 1
            if not good:
                continue
            for y in product(range(4), repeat=2):
                for z in product(range(sum(y)+1), repeat=2):
                    value = sum(c*j for c, j in zip(coeff, y)) + sum(w*v for w, v in zip(weights, z))
                    # Global cells replace label allocations.
                    remainder = sum((c+minimum)*j for c, j in zip(coeff, y))
                    remainder += sum(abs(w)*(v if w >= 0 else sum(y)-v)
                                     for w, v in zip(weights, z))
                    assert value == remainder >= 0
                    readings += 1
    return matrices, readings

def intervals():
    count = 0
    # At one pair, use all integer four-cell tables through total 4.
    # Mass units can be divided by their combined total.
    possibilities = [(s, x, y) for s in range(5) for x in range(s+1) for y in range(s+1)]
    for data in product(possibilities, repeat=2):
        tables = []
        for s, x, y in data:
            table = {z for z in range(-1, s+2) if min(z, s-x-y+z, x-z, y-z) >= 0}
            tables.append(table)
        feasible = {a+b for a, b in product(*tables)}
        for z in range(-1, 10):
            cone = 0 <= z <= sum(min(x, y) for s, x, y in data)
            missing = z >= sum(max(0, x+y-s) for s, x, y in data)
            assert (z in feasible) == (cone and missing)
            count += 1
    return count

def anchor_tests():
    # One label, two bits per side. Exhaust a box of affine functions.
    # Any function tight on the two corners loses all left-only terms.
    valid = both = 0
    for c in product((-1, 0, 1), repeat=9):
        def value(x, y):
            readings = (1,) + x + y + tuple(u*v for u in x for v in y)
            return sum(a*b for a, b in zip(c, readings))
        if any(value(x, y) < 0 for x in powers(2) for y in powers(2)):
            continue
        valid += 1
        if value((0, 0), (0, 0)) == 0 and value((1, 1), (0, 0)) == 0:
            both += 1
            assert c[:3] == (0, 0, 0)
            for i in range(2):
                assert c[3+i] + min(c[5+i], 0) + min(c[7+i], 0) >= 0
    return valid, both

if __name__ == "__main__":
    print("valid rows and rows tight at both anchors", anchor_tests())
    print("column tests and aggregate readings", check_columns())
    print("one-pair reconstructions", intervals())
