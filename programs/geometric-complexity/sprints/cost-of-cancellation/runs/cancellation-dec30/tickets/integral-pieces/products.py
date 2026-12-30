"""Independent finite checks for the common-addition control in products.md."""
from itertools import product


def check(m):
    choices = list(product((0, 1), repeat=m))
    points = {a: tuple((v, 1 - v) for v in a) for a in choices}
    for a in choices:
        p = points[a]
        assert sum(pair[h] for pair, h in zip(p, a)) == 0
        # Each factor of a maximizing face includes the origin and p.
        for b in choices:
            q = points[b]
            joined = [(x[0] + y[0], x[1] + y[1]) for x, y in zip(p, q)]
            capacity = sum(min(pair) for pair in joined)
            assert capacity == sum(j != k for j, k in zip(a, b))
            assert (capacity == 0) == (a == b)
            assert capacity == sum(pair[h] for pair, h in zip(joined, a))
    return len(choices)**2


def split_tests():
    count = 0
    for cap in (1, 2):
        states = [(a, b, u) for a, b in product(range(cap + 1), repeat=2)
                  for u in range(min(a, b) + 1)]
        # Order polytope layers at integral samples; both signs of every weight.
        for state in states:
            layers = [tuple(int(x >= level) for x in state) for level in range(1, cap + 1)]
            assert tuple(map(sum, zip(*layers))) == state
            assert all(z <= min(x, y) for x, y, z in layers)
        for c, d, h in product(range(-2, 3), repeat=3):
            optimum = cap * max(0, c, d, c + d, c + d + h)
            for a, b, u in states:
                assert c*a + d*b + h*u <= optimum
                count += 1
            assert any(c*a + d*b + h*u == optimum for a, b, u in states)
    return count


if __name__ == "__main__":
    print("ordered sign pairs", sum(check(m) for m in range(1, 9)))
    print("order block score tests", split_tests())
