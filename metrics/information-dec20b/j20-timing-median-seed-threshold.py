"""Small-normalizer controls for the relative replacement argument."""
from math import exp, lgamma, log, sqrt
from fractions import Fraction as Q
from random import Random


def hybrid(b, replaced):
    # One active coordinate with a slowly increasing mean, plus a fixed
    # orthogonal offset that puts the actual weight below binary64 range.
    n = b-replaced
    var = 1+replaced/b
    mu = log(b)
    values = []
    for j in range(n+1):
        x = mu+(2*j-n)/sqrt(b)
        logp = lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)-n*log(2)
        log_weight = logp - .5*log(var) - x*x/(2*var)-1250
        values.append((log_weight, -x/var, (x/var)**2-1/var))
    shift = max(v[0] for v in values)
    raw = [sum(exp(v[0]-shift)*v[j] for v in values) for j in (1, 2)]
    z = sum(exp(v[0]-shift) for v in values)
    return shift+log(z), raw[0]/z, raw[1]/z


def compare():
    count = 0
    for b in [8, 16, 32, 64, 128, 256, 512]:
        chain = [hybrid(b, r) for r in range(b+1)]
        assert all(exp(v[0]) == 0 for v in chain)
        assert abs(chain[-1][2]-chain[-1][1]**2+.5) < 1e-10
        for j in (1, 2):
            accumulated = 0
            for left, right in zip(chain, chain[1:]):
                ratio = exp(right[0]-left[0])
                delta = abs(left[j]-right[j]*ratio)
                upper = delta + abs(right[j])*abs(ratio-1)
                assert abs(right[j]-left[j]) <= upper+1e-12
                accumulated += upper
                count += 1
            assert abs(chain[0][j]-chain[-1][j]) <= accumulated+1e-11
        print("b, log Z, initial log curvature", b, chain[0][0],
              chain[0][2]-chain[0][1]**2)
    return count


def simultaneous():
    rng = Random(721)
    tests = 0
    for pilots in [1, 2, 4, 8, 16]:
        for _ in range(50):
            energy = [[rng.randrange(4) for _ in range(128)] for _ in range(pilots)]
            for s in range(pilots):
                energy[s][rng.randrange(128)] += 400
            for cutoff in (10, 100, 300):
                deleted = {i for a in energy for i, v in enumerate(a) if v > cutoff}
                assert len(deleted)*cutoff <= sum(map(sum, energy))
                assert all(max(v for i, v in enumerate(row) if i not in deleted)
                           <= cutoff for row in energy)
                tests += 1
    return tests


def denominator():
    # Uniform absolute precision alone does not control a derivative ratio.
    for j in range(1, 512):
        z = Q(1, 2**j)
        assert abs(2*z-z) == z
        assert abs((2*z)/z - z/z) == 1


if __name__ == "__main__":
    print("derivative comparisons", compare())
    print("joint deletions", simultaneous())
    denominator()
