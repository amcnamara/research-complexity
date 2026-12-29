"""End ranges, skipped controls, full task trials, and the extra earlier gain."""
from itertools import combinations


def digits(a, h):
    assert 0 <= a < 1 << h
    return tuple(map(int, format(a, f"0{h}b")))


def marked(a, h, t):
    p = digits(a, h)
    return p[:-t]+(1-p[-t-1],)+p[-t:]


def cover(n, count, d):
    sets = [{x for x in range(n) if (x & i).bit_count() % 2} for i in range(1, count+1)]
    for a, b in combinations(sets, 2):
        assert len(a-b) == len(b-a) == n//4 > d
    return sets


def bridge(h, t):
    words = [marked(a, h, t) for a in range(1 << h)]
    assert words == sorted(set(words))
    n = 0
    for u, x in enumerate(words):
        for y in words[u+1:u+(1 << t)]:
            if x[:-t-2] != y[:-t-2]:
                assert x[-t-2:-t] != y[-t-2:-t]
                assert sum(i < j for i, j in zip(x[:-t], y[:-t])) >= 2
                n += 1
    # Without the extra digit a carry at a more significant place can
    # witness a drop anywhere in the suffix, even in one adjacent step.
    a = 1 << (t+1)
    x, y = digits(a-1, h), digits(a, h)
    assert sum(i < j for i, j in zip(x[:-t], y[:-t])) == 1
    assert all(i > j for i, j in zip(x[-t:], y[-t:]))
    return n


def replay(k, baseline):
    # A task has weights 0..6. The top is 6 and minimum success is 1.
    # Include all seven test values before a choice is frozen.
    n, d, m, t = 8, 1, 13, 7
    h = k-3
    count = k-8-t
    sets = cover(n, count, d)
    controls = set(range(n))
    ordinary = list(range(n, m))

    def rank(z):
        return (baseline+sum(z))//2 + sum(x > 1 for x in z)

    u = rank([6]*m)
    a0 = rank([1]*m)
    B = (n+d)*4
    Q = 1 << (h-4)
    assert 2*B < (1 << t) <= Q
    low = -max(0, a0-B) % Q
    high = (-u-1) % Q
    assert u+Q < 1 << h
    points = pooled = edges = 0
    for index, A in enumerate(sets):
        j = 6+index  # zero-based position in the physical word
        order = sorted(A)+ordinary+sorted(controls-A)
        all_words = set()
        for skip in [set()] + [{x} for x in range(m)]:
            frozen = [6]*m
            prev = None
            for block in order:
                choices = []
                for w in range(7):
                    z = list(frozen)
                    z[block] = w
                    moved = {i for i in controls if z[i] < 6}
                    live = [i for i, C in enumerate(sets) if moved <= C]
                    a = rank(z)
                    if not live:
                        assert block in controls-A and abs(a-a0) <= B
                        word = (0, 0)+marked(a+low, h, t)
                    elif len(live) == 1:
                        assert live == [index]
                        data = digits(a, h)
                        word = (0, 1)+data[:j-2]+(1,)+data[j-2:]
                    else:
                        assert block in A and u-B <= a <= u
                        word = (1, 1)+marked(a+high, h, t)
                    assert word[j] == word[1]
                    all_words.add(word)
                    choices.append(word)
                    points += 1
                assert choices == sorted(choices)
                assert min(choices[1:]) == choices[1] < choices[2]
                if prev is not None:
                    assert prev == choices[-1]
                frozen[block] = 6 if block in skip else 1
                prev = choices[frozen[block]]
        for x, y in combinations(sorted(all_words), 2):
            assert x[j] <= y[j]
            if x[j] < y[j]:
                assert x[1] < y[1]
                edges += 1
            pooled += 1
    return points, pooled, edges


if __name__ == "__main__":
    gains = sum(bridge(h, t) for h in range(4, 12) for t in range(1, h-1))
    totals = [0, 0, 0]
    for k in range(17, 23):
        for base in (0, 37, 116, 191, 947, 4003):
            totals = list(map(sum, zip(totals, replay(k, base))))
    print("short crossings", gains, "trials, pooled pairs, tag gains", totals)
