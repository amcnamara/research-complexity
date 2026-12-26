"""Prefix densities, reserved enable positions, and endpoint averaging."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, prod
from random import Random


def prefix(words):
    current = list(words)
    widths, chosen = [], []
    for _ in range(len(current[0])):
        count = Counter(x[0] for x in current)
        widths.append(len(count))
        digit, _ = count.most_common(1)[0]
        chosen.append(digit)
        current = [x[1:] for x in current if x[0] == digit]
    assert len(current) == 1 and tuple(chosen) in words
    assert prod(widths) >= len(words)
    assert sum(widths)**len(widths) >= len(words)*len(widths)**len(widths)
    return widths


def check_prefix():
    cases = 0
    for base, length in ((2, 3), (3, 2), (2, 4)):
        paths = list(product(range(base), repeat=length))
        for mask in range(1, 1 << len(paths)):
            words = {w for i, w in enumerate(paths) if mask >> i & 1}
            prefix(words)
            cases += 1
    return cases


def injections():
    rng = Random(17537)
    count = 0
    for p, a in ((2, 1), (2, 2), (3, 1)):
        b = a*p**3
        codes = list(permutations(range(b), p))
        good = [s for s in codes if len({i//p for i in s}) == p]
        assert 2*len(good)**a >= len(codes)**a
        for fraction in (1, 2, 4, 11):
            block = list(product(good, repeat=a))
            for _ in range(20):
                allowed = rng.sample(block, max(1, len(block)//fraction))
                reserve = [x[0] for x in rng.choice(allowed)]
                hits = sum(all(k not in x for k, x in zip(reserve, group))
                           for group in allowed)
                legal = prod(sum(k not in x for x in codes) for k in reserve)
                # hits/legal >= fraction admitted/2 - a*p/b
                assert 2*b*len(block)*hits >= legal*(b*len(allowed)-2*a*p*len(block))
                count += 1
    return count


def sweep():
    cases = 0
    # Four or five available slots, after reserving one. The scale here
    # checks uniformization alone, including injections with collisions.
    for n in (4, 5):
        for data in product((0, 1), repeat=3):
            for t in range(n-3+1):
                law = Counter()
                for inject in permutations(range(n), 3):
                    outside = sorted(set(range(n))-set(inject))
                    bits = sum(v << j for v, j in zip(data, inject))
                    for more in combinations(outside, t):
                        law[bits+sum(1 << j for j in more)] += 1
                assert len(law) == comb(n, t+sum(data))
                assert len(set(law.values())) == 1
                cases += 1
        for steps in product(range(3), repeat=n):
            for ell in (1, 2, 3):
                f = [0]
                for d in steps:
                    f.append(f[-1]+d)
                assert sum(x-y for x, y in zip(f[ell:], f)) <= ell*f[-1]
                cases += 1
    return cases


def cell_path():
    # Test the price on artificial directed comparisons, with exact integer
    # masses and arbitrary additional positive charges and signed residuals.
    rng = Random(2814)
    count = 0
    for a in range(1, 17):
        for _ in range(400):
            start = at = rng.randrange(12)
            error = 0
            for _ in range(a):
                at += rng.randrange(8)  # enable
                loss = rng.randrange(5)
                extra = rng.randrange(5)
                at += 1-loss+rng.randrange(5)-extra
                error += loss+extra
            lo, hi = rng.randrange(4), rng.randrange(4)
            gain = (at+hi)-(start+lo)
            assert gain >= a-error-abs(hi-lo)
            count += 1
    return count


if __name__ == "__main__":
    print("prefix trees", check_prefix())
    print("reserved extensions", injections())
    print("uniform mixtures and sliding sums", sweep())
    print("block accounts", cell_path())
