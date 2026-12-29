"""Finite checks for the two interfaces left abstract by the truth-table replay."""
from itertools import product
from math import comb


def projection(n):
    # One bit per augmented binary matrix. Both rails of each coefficient
    # are supplied by the test fixture, as required by the projection module.
    m = n+1
    cases = 1 << (m*m)
    mask = (1 << cases)-1
    bits = [mask // ((1 << (1 << i))+1) << (1 << i) for i in range(m*m)]
    inputs = [bits[i:i+m] for i in range(0, m*m, m)]
    gates = 0

    def both(x, y):
        nonlocal gates
        gates += 2
        return x[0] & y[0], x[1] | y[1]

    def either(x, y):
        nonlocal gates
        gates += 2
        return x[0] | y[0], x[1] & y[1]

    def xor(x, y):
        return either(both(x, y[::-1]), both(x[::-1], y))

    pivots = [[(0, mask)]*m for _ in range(m)]
    for row in inputs:
        current = [(a, mask ^ a) for a in row]
        for j, old in enumerate(pivots):
            put = both(current[j], old[j][::-1])
            reduce = both(current[j], old[j])
            pivots[j] = [either(b, both(put, x)) for x, b in zip(current, old)]
            current = [both(put[::-1], xor(x, both(reduce, b)))
                       for x, b in zip(current, old)]
        assert all(x == (0, mask) for x in current)
    assert gates == m*m*(4+14*m)
    assert all(a ^ b == mask for row in pivots for a, b in row)
    rows = [[a for a, _ in row] for row in pivots]
    for j, row in enumerate(rows):
        assert not any(row[:j])
        assert all(not (x & ~row[j]) for x in row)

    # The direct oracle on all full assignments, independent of insertion.
    def valid(matrix, word):
        failed = 0
        for row in matrix:
            parity = row[-1]
            for i, bit in enumerate(row[:-1]):
                if (word >> i) & 1:
                    parity ^= bit
            failed |= parity
        return mask ^ failed

    source = [valid(inputs, x) for x in range(1 << n)]
    for cut in range(n+1):
        for high in range(0, 1 << n, 1 << cut):
            actual = valid(rows[cut:], high)
            want = 0
            for low in range(1 << cut):
                want |= source[high+low]
            assert actual == want
    print("variables, systems, prefix cuts, binary gates:", n, cases, n+1, gates)


def span(points):
    # Independent linear closure after choosing an origin.
    if not points:
        return set()
    base = min(points)
    out = {base}
    for x in points:
        out |= {a ^ x ^ base for a in out}
    return out


def rank(space):
    return max(0, len(space).bit_length()-1)


def signs():
    for d in range(1, 4):
        points = set(range(1 << d))
        planes = [{x for x in points if (x & form).bit_count() % 2 == c}
                  for form in range(1, 1 << d) for c in (0, 1)]
        checks = empty = proper = 0
        for raw in range(1, 1 << len(points)):
            z = {x for x in points if (raw >> x) & 1}
            space = span(z)
            keep = points.copy()
            for H in planes:
                positive = bool(z-H)
                section = space & H
                for rest in range(5):
                    j = rest+rank(space)
                    opposite = bool(section) and rest+rank(section) >= j
                    assert positive != opposite
                    if opposite:
                        keep &= H
                    checks += 1
                    empty += not section
                    proper += bool(section) and section != space
            assert keep == space
        print("dimension, signed tests, empty, proper:", d, checks, empty, proper)


def extremes():
    # For fixed one-bit lists, freeing a single coordinate can change
    # consistency. Each test spans the entire g-rank surplus.
    g = 5
    n = g+1
    count = 0
    for form in range(1, 1 << n):
        for rhs in (0, 1):
            for lists in product(({0}, {1}, {0, 1}), repeat=n):
                r = sum(len(x)-1 for x in lists)
                possible = any(sum(x for i, x in enumerate(word) if form >> i & 1) % 2 == rhs
                               for word in product(*lists))
                for t in range(max(0, r-g), r+1):
                    if possible and t != r:
                        continue
                    # Adversarial answers at every unmatched index. Minimize
                    # contributions on true inputs and maximize them on false.
                    score = 0
                    for local in lists:
                        w = len(local)-1
                        score += max([0]+[j+1 for j in range(min(w, t)+1)
                                         if (possible if j == w else not possible)])
                    assert (score >= t+g+1) == possible
                    count += 1
    print("coupled one-bit decisions with extreme suffixes:", count)


def sharing():
    # Verify the counts and the weighted cost even under unbalanced tie choices.
    trials = 0
    for g in (5, 6, 7):
        for n in range(g, 51):
            bins = [(i+1)*n//g - i*n//g for i in range(g)]
            nodes = mass = 0
            while len(bins) < n:
                b, width = len(bins), max(bins)
                assert b*width <= 3*n
                nodes += comb(b-1, g-1)
                mass += comb(b-1, g-1)*width**4
                bins.remove(width)
                bins.extend([width//2, (width+1)//2])
            assert nodes == comb(n-1, g) and mass <= 3**4*n**g
            trials += 1
    print("weighted refinement counts:", trials)


if __name__ == "__main__":
    for n in range(1, 4):
        projection(n)
    signs()
    extremes()
    sharing()
