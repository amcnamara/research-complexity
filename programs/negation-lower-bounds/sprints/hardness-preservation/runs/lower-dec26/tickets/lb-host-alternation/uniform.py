"""Check the symmetric transition on nested sets and biased column sums."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def transition(m, p, k, base, witnesses):
    # Two levels of a permutation chain, represented by sets. These pairs
    # all have the same number of completions to a full chain.
    def mask(it):
        return sum(1 << i for i in it)

    def bits(s):
        return [i for i in range(m) if s & (1 << i)]

    def good(x):
        return any(x & w == w for w in witnesses)

    alpha = Fraction(1, p-k)
    beta = Fraction(1, m-p)
    steps = Counter()
    hit = Counter()
    tests = Counter()
    layer = [mask(a) for a in combinations(range(m), p)]
    chains = [(mask(a), x) for x in layer for a in combinations(bits(x), base)]
    truth = [(a, x) for a, x in chains if good(a)]
    assert truth
    if base == k:
        assert len(truth) < len(chains)
    for a, x in chains:
        for y in layer:
            loss, gain = bits(x & ~y), bits(y & ~x)
            j = len(loss)
            mass = (alpha*beta)**j * (1-alpha)**(p-j) * (1-beta)**(m-p-j)
            for new in permutations(gain):
                b = (a & y) | mask(v for u, v in zip(loss, new) if a & (1 << u))
                assert b & y == b and b.bit_count() == base
                steps[a, x, b, y] += mass/factorial(j)
                tests["swaps"] += 1
            if good(a):
                # Upper bound via an independent output on the whole cube.
                hit[a, x, y] += mass
    stay, incoming = Counter(), Counter()
    for (a, x, b, y), probability in steps.items():
        assert steps[b, y, a, x] == probability
        if good(b):
            stay[a, x] += probability
            if good(a):
                incoming[y] += probability
        tests["symmetric"] += 1
    keep = (1-alpha)**k / (m+1)**2
    assert all(stay[a, x] >= keep for a, x in truth)
    for y in layer:
        count = sum(x == y for a, x in truth)
        reached = sum(hit[a, x, y] for a, x in truth)
        returned = sum(stay[a, x] for a, x in truth if x == y)
        assert incoming[y] == returned
        assert count*keep <= incoming[y] <= reached
        tests["strict"] += int(incoming[y] < reached)
        tests["events"] += 1
    tests["true"] += len(truth)
    return tests


def biased():
    stats = Counter()
    vectors = [(1, 0), (0, 1), (1, 1)]
    groups = list(combinations(vectors, 2))
    ps = (Fraction(1, 5), Fraction(2, 3), Fraction(3, 7))
    for b in (2, 4, 6):
        values = {}
        for p in ps:
            h = b//2
            atom = sum((comb(h, j)*p**j*(1-p)**(h-j))**2 for j in range(h+1))
            assert 2*b*p*(1-p)*atom**2 <= 1
            values[p] = atom
        for choices in product(range(3), repeat=b):
            dist, bound = Counter({(0, 0): Fraction(1)}), Fraction(1)
            for i, group in enumerate(choices):
                for t, (x, y) in enumerate(groups[group]):
                    p = ps[(group+i+t) % 3]
                    dp = Counter()
                    for (a, c), value in dist.items():
                        dp[a, c] += (1-p)*value
                        dp[a+x, c+y] += p*value
                    dist = dp
                    bound *= values[p]
            assert sum(dist.values()) == 1
            assert max(dist.values())**b <= bound
            stats["biased"] += 1
    return stats


if __name__ == "__main__":
    for m in (7, 8):
        # Affine images for seven positions. A smaller witness menu
        # on eight also tests unequal gain and loss probabilities.
        witnesses = ({sum(1 << ((a*i+b) % m) for i in range(3))
                      for a in range(1, m) for b in range(m)} if m == 7 else {7, 28, 224})
        for base in (3, 4, 5):
            print(m, base, transition(m, 5, 3, base, witnesses))
    print(biased())
