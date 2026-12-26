"""Exact shift, capacity and selection controls. Run with Python 3."""
from itertools import product
from math import comb


def chains():
    # Arbitrary threshold locations, upward or downward jumps and sparse starts.
    cases = tight = wrong = 0
    masks = list(product((0, 1), repeat=4))
    for y in product(range(3), repeat=6):
        vy = sum(abs(a-b) for a, b in zip(y, y[1:]))
        for i in range(3):
            steps = [abs(y[k]-y[k-i]) for k in range(2, 6)]
            for select in masks:
                shift = sum(t*a for t, a in zip(steps, select))
                assert shift <= i*vy
                cases += 1
                tight += 0 < shift == i*vy
            # Uniformly pair all monotone jumps of a second response against y.
            for z in ([int(k < t) for k in range(6)] for t in range(1, 6)):
                for h in range(3):
                    starts = [k for k in range(2, 6) if y[k-i] > z[k-h]]
                    gap = sum(y[k-i]-z[k-h] for k in starts)
                    actual = sum(y[k]-z[k] for k in starts)
                    assert actual >= gap-i*vy-h
                    wrong += actual <= 0 < gap
    assert tight and wrong
    print("selected shifts", cases, "tight nonzero", tight,
          "positive reference with nonpositive transport", wrong)


def join(t, z):
    k, b = (t+1)//2, (z+1)//2
    N, Q = comb(t, 2), comb(z, 2)
    B = comb(k-b, 2) + (k-b)*z
    F = (t-k+b-z)*(k-2)
    assert t >= 128*z and F+B+Q <= N
    assert 3*(B+Q) < N and 3*(B+F) > 2*N
    return N, B, F, Q


def places():
    count = 0
    for s in range(2, 2002):
        # Test the inner and outer joins at moderate order ratios.
        # The analytic thinning needs much larger orders.
        v, V = 128*s, 8*128*s
        m, b, f, n = join(v, s)
        u = (m+3)//4
        for r in (0, 1, 126, 127):
            N, B, F, Q = join(128*V+r, V)
            # Extreme auxiliary completions, starts, indices, and both margins.
            for H, ell in product(((m+7)//8, m//4), (0, n)):
                pins = H+u-b-ell
                assert 0 <= pins <= f
                assert 3*(H+u) >= m and 3*(H+u+n-ell) <= 2*m
                for total in (0, Q):
                    C = B + total + u
                    assert 64*((N+2)//3-C-n) >= F
                    assert 64*(F-(2*N//3-C)) >= F
                    for i in (0, n-ell):
                        assert b+pins+ell+i == H+u+i
                        for weight in ((N+2)//3, 2*N//3):
                            j = weight-C
                            assert B+total-H+(H+u+i)+(j-i) == weight
                            count += 1
    print("placement endpoints", count)


def clips():
    # Integer masses with a common denominator. At each chosen weight use
    # an exact single-layer clip of mass two. Add a unit raw edge vote.
    # Among both labels any edge can be respectively absent and present.
    # Ordinary polynomial size is needed to realize all the clips at scale.
    total = 0
    for count in range(2, 35):
        for spacing in (2, 3, 9, 32):
            weights = [spacing*j for j in range(count)]
            den = 2*count+1
            centers = []
            cur = best = mass = 0
            for w in range(weights[-1]+1):
                Y = 2*sum(t <= w for t in weights)
                Z = 1 + 2*sum(t < w for t in weights)
                assert 0 <= min(Y, Z) <= max(Y, Z) <= den
                if w in weights:
                    centers.append(Y+Z)
                cur = max(0, cur+Y-Z)
                best = max(best, cur)
                mass += max(Y-Z, 0)
                total += 1
            assert mass == count and best == 1
            assert len(set(centers)) == count
            assert all(b-a >= spacing for a, b in zip(weights, weights[1:]))
    print("clip and raw-edge profiles", total, "weights")


if __name__ == "__main__":
    chains()
    places()
    clips()
