"""Verify the sign types and witness evaluations for the three-maximum example."""
from itertools import product


def readings(b, c, d):
    # The original real prices are b, c, d-b-c.
    a = max(0, b)
    return (1, b, c, d, a, max(0, c), max(b, c), max(a, c), max(a, c, d))


def row(b, c):
    columns = [readings(b, c + t, -3) for t in (-1, 0, 1)]
    return tuple(x + z - 2 * y for x, y, z in zip(*columns))


def verify():
    # h_2 is the maximum of four scores, A=0, B, C, D.
    types = set()
    for b, c, d in product(range(-4, 5), repeat=3):
        scores = (0, b, c, d)
        h = max(scores)
        assert max(max(0, b), max(c, d)) == max(readings(b, c, d)[7], d) == h
        if b and scores.count(h) == 1:
            types.add((b > 0, scores.index(h)))
    assert types == {(False, 0), (True, 1), (False, 2), (True, 2),
                     (False, 3), (True, 3)}
    assert row(-2, 0) == (0, 0, 0, 0, 0, 1, 0, 1, 1)
    assert row(2, 2) == (0, 0, 0, 0, 0, 0, 1, 1, 1)
    # At q=(0,-3,1) the scores are 0,0,-3,-2. Perturb B and D.
    for u in range(-12, 13):
        b, c, d = u, -300, -200 + u
        assert max(0, b, c, d) == max(0, u)
        assert max(c, d) + 200 == u
    print("6 types, 2 independent raw comparison responses, 1 shared maximum")
    print("The two prefix orders cost 1+0 and 0+1 on the bit child.")


if __name__ == "__main__":
    verify()
