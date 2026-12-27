"""Check rank authentication and the signed-piece implementation on finite paths."""
from itertools import permutations, product


def check_ranks(pool, events, ranks):
    # Positive ranks are one-based. Empty maps represent empty intervals.
    lohi = [None]*pool
    steps = []
    for action, i, j in events:
        l, r = lohi[i] or (None, None)
        if action == "join":
            if lohi[j] is None:
                continue
            a, b = lohi[j]
            if r is not None and r+1 != a:
                return False
            lohi[i] = (l if l is not None else a, b)
            lohi[j] = None
        else:
            x = ranks[j]
            if not 1 <= x <= len(ranks):
                return False
            if any(p is not None and p[0] <= x <= p[1] for p in lohi):
                return False
            if l is None:
                lohi[i] = x, x
            elif action == "front" and x == l-1:
                lohi[i] = x, r
            elif action == "back" and x == r+1:
                lohi[i] = l, x
            else:
                return False
            steps.append((x, any(p is not None and p[0] <= x+1 <= p[1] for p in lohi)))
    expected = 1
    for pair in lohi:
        if pair is not None:
            if pair[0] != expected:
                return False
            expected = pair[1]+1
    if expected != len(ranks)+1:
        return False
    for x, earlier in steps:
        if x < len(ranks):
            assert earlier == (ranks.index(x+1) < ranks.index(x))
    for edge in range(len(ranks)+1):
        side = [ranks.index(i) < edge for i in range(1, len(ranks)+1)]
        assert sum(x != y for x, y in zip(side, side[1:])) <= 2*pool
    return True


def replay(pool, events, s):
    short = [[] for _ in range(pool)]
    pieces = [[] for _ in range(pool)]
    made = merges = 0
    for action, i, j in events:
        if action == "join":
            if pieces[i] and pieces[j]:
                pieces[i].extend(pieces[j])
                merges += 1
            elif pieces[i]:
                pieces[i][-1][1].extend(short[j])
            elif pieces[j]:
                pieces[i] = pieces[j]
                pieces[i][0][0].extend(reversed(short[i]))
                short[i] = []
            else:
                short[i].extend(short[j])
            short[j], pieces[j] = [], []
        elif pieces[i]:
            if action == "front":
                pieces[i][0][0].append(j)
            else:
                pieces[i][-1][1].append(j)
        elif action == "front":
            short[i].insert(0, j)
        else:
            short[i].append(j)
        if len(short[i]) > s:
            made += 1
            pieces[i] = [([], short[i])]
            short[i] = []
        assert made == merges + sum(bool(row) for row in pieces)
    raw = []
    for i in range(pool):
        raw.extend(short[i])
        for left, right in pieces[i]:
            raw.extend(reversed(left))
            raw.extend(right)
    return raw


def test(pool, length):
    alphabet = [(a, i, None) for a in ("front", "back") for i in range(pool)]
    alphabet += [("join", i, j) for i, j in permutations(range(pool), 2)]
    paths = failures = 0
    for run in product(alphabet, repeat=length):
        words = [[] for _ in range(pool)]
        steps = []
        size = 0
        for action, i, j in run:
            if action == "join":
                words[i].extend(words[j])
                words[j] = []
            else:
                j = size
                size += 1
                words[i].insert(0 if action == "front" else len(words[i]), j)
            steps.append((action, i, j))
        out = sum(words, [])
        ranks = [out.index(i)+1 for i in range(size)]
        assert check_ranks(pool, steps, ranks)
        for s in range(4):
            assert replay(pool, steps, s) == out
        if size >= 2:
            bad = ranks.copy()
            bad[0], bad[-1] = bad[-1], bad[0]
            assert not check_ranks(pool, steps, bad)
            bad[0] = bad[-1]
            assert not check_ranks(pool, steps, bad)
            failures += 2
        paths += 1
    return paths, failures


if __name__ == "__main__":
    for args in ((2, 6), (3, 4)):
        print(*test(*args), "paths and rejected rank changes", args)
