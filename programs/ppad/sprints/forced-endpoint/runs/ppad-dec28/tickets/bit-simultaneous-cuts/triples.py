"""Exercise the entire small three-pin layout and the two-sided guards."""
from collections import Counter
from itertools import permutations, product
from random import Random

from lists import Print


def check(m, r, n, triples, exhaustive=False):
    # The tested literals are A, K, B. Stop at A false with zero,
    # K false with one, B false with zero, otherwise one.
    rng = Random(321)
    times = Counter()
    sides = Counter()
    settings = 0
    for indices in triples:
        for signs in product((0, 1), repeat=3):
            trial = Print(m, r, list(zip(indices, signs)), [0, 1, 0, 1], joint=True)
            assert trial.n == n
            settings += 1
            sides[tuple(i // n for i in indices)] += 1
            base = trial.word([0]*(2*n))
            for values in product((0, 1), repeat=2*n if exhaustive else 3):
                if exhaustive:
                    bits = list(values)
                else:
                    bits = [rng.randrange(2) for _ in range(2*n)]
                    for i, v in zip(indices, values):
                        bits[i] = v
                a, k, b = (bits[i] == sign for i, sign in zip(indices, signs))
                step, answer = trial.check(bits, base)
                assert answer == int(a and (not k or b))
                times[step] += 1
    print(m, settings, len(sides), sum(times.values()), sorted(times.items()), flush=True)


if __name__ == "__main__":
    check(104, 1, 4, permutations(range(8), 3))
    # Both maps pointing from and to the same row, both orders.
    check(104, 1, 4, [(0, 4, 1), (4, 0, 5)], exhaustive=True)
    # Three bits of one field, same row in different maps and
    # different rows. There are seven data rows on each side.
    check(175, 3, 42, [(0, 1, 2), (42, 44, 43), (0, 42, 1), (42, 1, 43),
                        (0, 3, 43), (42, 45, 0), (12, 49, 26), (54, 2, 62)])
