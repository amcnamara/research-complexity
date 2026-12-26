"""Test bounded additions and promise-only odd cuts in sparse.md."""
from itertools import product


def caps():
    tested = exact = 0
    for m in range(2, 17):
        for c in range(1, m+1):
            for t in range(1, 8):
                for reserve in range(t*m+2):
                    a = m // c
                    g = min(t*a, reserve // c)
                    visits = [i // a for i in range(g)]
                    assert all(i < t and visits.count(i) <= a for i in visits)
                    assert (g+1)*c > reserve or g+1 > t*a
                    assert g*c <= reserve
                    exact += g*c == reserve
                    tested += 1
    return tested, exact


def paths():
    # Two three-bit seeds. A true support has at least two ones in one
    # seed. Reserve four, cost cap two, one visit per seed. This small
    # predicate tests the logic only, with no asymptotic hardness.
    size = int.bit_count

    def label(x):
        return max(size(x & 7), size(x >> 3)) >= 2

    images = (3, 5, 6)
    # Union of two independent fair masks, multiplicity per support.
    mass = {z: 3**size(z) for z in range(8)}
    assert sum(mass.values()) == 64
    cases = good = trunc = cuts = 0
    for weights in product(range(3), repeat=6):
        def rank(x):
            assert size(x) <= 4
            return (bonus and size(x) >= 2) + sum(c for i, c in enumerate(weights) if (x >> i) & 1)

        def accepts(x, old):
            # Extend the comparison by one above the promise.
            # Do not evaluate the promised rank there.
            if size(x) > 4:
                return True
            return 2 * rank(x) + label(x) >= 2 * old + 1

        for bonus in (False, True):
            worst = 0
            for old, shift in [(0, 0)] + [(a, 3) for a in range(8) if size(a) <= 2]:
                def check(z):
                    return accepts(old | (z << shift), rank(old))

                assert all(check(z) for z in images)
                worst = max(worst, sum(mass[z] for z in mass if not check(z)))
                cuts += 1
            bad = endpoint = large = 0
            for a, b in product(mass, repeat=2):
                x = a | (b << 3)
                weight = mass[a] * mass[b]
                endpoint += weight * label(x)
                large += weight * ((size(a) > 2) + (size(b) > 2))
                cases += 1
                trunc += size(x) > 4
                if (max(size(a), size(b)) > 2 or label(x)
                        or not accepts(a, rank(0))
                        or not accepts(x, rank(a))):
                    bad += weight
                else:
                    assert rank(x) >= rank(a)+1 >= rank(0)+2
                    good += 1
            assert bad <= endpoint + large + 2*64*worst
    assert good and trunc
    return cases, cuts, good, trunc


if __name__ == "__main__":
    print("schedules, tight", *caps())
    print("paths, cuts, good, past promise", *paths())
