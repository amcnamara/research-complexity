"""Finite checks of the two adversarial set calculations."""
from itertools import combinations
from math import ceil, comb, log
from random import Random


def groups():
    # Each first name can be extended by its two cyclic successors,
    # with both maps identically zero. All rows are then legal.
    n, m, envelope = 16, 256, 2
    k, f = m-n, ceil(m**0.6)
    count = int(k*log(k/(2*f)) / -log(1-1/(2*envelope)))
    rng = Random(189)
    parts = [[] for _ in range(2*envelope)]
    for i in range(count):
        parts[rng.randrange(len(parts))].append(i)
    covered = sorted(parts, key=len, reverse=True)[:envelope]
    assert sum(map(len, covered))*2 >= count
    alphabet = list(range(k))
    least = k
    for row in range(2*k):
        # Include fields copying the same label over rows and fields
        # severely biased toward a small set.
        names = [i % k for i in range(count)]
        if row % 3:
            rng.shuffle(names)
        if row % 3 == 2:
            names = [x % 12 for x in names]
        for part in parts:
            missing = set(alphabet).difference(names[i] for i in part)
            assert len(missing) >= f
            least = min(least, len(missing))
            assert all(names[i] not in missing for i in part)
    print("indices, records, required omissions, minimum, marked",
          count, 2*k, f, least, sum(map(len, covered)))


def narrow():
    k, f, envelope = 17, 3, 16
    narrow_cases = 0
    choices = list(map(set, combinations(range(k), f)))
    for u in range(1, k+1):
        used = set(range(u))
        actual = sum(used.isdisjoint(x) for x in choices)
        assert actual == comb(k-u, f)
        misses = len(choices)-actual
        p = actual/len(choices)
        exact = (len(choices)**envelope-misses**envelope)/len(choices)**envelope
        assert abs(exact-(1-(1-p)**envelope)) < 1e-14
        if u <= k*log(2*envelope)/(8*f):
            narrow_cases += 1
            assert exact > 0.5
    assert narrow_cases >= 2
    print("fixed-set avoidance, support sizes, forbidden sets", k, len(choices))


def joined():
    # The pair of tests accepts iff every position that appears as
    # an input has a first successor name in a predetermined set.
    # Count by permitted labels, then by exact used sets via inversion.
    from itertools import product
    for k in (3, 4, 5):
        h = {0}
        all_labels = set(range(k))
        exact = {}
        for size in range(k+1):
            for entry in combinations(range(k), size):
                t = frozenset(entry)
                valid = 0
                for a in range(size+1):
                    for sub in combinations(entry, a):
                        per = a*(a-1)*(a-2) if a >= 3 else 0
                        limited = len(h.intersection(sub))*(a-1)*(a-2) if a >= 3 else 0
                        valid += (-1)**(size-a) * per**(2*k-size) * limited**size
                assert valid >= 0
                exact[t] = valid
        if k == 3:
            # Distinct orders matter even with irrelevant truth arguments.
            from itertools import permutations
            tally = 0
            for rows in product(tuple(permutations(all_labels)), repeat=2*k):
                used = set().union(*rows)
                tally += all(rows[c][0] in h for c in used)
            assert sum(exact.values()) == tally
        print("joint test, k and acceptable ordered wirings", k, sum(exact.values()))


if __name__ == "__main__":
    groups()
    narrow()
    joined()
