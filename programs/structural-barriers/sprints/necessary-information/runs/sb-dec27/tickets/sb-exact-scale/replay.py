"""Finite checks of the construction, averaging identities and constants.
From this directory run python3 -B replay.py. No external dependencies.
"""

from fractions import Fraction as F
from itertools import permutations, product


def subsets(mask):
    value = mask
    while True:
        yield value
        if value == 0:
            break
        value = (value - 1) & mask


def check_domain():
    # Scale down to five points, two rows and two columns. Each injection
    # leaves one possible dummy. Test both choices of its availability.
    n, t, m = 5, 2, 2
    points = [1 << i for i in range(n)]
    keys = []
    for cells in permutations(points, t*m):
        spare = ((1 << n)-1) ^ sum(cells)
        for dummy in (0, spare):
            keys.append((cells, dummy))
    total = equal = padded = crossed = 0
    seen = set()
    for cells, dummy in keys:
        for word in product(range(m), repeat=t):
            hit = sum(cells[m*i+x] for i, x in enumerate(word))
            seen.add(hit)
            for row, gap in keys:
                match = (cells, dummy) == (row, gap)
                for u in range(t):
                    a = row[m*u:m*(u+1)]
                    for j in range(m):
                        for padding in subsets(gap):
                            z = a[j] | padding
                            if not hit & z:
                                continue
                            assert [k for k in range(m) if a[k] & z] == [j]
                            if match:
                                assert j == word[u]
                            for table in product((0, 1), repeat=m):
                                total += 1
                                equal += match
                                padded += match and bool(padding)
                                true = match and table[word[u]]
                                # The exact report is true. Check both outcomes
                                # of the color comparison for the other two maps.
                                positive = sum(a[k] for k in range(m) if table[k])
                                first_on_equal = table[j]
                                chain_on_equal = bool(positive & z)
                                assert chain_on_equal == first_on_equal
                                if match:
                                    assert chain_on_equal == true
                                else:
                                    assert not true
                                    crossed += chain_on_equal != true
    assert len(seen) == n*(n-1)//2 and equal and padded and crossed
    cyclic = [sum(points[(i+j) % n] for j in range(t)) for i in range(n)]
    assert all(cyclic[i] in seen and cyclic[i] & points[i] for i in range(n))
    assert all(not (cyclic[i] & points[j] and cyclic[j] & points[i])
               for i in range(n) for j in range(i))
    print("placements, legal, equal, equal padded, vulnerable mismatches",
          len(keys), total, equal, padded, crossed)


def check_effects():
    n = 3
    size = 1 << n
    masks = range(size)
    bits = [1 << i for i in range(n)]
    identities = 0
    energies = []
    for fun in product((-1, 1), repeat=size):
        norms = []
        for dummy in masks:
            def derivative(i, b):
                mask = dummy & b
                return fun[mask | i] - fun[mask & ~i]

            inside = outside = 0
            for i in bits:
                effects = [derivative(i, b) for b in masks]
                scaled = sum(effects)
                omitted = sum(effects[b] * effects[c] for b in masks for c in masks
                              if not (b | c) & i)
                assert scaled**2 == 4*omitted
                if dummy & i:
                    inside += scaled**2
                    assert scaled == 2*sum((1 if b & i else -1)*fun[b & dummy] for b in masks)
                else:
                    outside += scaled**2
                identities += 1
            assert inside <= 4*size**2
            norms.append(outside)
        # The singleton-menu case is exact and nonvacuous even at n=3.
        assert sum(norms) <= 4*size**3
        energies.append(norms)
    # Choose the best member after seeing the dummy set. On three points
    # two functions do better than one, but fail to exceed four.
    peak = max(sum(max(x, y) for x, y in zip(a, b, strict=True))
               for a in energies for b in energies)
    one = F(max(map(sum, energies)), size**3)
    two = F(peak, size**3)
    all_functions = F(sum(map(max, zip(*energies))), size**3)
    assert (one, two, all_functions) == (F(5, 2), F(121, 32), 6)
    # The three tests of whether the subset hits a particular pair
    # give an explicit adaptive choice with mean outside energy > 4.
    family = [sum(1 << (size-1-b) for b in masks if b & (size-1-i)) for i in bits]
    three = F(sum(max(energies[h][d] for h in family) for d in masks), size**3)
    assert three == F(35, 8) > 4
    print("two-view identities, one, two, example three, all",
          identities, one, two, three, all_functions)


def check_constants():
    for n in range(25, 103):
        h = n//2
        collision = F(h*(h-1)+(n-h)*(n-h-1), n*(n-1))
        assert collision == (F(n-2, 2*(n-1)) if n % 2 == 0 else F(n-1, 2*n))
        acceptance = F(2, 3)+F(1, 12*n)
        assert 1-acceptance < F(1, 3) and collision*acceptance < F(1, 3)
        assert F(3, 4)**2/2 > F(1, 4)+F(3, 4*n)
    # At a=512 the monotone estimates in verification.md suffice.
    a = 512
    m = 2**a
    t = a*m
    n = 4*t*m
    assert F(2, 256) < F(3, 32)**2
    assert F(12 * 2**(a//4), n) < F(1, 2**(a//4))
    assert 48**2 * F(2*t, 256*n) < F(3**2, m)
    assert F(11, 8)-F(a, 256) == -F(5, 8)
    assert F(5*m, 8) >= a
    bound = F(6, 32) + F(4, 2**(a//4)) + F(1, m) + F(1, 2**(a//2))
    assert bound < F(1, 5) < F(1, 3)
    print("first alphabet and explicit large-parameter bounds passed")



def check_report():
    # Test (3) of report.md for one row. Two possible decoders from
    # explicit families, then every table-dependent choice of the decoder.
    signs = list(product((-1, 1), repeat=2))
    decoders = list(product((-1, 1), repeat=8))
    selections = list(product((0, 1), repeat=4))
    count = 0
    # D is the third point. J consists of the first two points.
    def row(d):
        return [F(d[i]+d[i | 4], 2) for i in (0, 1, 2)]

    for index, d in enumerate(decoders):
        for other in (index ^ 255, (index * 107 + 29) % 256):
            family = [row(d), row(decoders[other])]
            energy = max(sum((w[j+1] - w[0])**2 for j in range(2)) for w in family)
            for selection in selections:
                scores = [sum(v[j]*family[b][j+1] for v, b in
                              zip(signs, selection, strict=True))/4 for j in range(2)]
                assert sum(x*x for x in scores) <= 2*(1+energy)
                count += 1

    # Verify the prefix length estimate before saturation, including
    # the cost of the placement check and the interval rounding.
    prices = 0
    for a in range(1, 257):
        m = 1 << a
        t = m*a
        k = min(t, (t+2)//3 + 1)
        assert F(k, t) - F(1, 2*t) >= F(1, 3)
        for ell in range(a):
            # The bound is tightest at the last p that uses ell bits.
            p = 2+k*(ell+1)-1
            assert (p-2)//k == ell
            assert 3*p-ell*t <= t+6+(3*k-t)*a
            assert t+6+(3*k-t)*a <= 7*t
            prices += 1
    print("row selection, prefix bounds", count, prices)


if __name__ == "__main__":
    check_domain()
    check_effects()
    check_constants()
    check_report()
