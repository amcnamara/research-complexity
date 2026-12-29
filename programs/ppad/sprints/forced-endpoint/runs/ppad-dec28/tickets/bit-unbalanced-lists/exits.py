"""First-event controls on prescribed finite trajectories, including both orientations."""

from itertools import combinations, product


def pattern_sets(h):
    all_words = range(1 << h)
    for d in range(3):
        for places in combinations(range(h), d):
            for values in product((0, 1), repeat=d):
                yield frozenset(x for x in all_words
                                if all(((x >> j) & 1) == b for j, b in zip(places, values)))


def trajectory(h, step, guards, small):
    """Projected sequence z(t)=t. A guard raises a bit outside the core."""
    count = 1 << h
    last = count - 1

    def f(x):
        return (x+1) % count

    def g(x):
        return max(x-1, 0)

    def forward(x):
        core = x % count
        out = f(core)
        if small == 'G':
            for j, guard in enumerate(guards):
                if core in guard:
                    out |= count << j
        return out

    def backward(y):
        core = y % count
        out = g(core)
        if small == 'F':
            for j, guard in enumerate(guards):
                if core in guard:
                    out |= count << j
        elif y >= count and step == 'fail':
            out ^= 1
        return out

    if backward(0) != 0 or backward(forward(0)) != 0:
        return None
    hits = [last]  # g(f(last)) differs from last
    for guard in guards:
        positions = [j for j in range(count) if (j if small == 'G' else f(j)) in guard]
        if positions:
            hits.append(min(positions))
    first = min(hits)
    # Verify the prescribed prefix, then test the two possible endings.
    for j in range(first):
        assert forward(j) == j+1 and backward(j+1) == j
    nxt = forward(first)
    if backward(nxt) != first:
        sink = first
    else:
        assert small == 'G' and nxt >= count
        assert backward(forward(nxt)) != nxt
        sink = nxt
    assert sink % count in {first, f(first)}
    return first, sink % count, sink >= count


def check():
    for h in (2, 4, 7):
        masks = list(pattern_sets(h))
        assert len(masks) == 1+2*h*h
        for small in ('F', 'G'):
            count = 1 << h
            times = {count-1}
            for guard in masks:
                times.add(min(j for j in range(count)
                              if (j if small == 'G' else (j+1) % count) in guard))
            labels = times | {(j+1) % count for j in times}
            tests, off, actual = 0, 0, set()
            for size in range(3):
                for guards in combinations(masks, size):
                    for step in (('keep', 'fail') if small == 'G' else ('keep',)):
                        run = trajectory(h, step, guards, small)
                        if run is None:
                            continue
                        t, y, outside = run
                        assert t in times and y in labels
                        tests += 1
                        off += outside
                        actual.add(y)
            assert (off > 0) == (small == 'G')
            assert len(labels) <= 4*(1+h*h)
            if h == 7:
                assert len(actual) < count//2
            print(h, small, tests, 'valid', off, 'outside',
                  len(actual), 'different sinks in', len(labels), 'listed labels')
    # The same first failing test can yield the current or following label.
    trigger = (frozenset({2}),)
    assert trajectory(2, 'fail', trigger, 'G') == (2, 2, False)
    assert trajectory(2, 'keep', trigger, 'G') == (2, 3, True)


if __name__ == '__main__':
    check()
