"""Pointwise audit of the converse. No imported ticket code or sampling."""

from fractions import Fraction as Q
from itertools import product

HALF = Q(1, 2)
CUBES = tuple(product(range(2), repeat=3))

# The four pair circuits, specified by their rises, fall and last rise.
PAIR = ((1, 2, 5), (1, 2, 3), (3, 4, 5), (1, 4, 5))


def pair_answers(score):
    return tuple(score >= last or (score >= first and score < fall)
                 for first, fall, last in PAIR)


def weighted(g, h, predictor, override=True):
    """Evaluate three one-NOT rows using the actual positive guard cuts."""
    units = (2 * predictor, 1, 1)
    before = sum(w * a for w, a in zip(units, g))
    after = 1 + sum(w * max(a, b) for w, a, b in zip(units, g, h))
    forced = any(a and b for a, b in zip(g, h))
    votes = []
    for j in (1, 2, 3):
        guard = before >= j or (override and all(g))
        votes.append(forced or after >= j + 3 or (after >= j and not guard))
    return Q(sum(v == any(h) for v in votes), 3)


def corners(first_wins):
    """Vertices (advantage, probability of predictor returning one)."""
    yield 0, HALF
    yield 0, first_wins
    yield HALF, first_wins


def check():
    for score in range(6):
        correct = sum(v == (score % 2) for v in pair_answers(score))
        assert correct == (4 if score in (0, 5) else 3)
    n = tight = 0
    for g, h in product(CUBES, repeat=2):
        score = 2 * sum(g[1:]) + any(h[1:])
        # Compare against the full target, even on a sole first winner.
        other = Q(sum(v == any(h) for v in pair_answers(score)), 4)
        lo, hi = (weighted(g, h, p) for p in (0, 1))
        for delta, p in corners(h[0]):
            # Multiply both sides by 9 + 8 delta. The slack is affine.
            slack = 9 * (lo + p * (hi - lo)) + 8 * delta * other - (6 + 6 * delta)
            assert slack >= 0, (g, h, delta, p, slack)
            n += 1
            tight += slack == 0
    assert n == 192
    print(f"pair scores=6  corners={n}  zero slack={tight}")

    # Remove the all-high override at a loss. A valid predictor can
    # use an exact positive bit with mass 2/3 and constant one otherwise.
    high, loss = (1, 1, 1), (0, 0, 0)
    delta = Q(1, 6)
    lo, hi = (weighted(high, loss, p, override=False) for p in (0, 1))
    correct = (2 * lo + hi) / 3
    assert 1 - correct == Q(4, 9)
    other = Q(pair_answers(4).count(False), 4)
    mixed = (9 * correct + 8 * delta * other) / (9 + 8 * delta)
    goal = Q(2, 3) + 2 * delta / (27 + 24 * delta)
    assert mixed < goal
    print(f"without override: weighted error={1-correct}  mixed={mixed}  goal={goal}")


if __name__ == "__main__":
    check()
