"""Exact finite checks for two explicit label populations only."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def extremes():
    # All labels are +1 in the integers. Either all m-r outside indices
    # are blocked, or none are. Compare the two probability laws.
    m, r = 1024, 512
    cap = r+1
    assert m-r == m//2 and cap <= 2**(r//32)
    fair, uniform_sums = Q(1, 2**r), Q(1, cap)
    bound_squared = cap*Q(7, 8)**r
    assert fair**2 <= bound_squared < uniform_sums**2
    print("identical labels: fair law passes, uniform sum law fails")


# Three copies each of (1,1), (-1,1), two of (0,1), two zero
# in Z times Z/2. Count by the four multiplicities in the sample.
population = (3, 3, 2, 2)
m = sum(population)
shapes = list(product(*(range(x+1) for x in population)))


def ways(shape):
    return prod(comb(n, x) for n, x in zip(population, shape, strict=True))


def metrics(shape, delta):
    p, n, t, _ = shape
    length = p+n
    copies = 2 if t else 1
    probability = energy = Q(0)
    # j counts selected positives plus unselected negatives. The integer
    # part is j-n. Parity is determined unless a pure toggle is present.
    for j in range(length+1):
        blocked = (3-p)*(j == length) + (3-n)*(j == 0) + 2*(t == 0)
        mass = Q(comb(length, j), 2**length)
        if blocked >= delta*m:
            probability += mass
            energy += mass**2/copies
    return probability, energy, (length+1)*copies


def check():
    moves = layers = 0
    # Test integral and half-integral cutoffs delta*m, including both ends of r.
    for step in range(1, 2*m):
        delta = Q(step, 2*m)
        q = 1-delta/4
        values = {shape: metrics(shape, delta) for shape in shapes}
        for shape, (_, energy, _) in values.items():
            total = Q(0)
            for i, count in enumerate(population):
                left = count-shape[i]
                if left:
                    new = tuple(x+(i == j) for j, x in enumerate(shape))
                    total += left*values[new][1]
                    assert ways(shape)*left == ways(new)*new[i]
                    moves += 1
            assert total <= (m-sum(shape))*q*energy
        for r in range(m+1):
            sample = [s for s in shapes if sum(s) == r]
            den = comb(m, r)
            assert sum(map(ways, sample)) == den
            tail = sum(ways(s)*values[s][0] for s in sample)/den
            collision = sum(ways(s)*values[s][1] for s in sample)/den
            cap = max(values[s][2] for s in sample)
            assert tail**2 <= cap*collision and collision <= q**r
            if r == m:
                assert not tail
            if r == 0:
                assert tail == int(delta*m <= 8)
            layers += 1
    print("shapes, weighted transitions, layer tests", len(shapes), moves, layers)


if __name__ == "__main__":
    assert __debug__
    extremes()
    check()
