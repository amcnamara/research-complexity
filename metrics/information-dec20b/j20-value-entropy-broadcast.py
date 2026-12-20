"""Exact polynomial checks of the pilot-conditional information argument."""
from fractions import Fraction as F
from itertools import product


def mul(*ps):
    r = [1]
    for p in ps:
        out = [0]*(len(r)+len(p)-1)
        for i, a in enumerate(r):
            for j, b in enumerate(p):
                out[i+j] += a*b
        r = out
    return r


def deriv(p):
    return [a*j for j, a in enumerate(p) if j]


def integ(p):
    return sum(F(2, i+1)*a for i, a in enumerate(p) if i % 2 == 0)


def conditional():
    # Scalar model for (5), with t in [-1,1], p(1)=(1+t)/2.
    # Binary output laws 1/2 +/- b*t. |b| <= 1/10 ensures alpha=1/2.
    prior = mul([F(15, 16)], [1, 0, -1], [1, 0, -1])
    curvature_mass = mul([F(15, 4)], [1, 0, 1])
    assert integ(prior) == 1 and integ(curvature_mass) == 10
    count = 0
    for slopes in product((F(1, 10), F(1, 20), F(0)), repeat=3):
        norm = 0
        for y in product((-1, 1), repeat=3):
            header = int(sum(y) > 0)
            probes = [F(1, 10), F(0)] if header else [F(-1, 20), F(1, 25)]
            pilot = [[F(1, 2), b*s] for b, s in zip(slopes, y)]
            mass = integ(mul(prior, *pilot))
            norm += mass
            fisher_upper = grad = err = score = total = 0
            for z in product((-1, 1), repeat=2):
                factors = pilot + [[F(1, 2), b*s] for b, s in zip(probes, z)]
                density = mul(prior, *factors)
                first = deriv(density)
                second = deriv(first)
                # Clear all denominators in the score-curvature identity.
                weight = mul(curvature_mass, *factors, density)
                for i, (a, b) in enumerate(factors):
                    other = mul(prior, *(factors[:i]+factors[i+1:]))
                    piece = mul([b*b], other, other)
                    weight = [x+y for x, y in zip(weight, piece, strict=True)]
                assert weight == [x-y for x, y in zip(mul(first, first),
                                                       mul(second, density), strict=True)]
                assert integ(second) == 0
                # Polynomial target t+t²/4 tests the score identity.
                residual = [F(sum(y)+sum(z), 5), -1, F(-1, 4)]
                total += integ(density)
                grad += integ(mul(density, [1, F(1, 2)]))
                score += integ(mul(first, residual))
                err += integ(mul(density, residual, residual))
                upper = sum(b*b/(a-abs(b))**2 for a, b in factors)
                fisher_upper += integ(mul(curvature_mass, *factors)) + upper*integ(density)
                count += 1
            assert total == mass and score == grad and grad**2 <= err*fisher_upper
        assert norm == 1
    return count


def rounding():
    cases = 0
    for costs in product(range(-2, 3), repeat=4):
        for bits in range(10):
            bins = 2**(bits//3)
            decoded = [0]
            for c in costs[1:]:
                delta = c-costs[0]
                index = min(bins-1, (delta+4)*bins//8)
                decoded.append(-4 + F((2*index+1)*4, bins))
            residual = [v-costs[0]-q for v, q in zip(costs, decoded)]
            assert sum(x*x for x in residual) <= 3*F(16, bins*bins)
            cases += 1
    return cases


if __name__ == "__main__":
    print("conditional paths", conditional())
    print("rounding cases", rounding())
