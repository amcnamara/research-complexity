"""Exact finite checks for the pilot experiments. Requires Python 3.10+."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, log, sqrt


BITS = tuple(product(range(2), repeat=3))


def check_continuations():
    # Permit even an adversary that can choose the more likely branch
    # separately at every node, as well as arbitrary non-pair requests.
    @cache
    def minimum(d, t, a, b):
        if max(a, b) >= d:
            return Q(0)
        if t == 0:
            return Q(1)
        next_states = (
            ((abs(a - 1), b), (a + 1, b)),
            ((a, abs(b - 1)), (a, b + 1)),
            ((a, b), (a, b)),
        )
        values = [Q(1)]  # Halt now.
        for left, right in next_states:
            x = minimum(d, t - 1, *left)
            y = minimum(d, t - 1, *right)
            values.extend(((3 * x + y) / 4, (x + 3 * y) / 4))
        return min(values)

    n = 0
    for d in range(2, 10):
        for t, a, b in product(range(17), range(d), range(d)):
            assert Q(1, 4) ** t <= minimum(d, t, a, b)
            n += 1
    # Threshold one allows b to win on the first request for b.
    assert minimum(1, 1, 0, 0) == 0
    # At k=d there can already have been a hit.
    assert minimum(3, 0, 0, 3) == 0
    print(f"{n} interior states, d=1 and prior-hit controls passed")


def channel(k, x, z):
    return Q(3 ** z.count(x), 4 ** k)


def check_pilots():
    for k in range(1, 10):
        delta = Q(1, 1 + 3**k)
        rows = [Q(0), Q(0)]
        for z in product(range(2), repeat=k):
            p, q = (channel(k, b, z) for b in range(2))
            a = ((1 - delta) * p - delta * q) / (1 - 2 * delta)
            b = ((1 - delta) * q - delta * p) / (1 - 2 * delta)
            assert min(a, b) >= 0
            assert (1 - delta) * a + delta * b == p
            assert (1 - delta) * b + delta * a == q
            rows[0] += a
            rows[1] += b
        assert rows == [1, 1]
        for widths in ((k, k), (k, k, k + 3)):
            errors = [Q(1, 1 + 3**j) for j in widths]
            atoms = tuple(product(range(2), repeat=len(widths)))
            r = len(atoms)
            for e in errors:
                r *= e
            for x in atoms:
                residual = []
                for o in atoms:
                    p = Q(1)
                    for a, b, e in zip(x, o, errors):
                        p *= e if a != b else 1 - e
                    u = (p - r / len(atoms)) / (1 - r)
                    assert u >= 0 and u * (1 - r) + r / len(atoms) == p
                    residual.append(u)
                assert sum(residual) == 1
    print("pilot paths through k=9 and both marking laws passed")


def answers(x):
    a, b, c = x
    return a, a ^ b, b ^ c


def prob(x, y):
    d = sum(a != b for a, b in zip(answers(x), answers(y)))
    return Q(2 ** (3 - d), 27)


def tau(o, y):
    return (o[0] ^ y[0] ^ o[2] ^ y[2]) - (o[1] ^ y[1])


def sign(o, y):
    return 1 if o[2] == y[2] else -1


def inverse(o, x):
    return (8 - Q(8, 9) * sign(o, x)) * tau(o, x)


def check_tests():
    for o in BITS:
        assert sum(inverse(o, x) for x in BITS) == 0
        assert inverse(o, o) == 0
        for y in BITS:
            def mean(f):
                return sum(prob(x, y) * f(x) for x in BITS)

            assert mean(lambda x: tau(o, x)) == Q(tau(o, y), 9)
            assert mean(lambda x: tau(o, x) * sign(o, x)) == Q(tau(o, y) * sign(o, y), 3)
            assert mean(lambda x: inverse(o, x)) == 8 * prob(o, y) * tau(o, y)
            for x in BITS:
                assert abs(8 * (x == o) * tau(o, y) - inverse(o, x)) <= Q(80, 9)
            w = o[2] ^ y[2]
            d = Q(3, 7) if w == 0 else -Q(3, 13)
            assert d == Q(9 + 30 * sign(o, y), 91)
            col = sum(prob(x, y) for x in BITS if x[2] == o[2])
            assert prob(o, y) / col == (1 - d) / 4 + d * (
                (o[0] ^ y[0]) == w and o[1] == y[1]
            )
    print("64 sign/reconstruction pairs and 512 bounded contrasts passed")


def check_raw_sampler():
    # Fixed odd pilot lengths. By translation take the true triple to be zero.
    zero = (0, 0, 0)
    for t in (1, 3, 9, 31):
        e = sum(Q(comb(t, j) * 3**j, 4**t) for j in range(t // 2 + 1))
        skip = wrong = Q(0)
        for u, v in product(range(2), repeat=2):
            o = (u, v, 0)
            pilot = e ** (u + v) * (1 - e) ** (2 - u - v)
            avg = {y: Q(0) for y in BITS}
            for f in (1, -1):
                total = Q(0)
                for y in BITS:
                    beta = 1 if y[2] else Q(1, 2)
                    mass = prob(zero, y) * (1 + beta * f * tau(o, y))
                    assert mass >= 0
                    total += mass
                    avg[y] += mass / 2
                    s = y[0] ^ y[2], y[1]
                    if s[int(f == -1)]:
                        skip += pilot * mass / 2
                        # The skip atom cannot depend on the other truth.
                        other = (int(f == -1), int(f == 1), 0)
                        assert prob(other, y) == prob(zero, y)
                    if f * tau(zero, y) == -1:
                        wrong += pilot * mass / 2
                assert total == 1
            assert all(avg[y] == prob(zero, y) for y in BITS)
        assert wrong == (1 + 10 * e) / 27
        assert skip == (17 - 10 * e) / 27
        print(f"t={t}: majority error={e}, skip={skip}, wrong={wrong}")


def main():
    check_continuations()
    check_pilots()
    check_tests()
    check_raw_sampler()
    kappa = (14 * log(28 / 27) + 13 * log(26 / 27)) / 27
    weight = 1 / 81 + 1 / 100
    print("simultaneous bound", 46 / 27 - sqrt(kappa / weight) / 3)
    print("feedback at local floor, nats", weight * (10 / 27)**2 - kappa)


if __name__ == "__main__":
    main()
