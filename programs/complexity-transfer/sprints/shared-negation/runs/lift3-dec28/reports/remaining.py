"""Finite controls for the residual decision and the replay budget."""
from itertools import product


def check():
    cases = 0
    for label, low, high, decision in product((0, 1), repeat=4):
        if label > high or low > label:
            continue
        if not low and high and decision != label:
            continue
        assert (low or (high and decision)) == label
        cases += 1
    prices = 0
    for h, u, w in product(range(13), range(40), range(40)):
        for b in range(u + 1):
            second = ((h + 2)*(h + 1) + 1)*w + 100*(h + 2)**3
            assert u + (h + 1)*b + second + 2 <= (h + 2)*u + second + 2
            prices += 1
    return cases, prices


if __name__ == "__main__":
    print("legal sign cases, prices", check())
