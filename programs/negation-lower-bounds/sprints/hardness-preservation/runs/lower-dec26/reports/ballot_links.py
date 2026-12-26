"""Exact finite controls for replication, ballot joins and integer drops."""
from itertools import product


def replication():
    tests = 0
    for n in range(1, 513):
        for a in range(1, n + 1):
            copies = (n + 4*a - 1) // (4*a)
            assert 4*a*copies >= n
            if 4*a <= n:
                assert 2*a*copies <= n
                beta_min = (n+2*copies-1) // (2*copies)
                assert beta_min >= a
            else:
                assert copies == 1
            # Each selected singleton has mass 1/(a*copies) for a uniform
            # singleton initial law and a fixed set of a accepted atoms.
            assert n <= 8*a*copies
            tests += 1
    return tests


def joins():
    # Each child can have a different increasing truth table on two bits.
    fs = [f for f in product((0, 1), repeat=4)
          if f[0] == 0 and f[3] == 1]
    choices = [(f, y, z) for f in fs for y in range(4) for z in range(4)
               if f[y] and not f[z]]
    count = 0
    for arity in range(2, 5):
        for quota in range(1, arity + 1):
            for cells in product(choices, repeat=arity):
                last = None
                for i, (_, yes, no) in enumerate(cells):
                    def context(bitword):
                        return tuple((3 if j < quota-1 else z) if j < i else
                                     bitword if j == i else (y if j < quota else 0)
                                     for j, (_, y, z) in enumerate(cells))

                    y, z = context(yes), context(no)
                    def value(x):
                        return sum(f[w] for (f, _, _), w in zip(cells, x)) >= quota

                    assert value(y) and not value(z)
                    if last is not None:
                        assert all(a & b == a for a, b in zip(last, y))
                    last = z
                    count += 1
    return count


def drops():
    tests = 0
    for k in range(1, 5):
        for pairs in range(1, 4):
            for scores in product(range(2*k), repeat=2*pairs):
                # Forward pairs use the odd cuts. Bridges use the even cuts.
                spent = 0
                gain = 0
                for i, (x, y) in enumerate(zip(scores, scores[1:])):
                    par = 1 - i % 2
                    spent += sum(y < j <= x for j in range(2-par, 2*k, 2))
                    if par:
                        gain += (x % 2) - (y % 2)
                assert gain <= k - 1 + spent
                tests += 1
    return tests


def rounding():
    tests = 0
    for n in range(2, 1001):
        for b in range(1, n+1):
            for denom in (1, 3):
                # Strict loss < 1/denom suffices for the same integer ceiling.
                cap = (b + denom-1) // denom
                assert (cap-1)*denom+1 <= b <= cap*denom
                tests += 1
    return tests


if __name__ == "__main__":
    print("replication fractions", replication())
    print("quota phases", joins())
    print("score words", drops())
    print("integer cases", rounding())
