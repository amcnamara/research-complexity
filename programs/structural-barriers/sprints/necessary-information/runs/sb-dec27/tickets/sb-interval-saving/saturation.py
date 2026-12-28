"""Finite checks for sampling.md, with exact integer counts."""
from fractions import Fraction as F
from itertools import combinations, product


def example(t):
    k = t*t
    labels = list(product(range(k), repeat=2))
    by_coordinate = [{(a, b) for a, b in labels if (b-a-j) % k < t} for j in range(k)]
    for edges in by_coordinate:
        assert len(edges) == k*t
        for side in [0, 1]:
            for u in range(k):
                assert sum(pair[side] == u for pair in edges) == t
    assert all(sum(e in edges for edges in by_coordinate) == t for e in labels)

    def check(revealed):
        left = 0
        for edges in by_coordinate:
            seen = set(revealed) & edges
            xs = {a for a, _ in seen}
            ys = {b for _, b in seen}
            remaining = {(a, b) for a, b in edges if a not in xs and b not in ys}
            assert len(remaining) >= k*t-2*t*len(seen)
            left += len(remaining)
        assert left >= k*k*t-2*t*t*len(revealed)
        assert 2*left >= k*k*t
        return left

    cap = k*k//(4*t)
    if t == 2:
        tests = [v for size in range(cap+1) for v in combinations(labels, size)]
    else:
        tests = [labels[:cap], labels[-cap:], labels[::4][:cap],
                 [labels[0]]*cap, sorted(labels, key=lambda p: p[::-1])[:cap]]
    print('t', t, 'cap', cap, 'samples', len(tests),
          'minimum remaining fraction', F(min(map(check, tests)), k*k*t))


def check_law():
    bits = list(product(range(2), repeat=2))
    value = F(0)
    for answer in (0, 1):
        event = [pair for pair in bits if max(pair) == answer]
        means = [F(sum(p[i] for p in event), len(event)) for i in (0, 1)]
        value += F(len(event), len(bits))*means[0]*means[1]
    assert value-F(1, 4) == F(1, 12)


if __name__ == '__main__':
    check_law()
    for t in (2, 3, 4, 5):
        example(t)
