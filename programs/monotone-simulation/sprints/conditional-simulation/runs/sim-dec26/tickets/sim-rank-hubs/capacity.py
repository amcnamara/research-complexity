"""Pointwise capacity under nested and nonnested gain sets, and rank gaps."""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def assignment():
    # Finite parameters chosen to make capacities bind in the nested case.
    rng = Random(100404)
    n, p, delta, take = 4096, 128, Fraction(1, 2), 3
    capacity = 8 * take // delta
    positions = [p * 2**i for i in range(6)]
    tested = saturated = memberships = 0
    for kind in ["nested", "rotated", "shuffled", "nested-reverse"]:
        for _ in range(8):
            sets = {}
            for l in positions:
                options = list(range(n))
                if kind == "rotated":
                    start = rng.randrange(n)
                    options = options[start:] + options[:start]
                elif kind == "shuffled":
                    rng.shuffle(options)
                if kind == "nested-reverse":
                    options.reverse()
                # Simulate the lower bound after (5) on the remaining choices.
                sets[l] = options[:int(delta*l/2)]
            load = Counter()
            for t in range(p, n+1):
                l = max(u for u in positions if u <= t)
                assert l <= t < 2*l and len(sets[l]) >= delta*t/4
                chosen = []
                for f in sets[l]:
                    if load[f] < capacity:
                        chosen.append(f)
                        load[f] += 1
                        saturated += load[f] == capacity
                        if len(chosen) == take:
                            break
                assert len(set(chosen)) == take
                memberships += take
                tested += 1
            assert max(load.values()) <= capacity
    assert saturated
    return tested, memberships, saturated


def omissions():
    # Track all attainable ranks including a hypothetical extra rank k.
    # Each column represents a different initial rank, testing jumps.
    tested = steps = jumps = 0
    for n in range(1, 17):
        for flags in product((False, True), repeat=n):
            k = sum(flags)
            if not k:
                continue
            minima = list(range(k+1))
            before = 0
            for flag in flags:
                # A higher predecessor cannot give a smaller successor than
                # the minimum here, since forcing costs one rank at equality.
                jumps += sum(flag and low > before for low in minima)
                minima = [low + (flag and low == before) for low in minima]
                before += flag
                assert minima == [max(start, before) for start in range(k+1)]
                steps += 1
            assert set(minima) == {k}
            tested += 1
    return tested, steps, jumps


if __name__ == "__main__":
    print("positions, assignments, full slots", assignment())
    print("schedules, steps, hits above target", omissions())
