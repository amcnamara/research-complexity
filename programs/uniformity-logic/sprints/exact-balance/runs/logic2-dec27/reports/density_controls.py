"""Finite supervisor controls for cycling and positive-set certification."""
from itertools import product


def schedules(k):
    schedules_seen = misses = 0
    for indices in product(range(k), repeat=k):
        # At trial i select entry i. Each list has one designated correct entry.
        hits = sum(i == correct for i, correct in enumerate(indices))
        if len(set(indices)) == 1:
            assert hits == 1
        misses += hits == 0
        schedules_seen += 1
    assert schedules_seen == k**k
    assert misses == (k-1)**k
    return schedules_seen, misses


def verify_table(truth, tables, width):
    # The truth is known here solely to implement the premise of the test.
    # An actual computation must pay for testing the positive entries.
    passes = [candidate & ~truth == 0 for candidate in tables]
    surviving = [x for x, ok in zip(tables, passes) if ok]
    largest = max(x.bit_count() for x in surviving)
    assert {x for x in surviving if x.bit_count() == largest} == {truth}
    union = 0
    for candidate in surviving:
        union |= candidate
    assert union == truth
    for bit in range(width):
        mask = sum(1 << i for i, table in enumerate(tables) if (table >> bit) & 1)
        response = any(ok and (mask >> i) & 1 for i, ok in enumerate(passes))
        assert response == bool((truth >> bit) & 1)


def triples(width):
    count = 0
    for truth, left, right in product(range(1 << width), repeat=3):
        row = (truth, left, right)
        # Test every position of the planted vector. Count this triple once.
        for i in range(3):
            verify_table(truth, row[i:] + row[:i], width)
        count += 1
    assert count == 2**(3*width)
    return count


if __name__ == '__main__':
    a = [schedules(k) for k in range(1, 7)]
    b = [triples(width) for width in range(1, 5)]
    total, missed = (sum(col) for col in zip(*a))
    assert (total, missed, sum(b)) == (50069, 16739, 4680)
    assert not any(i == correct for i, correct in enumerate((1, 0)))
    print('schedules and complete misses by list size', a)
    print('totals', total, missed)
    print('ordered triples by bit width', b, 'total', sum(b))
