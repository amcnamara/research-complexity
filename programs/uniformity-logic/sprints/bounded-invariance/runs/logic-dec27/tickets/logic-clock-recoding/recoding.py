"""Finite checks of the recoding formulas. No machine simulation is assumed."""
from itertools import product


def timer(z, depth):
    n = z + 2
    return 7*n + 4 + (7*n+3)*sum(n**j for j in range(depth))


def fill(j, p=5):
    # Illustrative width parameter, not a compiled instruction width.
    return 2**(4*p) * (j+1)**(p+2)


def route(n, start, bits):
    rank = 0
    hits = []
    values = []
    for i, bit in enumerate(bits, start):
        value = 4*n*n + 2*n*rank + (2*n if bit else i+1)
        values.append(value)
        if bit:
            hits.append(value)
            rank += 1
    assert all(a < b for a, b in zip(values, values[1:]))
    assert 4*n*n < min(values) <= max(values) <= 6*n*n < 4*n**4
    assert hits == [4*n*n + 2*n*s for s in range(1, sum(bits)+1)]


def blocks():
    cases = 0
    for k in (1, 2, 4):
        n = 2**k
        first = 0 if k == 1 else 2**(k//2)
        for bits in product((0, 1), repeat=n-first):
            route(n, first, bits)
            cases += 1
    return cases


def encodings():
    seen = {}
    for a in range(1, 8):
        for r in range(11):
            k = 2**r
            for j in range(k+1):
                address = 2**a * (2*(2*k+j)+1)
                assert address not in seen
                seen[address] = (a, k, j)
                low = (address & -address).bit_length()-1
                v = address >> (low+1)
                power = 1 << (v.bit_length()-2)
                assert (low, power, v-2*power) == (a, k, j)
    return len(seen)


def lower_tests():
    pairs = 0
    for k in range(1, 10):
        cap = 2**k-1
        for c in range(cap+1):
            assert [x for x in range(cap+1) if x <= c and cap-x <= cap-c] == [c]
            pairs += 1
    return pairs


def separated():
    cases = 0
    for d in range(1, 7):
        Q = 1 << (3*d).bit_length()
        assert Q > 3*d >= Q//2
        for k in (1, 2, 4, 8):
            for q in (k, Q*k):
                lo, hi = 2**q, 2**(q+1)-1
                assert lo <= (lo+2)**d-1 <= (hi+2)**d-1 < 2**(Q*q)
                cases += 1
    # A new maximum can first become visible late.
    def f(z):
        return z if z < 5 else (z+2)**3 - 1

    def estimate(q):
        d = 1
        for z in range(q+1):
            if f(z)+9 > q:
                continue
            while f(z) >= (z+2)**d:
                d += 1
        return d

    assert [estimate(q) for q in (1, 350, 351, 400, 800)] == [1, 1, 3, 3, 3]
    return cases


def long_gaps():
    cases = 0
    P = [timer(z, 2) for z in range(9)]
    for bits in product((0, 1), repeat=8):
        omit = {P[z]+1 for z, bit in enumerate(bits) if not bit}
        F = [j for j in range(P[-1]+2) if j not in omit]
        source = [P[z]-z+sum(bits[:z]) for z in range(9)]
        assert [fill(F[s]) for s in source] == [fill(p) for p in P]
        assert all(fill(i)+2 < fill(j) for i, j in zip(F, F[1:]))
        for z, h in enumerate(bits):
            assert source[z+1]-source[z] == P[z+1]-P[z]-1+h
            assert (P[z]+1 in F) == bool(h)
            # Incorrect rank can pass a lower-only test, even at a hit.
            a = source[z]
            for guess in (a-1, a, a+1):
                left = sum(s <= guess for s in source) >= z+1
                right = sum(j < P[z] for j in F) >= guess
                assert right == (guess <= a)
                assert (left and right) == (guess == a)
            p = P[z]
            points = [fill(p-1), fill(p)-h, fill(p)+1-h, fill(p+2)]
            assert points == sorted(set(points)) and points[1+h] == fill(p)
        cases += 1
    return cases


if __name__ == "__main__":
    print("blocks", blocks(), "addresses", encodings(), "paired counts", lower_tests())
    print("intervals", separated(), "hole and shift patterns", long_gaps())
