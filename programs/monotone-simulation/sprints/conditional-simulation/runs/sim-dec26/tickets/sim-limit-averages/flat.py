"""Integer checks of two-class rounding and the loss from selecting columns."""
from itertools import combinations, product
from math import comb
from random import Random


def exchange():
    rng = Random(4151)
    runs = steps = increases = active = 0
    for n in range(3, 12):
        for k in range(1, n):
            for den in (2, 3, 5, 7):
                for _ in range(12):
                    # The scaled masses have units 1/den and sum k in each class.
                    start = [0]*(2*n)
                    for offset in (0, n):
                        for _ in range(den):
                            for i in rng.sample(range(offset, offset+n), k):
                                start[i] += 1
                    levels = 5
                    columns = [[rng.randrange(levels+1) * (1 if i < n else -1)
                                for i in range(2*n)] for _ in range(7)]
                    weights = [rng.randrange(1, 5) for _ in columns]
                    L = sum(weights)

                    def values(x):
                        return [sum(b*c for b, c in zip(x, col)) for col in columns]

                    base = values(start)

                    def potential(x):
                        square = sum(w*(v-u)**2 for w, v, u in zip(weights, values(x), base))
                        return 2*square + L*levels**2*sum(t*(den-t) for t in x)

                    x = start.copy()
                    active += int(any(0 < t < den for t in start))
                    for offset in (0, n):
                        while True:
                            frac = [i for i in range(offset, offset+n) if 0 < x[i] < den]
                            if not frac:
                                break
                            i, j = frac[:2]

                            def move(t):
                                y = x.copy()
                                y[i] += t
                                y[j] -= t
                                return y

                            a = move(-min(x[i], den-x[j]))
                            b = move(min(den-x[i], x[j]))
                            z = min((a, b), key=potential)
                            assert potential(z) <= potential(x)
                            x = z
                            steps += 1
                    assert set(x) <= {0, den} and sum(x[:n]) == sum(x[n:]) == den*k
                    assert potential(x) <= 2*L*levels**2*den**2*k
                    diff = sum(w*(max(z, 0)-max(u, 0)) for w, z, u in
                               zip(weights, values(x), base))
                    assert diff**2 <= L**2*levels**2*den**2*k
                    increases += diff > 0
                    runs += 1
    assert increases
    print("rounding cases", runs, "fractional", active, "moves", steps,
          "positive changes", increases)


def sharp():
    examples = 0
    for k in range(1, 257):
        d = comb(2*k, k)
        a = sum(comb(k, j)**2 * max(2*j-k, 0) for j in range(k+1))
        # Mean positive gap = a / (2*k*d), bounded below by 1/(8 sqrt(3k)).
        assert 48*a*a >= k*d*d
        assert a*a <= 4*k*d*d
        if k <= 5:
            sets = list(map(set, combinations(range(2*k), k)))
            for y in sets:
                assert sum(max(2*len(y & c)-k, 0) for c in sets) == a
                examples += 1
            # Uniform mixture over y has zero gap on each column.
            for c in sets:
                assert sum(2*len(y & c)-k for y in sets) == 0
    print("hypergeometric sizes", k, "explicit flat sets", examples)


def two_columns():
    # Independently solve the two-column selector problem by its breakpoints.
    from fractions import Fraction as Q
    cases = strict = 0
    for rows in product(product(range(-2, 3), repeat=2), repeat=3):
        def payoff(s, t):
            return min(s*x+t*y for x, y in rows)
        corners = [(s, t) for s, t in product((0, 1), repeat=2)]
        points = list(corners)
        for (x, y), (u, v) in combinations(rows, 2):
            if y != v:
                points.append((1, Q(u-x, y-v)))
            if x != u:
                points.append((Q(v-y, x-u), 1))
        common = max(payoff(s, t) for s, t in points if 0 <= s <= 1 and 0 <= t <= 1)
        after = min(max(x, 0)+max(y, 0) for x, y in rows)
        assert 0 <= common <= after
        strict += common < after
        cases += 1
    print("two-column games", cases, "strict after selection", strict)


if __name__ == "__main__":
    exchange()
    sharp()
    two_columns()
