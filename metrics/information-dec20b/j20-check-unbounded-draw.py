"""Exact posterior control on an artificial rank-one projection example."""
from fractions import Fraction as F

D = 4**14
M = D//100000
other_sum = 11*D//20
prior_weights = [99, 100, 1]
levels = [0, 1, 10]


def posterior(retain, selected_count, total):
    # All nonselected records hit a known ordinary cell.
    # Admit all three completions. The sensor here is a mixture of
    # whole-word retention and replacement, not the product sensor.
    values = []
    for t, prior in zip(levels, prior_weights):
        average = F(other_sum+t, D)
        assert abs(average-F(11, 20)) < F(1, 100)
        selected = 1+F(3, 2)*retain*(t-average)
        rest = 1+F(3, 2)*retain*(1-average)
        # Use one common denominator for the three likelihoods.
        scale = 2*retain.denominator*D
        u, v = selected*scale, rest*scale
        assert u.denominator == v.denominator == 1
        values.append(prior*u.numerator**selected_count*v.numerator**(total-selected_count))
    return F(values[1], sum(values))


if __name__ == "__main__":
    r = F(1, 1250)
    assert F(3, 2)*(r+(1-r)/D)/F(4, 25) <= F(1, 100)
    counts = [0, 1, 4, 16, 64, 128, 192, 214, 256, 512, 1024, M]
    scores = [posterior(r, c, M) for c in counts]
    assert max(scores) < F(2, 3)
    assert scores[-1] < scores[0] < max(scores)
    noiseless = posterior(F(1), 1, 1)
    assert noiseless > F(4, 5)
    print("records, peak tested posterior, all repeats, noiseless control")
    print(M, float(max(scores)), float(scores[-1]), float(noiseless))
