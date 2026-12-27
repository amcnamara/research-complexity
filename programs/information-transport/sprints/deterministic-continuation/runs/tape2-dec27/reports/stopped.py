"""Finite stopped-path tests. Run python3 -B stopped.py. No MCSP decision."""
from collections import Counter, defaultdict
from itertools import product


def visit_logs(pair):
    # A tile receives two visits before the cut. Each reads a zero delimiter
    # and a payload of three bits. A 1 causes a two-move excursion. A hold
    # on the last bit can change the duration. Store the payload locally.
    # Two later visits use the leading stored bits for their excursions.
    # Between excursions each visit makes one departure to the other tile.
    early = tuple(1 + 2 * x.bit_count() for x in pair)
    late = tuple(1 + 2 * (x >> 2) for x in pair)
    holds = sum(x & 1 for x in pair)
    return early, late, holds


def cost(log):
    e, l, _ = log
    return sum(e), sum(l)


def run(left, right):
    # The route is left, right, left, right in both phases. The later
    # visits consume a fixed tag. Each arrival thus has the same held
    # letter across words. Stop before comparing the stored pairs.
    lx, ly = left
    rx, ry = right
    words = (lx, rx, ly, ry)
    logs = tuple(visit_logs(words[t::2]) for t in range(2))
    moves = tuple(sum(cost(v)[j] for v in logs) for j in range(2))
    return logs, moves, left == right


def products():
    tally = Counter()
    buckets = defaultdict(list)
    pairs = list(product(range(8), repeat=2))
    for pair in pairs:
        buckets[cost(visit_logs(pair))].append(pair)
    for ref in pairs:
        (original, _), totals, accepted = run(ref, ref)
        assert accepted
        for left, right in product(buckets[cost(original)], repeat=2):
            logs, actual, verdict = run(left, right)
            assert actual == totals
            tally['products'] += 1
            tally['reject'] += not verdict
            tally['visit redistributed'] += any(v[:2] != original[:2] for v in logs)
            tally['duration changed'] += sum(v[2] for v in logs) != 2 * original[2]
        for left in pairs:
            _, (p, t), _ = run(left, ref)
            tally['early loss if omitted'] += p < totals[0] and t == totals[1]
            tally['late loss if omitted'] += t < totals[1] and p == totals[0]
    assert len(tally) == 6 and min(tally.values()) > 0
    return dict(tally)


def exposed():
    # Read the next letter without consuming it. On zero leave immediately,
    # on one bounce once before leaving. Stop after that departure.
    good = bad = 0
    for x, y in product(product(range(2), repeat=4), repeat=2):
        if x[0] == y[0]:
            assert 1 + 2 * x[0] == 1 + 2 * y[0]
            good += 1
        else:
            bad += (1 + 2 * x[0] != 1 + 2 * y[0])
    assert good == bad == 128
    return good, bad


if __name__ == "__main__":
    print(products())
    print('preserved and broken exposed-letter tests', exposed())
