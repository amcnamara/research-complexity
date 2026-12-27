"""Exact two-direction chain check. Cut sets stand for observed core edges."""
from collections import Counter
from functools import cache
from itertools import combinations

M, L = 8, 3
E = range(M)
cuts = tuple(tuple(j for j in E if j not in missed) for missed in combinations(E, 2))


def states():
    for zeros in combinations(E, L):
        yield tuple(int(i not in zeros) for i in E)


@cache
def next_pairs(s):
    out = []
    for i, a in enumerate(s):
        if a != 1:
            continue
        mid = list(s)
        mid[i] = 2
        for j, b in enumerate(s):
            if b == 0:
                end = mid[:]
                end[j] = 1
                out.append((i, j, tuple(mid), tuple(end)))
    return out


def law():
    current = set(states())
    pairs = 0
    for t in range(L):
        back = Counter()
        forward = Counter()
        for s in current:
            for i, j, mid, end in next_pairs(s):
                assert end[j] == 1 and mid[j] == 0
                forward[s, i] += 1
                back[end, j] += 1
                pairs += 1
        assert set(forward.values()) == {L - t}
        assert set(back.values()) == {t + 1}
        for counts in (forward, back):
            for s in {s for s, i in counts}:
                choices = [i for i, a in enumerate(s) if a == 1]
                assert len(choices) == M - L and all(counts[s, i] for i in choices)
                # Every cut sees at least 3 of 5 equally likely first moves.
                for cut in cuts:
                    assert sum(i in cut for i in choices) >= 3
        current = {s for s, i in back}
    print("distinct paired transitions", pairs, "cut sets", len(cuts))


@cache
def scores(s):
    return tuple(sum(s[i] for i in cut) for cut in cuts)


# Each rule is monotone in the scores once earlier answers are fixed.
# The active certificate may be a different cut at each query.
@cache
def word(s, w):
    values = tuple(r+w for r in scores(s))
    u = int(max(values[:7]) >= 7)
    v = int(min(values[7:19]) >= 8) if u else int(min(values[19:]) >= 6)
    selected = ((4, 15), (0, 18), (2, 20), (13, 23))[2*u+v]
    z = int(sum(values[i] >= 6 for i in selected) == 2)
    return (u, v, z)


def chains(s):
    if not next_pairs(s):
        yield (s,)
    for i, j, mid, end in next_pairs(s):
        for tail in chains(end):
            yield (s, mid) + tail


@cache
def bad(s, g):
    x, y = word(s, 0), word(s, g)
    for w in range(g):
        assert x <= word(s, w) <= y
    if x == y:
        return None
    b = next(i for i in range(3) if x[i] != y[i])
    return x[:b]


@cache
def cert(s, g, pref):
    if len(pref) == 0:  # positive OR witness
        return [next(i for i in range(7) if scores(s)[i] + g >= 7)]
    if len(pref) == 1:  # negative AND witness
        indices, threshold = (range(7, 19), 8) if pref[0] else (range(19, 28), 6)
        return [next(i for i in indices if scores(s)[i] < threshold)]
    return ((4, 15), (0, 18), (2, 20), (13, 23))[2*pref[0]+pref[1]]


def prefixes():
    moves = entries = chains_seen = skip = 0
    for initial in states():
        for path in chains(initial):
            chains_seen += 1
            assert all(word(a, w) <= word(b, w) for a, b in zip(path, path[1:]) for w in range(3))
            moves += sum(word(a, 0)[1:] > word(b, 0)[1:] for a, b in zip(path, path[1:]))
            for g in (1, 2):
                labels = [bad(s, g) for s in path]
                for node in set(labels) - {None}:
                    entry = labels.index(node)
                    exit_at = len(labels)-1-labels[::-1].index(node)
                    assert all(p == node for p in labels[entry:exit_at+1])
                    rev = len(node) == 1
                    a, b = (path[exit_at], path[entry]) if rev else (path[entry], path[exit_at])
                    C = cert(a, g, node)
                    assert any(abs(scores(a)[i]-scores(b)[i]) < g for i in C)
                    entries += 1
            # A simultaneous change of two incidences can skip an exact
            # equality, which is attained at the unobserved intermediate word.
            for t in range(L):
                a, mid, b = path[2*t:2*t+3]
                if scores(b)[0] - scores(a)[0] == 2:
                    assert scores(mid)[0] == scores(a)[0] + 1
                    skip += 1
    assert moves and skip
    print("chains", chains_seen, "bad prefix intervals", entries,
          "later-bit reversals", moves, "skipped unit steps", skip)


if __name__ == "__main__":
    law()
    prefixes()
