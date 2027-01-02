"""Check exact affine certificates against the physical rows, no parent imports.

A form has a constant and one coefficient for each still-free real variable.
Here X_0, X_w, U_w and all Z have already been substituted from the equations.
"""
from itertools import product


def combine(*pairs):
    out = {}
    for multiplier, form in pairs:
        for label, value in form.items():
            out[label] = out.get(label, 0) + multiplier * value
    return {label: value for label, value in out.items() if value}


def const(t):
    return {"1": t} if t else {}


def evaluate(form, witness):
    return sum(c * witness[label] for label, c in form.items())


def local(w, p, n):
    """Sum one physical upper and one lower row per position."""
    x, H = p - n, 2**w - 1
    if x < 0:
        # The first pair of central rows sums to 2*(X_j-X_{j-1}).
        # Its telescoping sum after substituting endpoints is negative.
        return False
    total, value = {}, {}
    witness = {"1": 1}
    for i in range(w):
        m = 1 << i
        P, Q = (p >> i) & 1, (n >> i) & 1
        A, B = ("A", i), ("B", i)
        witness[A], witness[B] = P*x, Q*x
        rows = [{"1": x, A: -1}, {"1": H*P, A: -1},
                {B: 1}, {B: 1, "1": -x + H*(1-Q)}]
        assert all(evaluate(row, witness) >= 0 for row in rows)
        total = combine((1, total), (m, rows[1-P]), (m, rows[2+Q]))
        value.update({A: m, B: -m})
    assert total == combine((1, const(x*x)), (-1, value))
    assert evaluate(total, witness) == 0
    return True


def central(w, x):
    """For each bit, certify both signs of error by nonnegative row sums."""
    X = [const(0)] + [{("X", i): 1} for i in range(1, w)] + [const(x)]
    U = [{("U", i): 1} for i in range(w)] + [const(0)]
    if x < 0:
        total = {}
        for j in range(1, w+1):
            for sign in (-1, 1):
                total = combine((1, total), (1, X[j]), (-1, X[j-1]),
                                (sign, U[j]), (-sign, U[j-1]))
        assert total == const(2*x) and total["1"] < 0
        return 0
    bit = [(x >> j) & 1 for j in range(w+1)]
    t = [(x % 2**j) ^ ((2**j-1)*bit[j]) for j in range(w+1)]
    witness = {"1": 1}
    witness.update({("X", j): t[j] for j in range(1, w)})
    witness.update({("U", j): bit[j] for j in range(w)})
    excess = const(-x*x)
    pairs = []
    for j in range(1, w+1):
        C = 2**j-1
        low = combine((1, X[j]), (-1, X[j-1]))
        high = combine((1, const(C)), (-1, X[j]), (-1, X[j-1]))
        diff = combine((1, U[j-1]), (-1, U[j]))
        flip = combine((1, U[j-1]), (1, U[j]), (-1, const(1)))
        excess = combine((1, excess), (C, low))
        rows = [combine((1, delta), (sign, err))
                for delta, err in ((low, diff), (high, flip)) for sign in (1, -1)]
        assert all(evaluate(row, witness) >= 0 for row in rows)
        tau = 1 if bit[j-1] == bit[j] else -1
        m = tau * (C-2*t[j])
        assert m >= 1
        plus, minus = rows[:2] if tau == 1 else rows[2:]
        pairs.append((tau, m, plus, minus))
    assert evaluate(excess, witness) == 0
    for k, sign in product(range(w), (-1, 1)):
        # Use twice the inequality to keep all multipliers integral.
        required = combine((2, excess), (-2*sign, U[k]), (2*sign, const(bit[k])))
        actual, tilt = {}, sign
        for i, (tau, m, plus, minus) in enumerate(pairs):
            a = tilt if i >= k else 0
            assert m-a >= 0 and m+a >= 0
            actual = combine((1, actual), (m-a, plus), (m+a, minus))
            if i >= k:
                tilt *= tau
        assert actual == required
    return 2*w


if __name__ == "__main__":
    names = negatives = signs = cases = 0
    for w in range(1, 9):
        H = 2**w - 1
        for x in range(-H, H+1):
            signs += central(w, x)
            cases += 1
        for p, n in product(range(2**w), repeat=2):
            valid = local(w, p, n)
            assert valid == (p >= n)
            names += 1
            negatives += not valid
    print("names, negative names, signed values by width, bit certificates",
          names, negatives, cases, signs)
