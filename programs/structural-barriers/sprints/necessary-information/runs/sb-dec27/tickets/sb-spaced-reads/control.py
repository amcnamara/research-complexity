"""Exact finite control with 80 sites, rational probabilities, and no simulation."""
from fractions import Fraction as F
from math import comb

B, M, Q = 20, 80, 10
# 3 times the real report limit is 412 - 240 log2(3).
assert 2**(412 - 3*(Q+1)) < 3**240 <= 2**(412 - 3*Q)


def compression():
    """Expected fraction of errors at the nearest public random center."""
    tail, numerator = 2**M, 0
    for j in range(M):
        tail -= comb(M, j)
        numerator += tail**(2**Q)
    return F(numerator, M * 2**(M * 2**Q))


def odd(h, positions):
    return (1 - (1 - F(2, 1 + 3**h))**positions) / 2


def raw_risks(block):
    h, checked = block
    if checked:
        length = B + 2
        success = 1 - odd(h, length)
        return [odd(h, j)*odd(h, length-j) / success for j in range(1, B+1)]
    return [odd(h, j) for j in range(1, B+1)]


def mean_duration(block):
    h, checked = block
    k = B + 2*checked
    p = F(1, 1 + 3**h)
    a = 1-odd(h, k) if checked else 1
    return 2*k*h*(1-2*p)/a


def completion(plan):
    """Yield the signed-vote process's exact completion CDF for every read cap.

    Each live state records block, vote number, signed margin and parity
    of false votes. Weights at depth t have common denominator 4**t.
    """
    # Cache the two outgoing transitions per state.
    steps = {}

    def advance(state, sign):
        b, i, s, parity = state
        h, checked = plan[b]
        s += sign
        if abs(s) < h:
            return b, i, s, parity
        if checked and s < 0:
            parity ^= 1
        if i + 1 < B + 2*checked:
            return b, i+1, 0, parity
        if checked and parity:
            return b, 0, 0, 0
        if b+1 < len(plan):
            return b+1, 0, 0, 0
        return None

    states = {(0, 0, 0, 0): 1}
    won, denom = 0, 1
    while True:
        yield won, denom
        following = {None: 4*won}
        for key, mass in states.items():
            if key not in steps:
                steps[key] = (advance(key, 1), advance(key, -1))
            correct, error = steps[key]
            following[correct] = following.get(correct, 0) + 3*mass
            following[error] = following.get(error, 0) + mass
        won = following.pop(None)
        states = following
        denom *= 4
        assert won + sum(states.values()) == denom


def bracket(x):
    """Exact left endpoint of a decimal interval of width 10**(-8)."""
    return x.numerator * 10**8 // x.denominator


def audit(plan, loss):
    assert len(plan) == M // B and not plan[-1][1]
    raw = [r for block in plan for r in raw_risks(block)]
    peak = max(raw)
    print("uncapped mean and conditional worst success error:",
          bracket(sum(map(mean_duration, plan))), bracket(loss + (1-2*loss)*peak))
    print("first-block raw maximum, overall, first worst position:",
          bracket(max(raw[:B])), bracket(peak), raw.index(peak) + 1)
    # Total timeout risk is 1/2. Conditional success risk at a site
    # is loss + (1 - 2*loss)*raw. Solve this inequality for the CDF.
    gain = F(1, 2) - loss - (1 - 2*loss)*peak
    if gain < F(1, 6):
        print("infeasible even with unlimited reads")
        return None
    needed = F(1, 6)/gain
    prior = F(0)
    for t, (won, denom) in enumerate(completion(plan)):
        if won * needed.denominator >= denom * needed.numerator:
            risk = F(1, 2) - F(won, denom)*gain
            previous = F(1, 2) - prior*gain
            assert risk <= F(1, 3) < previous
            print("cap, risks before/at, timeout:", t, bracket(previous),
                  bracket(risk), bracket(1 - F(won, denom)))
            return t
        prior = F(won, denom)
        assert t < 5000


if __name__ == "__main__":
    loss = compression()
    print("compression", bracket(loss))
    assert bracket(loss) == 32032862
    checked = audit([(4, True)]*3 + [(6, False)], loss)
    assert checked == 1374
    weak = audit([(4, False)]*3 + [(6, False)], loss)
    assert weak is None
    strong = audit([(6, False)]*4, loss)
    assert strong == 1072
