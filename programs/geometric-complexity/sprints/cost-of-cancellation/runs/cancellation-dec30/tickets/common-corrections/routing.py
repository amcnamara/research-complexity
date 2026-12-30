"""Integer tests for simultaneous prefix readings. Weights scaled by eight."""
from itertools import accumulate, product


def schedule(values):
    # Small fixed insertion network for testing the identities.
    values = list(values)
    trace = []
    for end in range(1, len(values)):
        for i in reversed(range(end)):
            x, y = values[i:i + 2]
            trace.append((i, x, y))
            values[i:i + 2] = min(x, y), max(x, y)
    return values, trace


def gather(intervals, queries):
    ranges = intervals + [(t, t) for t in queries]
    starts, trace = schedule(a for a, _ in ranges)
    ends, _ = schedule(b for _, b in ranges)
    tags = []
    val = 0
    for i, (s, e) in enumerate(zip(starts, ends)):
        assert s <= e and (i + 1 == len(starts) or e <= starts[i + 1])
        tags.append(val)
        val += e - s
    for i, x, y in reversed(trace):
        a, b = tags[i:i + 2]
        assert 0 <= b - a <= abs(x - y)
        v = min(b - a, max(0, x - y))
        tags[i:i + 2] = a + v, b - v
    return [2 * t for t in tags[len(intervals):]]


def routed(x, requests):
    """(index moved to front or None, query) per request."""
    p = list(accumulate(x, initial=0))
    intervals = [(a + w // 4, a + 3 * w // 4) for a, w in zip(p, x)]
    queries = []
    for m, t in requests:
        if m is None:
            queries.append(t)
        else:
            queries.extend((min(t, p[m + 1]) - x[m], max(t, p[m + 1])))
    values = gather(intervals, queries)
    for t, value in zip(queries, values):
        assert value == 2 * sum(max(0, min(t, b) - a) for a, b in intervals)
    it = iter(values)
    return [next(it) if m is None else x[m] + next(it) + next(it) - p[m + 1]
            for m, _ in requests]


def split(weights, r):
    p = list(accumulate(weights, initial=0))
    return [min(w, max(0, r - a)) for w, a in zip(weights, p)]


def test():
    queries = bands = 0
    for n in range(1, 5):
        for x in product([0, 8, 16, 24], repeat=n):
            d = min(x) // 8
            requests = []
            answers = []
            for m in [None, *range(n)]:
                xs = list(x)
                if m is not None:
                    xs.insert(0, xs.pop(m))
                partial = list(accumulate(xs, initial=0))
                for l, a in enumerate(partial):
                    if m is not None and not l:
                        continue
                    for t in (a - d, a, a + d):
                        requests.append((m, t))
                        answers.append((xs, l, a))
                for t in (-13, 0, 1, 5, 6, 9, 19, 22, 45, 119):
                    requests.append((m, t))
                    answers.append((xs, None, None))
            for start in range(0, len(requests), 10):
                got = routed(x, requests[start:start + 10])
                for r, (xs, l, a) in zip(got, answers[start:start + 10]):
                    queries += 1
                    assert 0 <= r <= sum(x)
                    parts = split(xs, r)
                    assert sum(parts) == r
                    if l is not None:
                        bands += 1
                        assert r == a and parts == xs[:l] + [0] * (n - l)
    print(f"{queries} queries, {bands} plateau and allocation checks")


if __name__ == "__main__":
    test()
