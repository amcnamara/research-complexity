"""Local tests for pairwise exclusion and the derivative rank argument."""
from itertools import combinations, product


def four_bits():
    # X, old Y, later Z, another still free R. The RZ interaction tests
    # the case in which the old target is not the last interacting one.
    cases = forced = exceptional = repeated = 0
    for a, b, c, d, ab, ac, ad, bc, bd, cd in product((-1, 0, 1), repeat=10):
        if not ac:
            continue
        score = {
            (x, y, z, r): a*x+b*y+c*z+d*r+ab*x*y+ac*x*z+ad*x*r+bc*y*z+bd*y*r+cd*z*r
            for x, y, z, r in product((0, 1), repeat=4)
        }
        mn = min(score.values())
        for e in (0, 1):
            cases += 1
            misses = sum(
                all(score[x, x ^ e, z, r] == mn for z, r in product((0, 1), repeat=2))
                for x in (0, 1)
            )
            if cd:
                assert misses == 0
            if not bc or cd:
                assert misses <= 1
                forced += misses
            elif misses == 2:
                exceptional += 1
            # At a repeated target, the old and later parity coincide.
            if ac == 1 - 2*e:
                for y, r in product((0, 1), repeat=2):
                    assert any(score[x, y, x ^ e, r] > mn for x in (0, 1))
                    repeated += 1
    assert forced and exceptional
    return cases, forced, exceptional, repeated


def square():
    count = 0
    for a, b, c, d in product(range(5), repeat=4):
        if a + d == b + c:
            if a + d == 0 or b + c == 0:
                assert a == b == c == d == 0
            count += 1
    return count


def deletion():
    # Distinct traces after deletions span because a nontrivial binary
    # linear relation would eliminate at least half of a cube.
    k = 4
    traces = tuple(range(1 << k))
    checks = 0
    for removed in combinations(traces, (1 << (k-1)) - 1):
        span = {0}
        for x in traces:
            if x not in removed:
                span |= {x ^ y for y in span}
        # Full rank mod 2 implies full rank over the reals.
        assert len(span) == len(traces)
        checks += 1
    return checks


def coloring():
    count = 0
    choices = [
        [s for k in range(min(2, i) + 1) for s in combinations(range(i), k)]
        for i in range(6)
    ]
    for earlier in product(*choices):
        colors = []
        for neighbors in earlier:
            taken = {colors[i] for i in neighbors}
            colors.append(min({0, 1, 2} - taken))
        assert all(colors[i] != colors[j] for j, group in enumerate(earlier) for i in group)
        count += 1
    return count


if __name__ == "__main__":
    print("Two positions: tests, unique misses, double misses at exceptions, repeats",
          *four_bits())
    print("Affine squares, deleted-trace sets, orders", square(), deletion(), coloring())
