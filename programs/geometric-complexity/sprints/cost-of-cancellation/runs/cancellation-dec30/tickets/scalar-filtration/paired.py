"""Exact small matching and box checks. No weights or endpoints use floats."""

from fractions import Fraction as Q
from itertools import product


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def value(u, x):
    return sum(a * b for a, b in zip(u, x, strict=True))


def argmax(u, labels):
    scores = {tag: value(u, x) for tag, x in labels.items()}
    best = max(scores.values())
    return best, {tag for tag, score in scores.items() if score == best}


def main():
    scores = relations = tied = 0
    for k in range(1, 4):
        words = list(product((0, 1), repeat=k))
        for scale in (Q(1, 8), Q(1), Q(64)):
            for alpha in (Q(1, 2), Q(3, 4), Q(7, 8)):
                left, right = scale * alpha, scale * (1 - alpha)
                box = {
                    (a, b): tuple(left * i + right * j for i, j in zip(a, b))
                    for a, b in product(words, repeat=2)
                }
                positive = {
                    (x, a, b): (x,) + v
                    for x in (0, 1)
                    for (a, b), v in box.items()
                }
                for w in product((-2, 0, 3), repeat=k):
                    qval, qwin = argmax(w, box)
                    tags = {a for a in words if value(w, a) == sum(max(0, t) for t in w)}
                    assert qwin == set(product(tags, repeat=2))
                    assert qval == scale * sum(max(0, t) for t in w)
                    for p in (-1, 0, 1):
                        rval, rwin = argmax((p,) + w, positive)
                        xwin = [x for x in (0, 1) if p * x == max(0, p)]
                        assert rwin == set(product(xwin, tags, tags))
                        assert rval - qval == max(0, p)
                        scores += 1
                        tied += len(qwin) > 1 or len(xwin) > 1
                    for i, j in product((0, 1), repeat=2):
                        residual = min(
                            abs(z + left * (i - j) + right * (b - d) - y)
                            for z, b, d, y in product((0, 1), repeat=4)
                        )
                        # Endpoints of both base intervals need not attain the
                        # fractional optimum. Project onto the difference interval.
                        projected = min(
                            max(Q(0), abs(left * (i - j) + right * (b - d)) - 1)
                            for b, d in product((0, 1), repeat=2)
                        )
                        expected = max(Q(0), left - right - 1) if i != j else 0
                        assert residual >= projected == expected
                    # The first coordinate of a positive winner is already in P.
                    # Enumerate the remaining discrepancy, without fixing a completion.
                    costs = {}
                    for (a, b), (c, d) in product(qwin, repeat=2):
                        z = add(box[a, b], tuple(-v for v in box[c, d]))
                        e = max(map(abs, z))
                        costs[a, c] = min(costs.get((a, c), e), e)
                    for (a, c), e in costs.items():
                        assert e == (0 if a == c else left - right)
                        # In the full cube every tied coordinate of a winner
                        # can absorb one unit in either direction. Check all
                        # endpoint choices in a single free coordinate below.
                        relations += 1
                    for r in {Q(0), (left - right) / 2, left - right, scale}:
                        columns = {frozenset(a for a in tags if costs[a, c] <= r)
                                   for c in tags}
                        expected = ({frozenset(tags)} if r >= left - right
                                    else {frozenset([a]) for a in tags})
                        assert columns == expected
    print(f"{scores} score pairs, {tied} tied, {relations} optimized tag pairs")


if __name__ == "__main__":
    main()
