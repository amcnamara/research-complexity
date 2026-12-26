"""Small exhaustive checks of the address residual and its product estimates."""

from itertools import combinations, product
from math import comb
from fractions import Fraction


def small_slice(groups, block, padding, weight):
    """Selector words have two outcomes. Use no independence on the slice."""
    assert block == 2
    nraw = groups * block
    n = nraw + groups + padding
    universe = range(nraw)
    words = [frozenset(ones) for ones in combinations(range(n), weight)]

    def addresses(x):
        return frozenset(i * block + int(nraw + i in x) for i in range(groups))

    accepted = {x for x in words if x.isdisjoint(addresses(x))}
    canonical = {addresses(x) for x in accepted}
    totals = []
    stronger = set()
    for mask in product((0, 1), repeat=nraw):
        zeros = {i for i in universe if mask[i]}
        chosen = [x for x in words if x.isdisjoint(zeros)]
        implied = {i for i in universe if all(i not in x for x in chosen)}
        keep = {x for x in chosen if all(
            i not in addresses(x) for i in universe if i not in implied)}
        diagram = {x for x in words if x.isdisjoint(implied)
                   and addresses(x) <= implied}
        assert keep == diagram and keep <= accepted
        if keep and zeros not in canonical:
            stronger.add(frozenset(keep))
        totals.append(keep)
    assert set().union(*totals) == accepted
    best_pair = max(len(a | b) for a, b in combinations(totals, 2))
    print("slice", (n, weight), "accepting", len(accepted), "of", len(words),
          "lists of one", len(totals), "canonical", len(canonical),
          "extra nonempty fibers", len(stronger), "best single", max(map(len, totals)),
          "best pair", best_pair)


def carry(beta, copies, digits):
    """Convolve one digit at a time, including carries and wraparound."""
    D = 1 << digits
    law = [Fraction(1)] + [Fraction(0)] * (D-1)
    for j in range(digits):
        after = [Fraction(0)] * D
        for count in range(copies+1):
            prob = comb(copies, count) * beta**count * (1-beta)**(copies-count)
            for value, prior in enumerate(law):
                after[(value + (count << j)) % D] += prob * prior
        law = after
    bound = (1+(1-2*beta)**copies)**digits / D
    assert sum(law) == 1 and max(law) <= bound


def bounds():
    for beta in [Fraction(1, q) for q in (2, 8, 18, 32, 64)]:
        for copies, digits in product((1, 2, 5, 16, 64), (1, 2, 3, 5)):
            carry(beta, copies, digits)
        for t, e in product(range(90), range(10)):
            assert t*(1-beta)**max(0, t-e) <= e + 1/beta
    print("100 exact carry bounds and 4500 estimates with erased slots")


if __name__ == "__main__":
    small_slice(2, 2, 2, 3)
    small_slice(3, 2, 1, 4)
    bounds()
