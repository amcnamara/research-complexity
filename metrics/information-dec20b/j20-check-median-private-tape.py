"""Integer checks for a balanced pilot with a rare marked response."""
from math import comb


def pilot(b):
    # b independent sign slots; the user samples one uniformly.
    # A fair bit channel with conditional means +/- 1/6 in sign convention.
    # Condition on 36b plus replies and 36b minus replies.
    p = 36*b
    denom = 36*b*b
    mass = second = 0
    for j in range(b+1):
        x2 = (2*j-b)**2
        weight = comb(b, j)*(denom-x2)**p
        mass += weight
        second += x2*weight
    # Symmetry forces zero means; pair covariance is -loss/(b*(b-1)*mass).
    loss = b*mass-second
    assert 0 < loss < b*mass
    # Largest raw contrast ratio equals 1+loss/(b*(b-1)*mass).
    # With independent marks of probability 1/b it is 1+loss/(b*b*(b-1)*mass).
    normalizer = mass / (2**b * denom**p)
    print(b, normalizer, 1+loss/(b*(b-1)*mass), 1+loss/(b*b*(b-1)*mass))


def exponents():
    # Powers of b in the remainder of the selected-table test in units 1/24.
    terms = {"round": 24+12-15, "description": 32-15,
             "mean shift": 24+12-15, "signed projections": 15,
             "vector correction": 15-12+18}
    assert max(terms.values()) == 21
    print(terms)


if __name__ == "__main__":
    for size in (2, 4, 8, 16, 32, 64, 128):
        pilot(size)
    exponents()
