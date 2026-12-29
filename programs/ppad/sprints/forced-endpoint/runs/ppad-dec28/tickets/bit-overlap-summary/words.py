"""Exhaust the small signed words, exclusion rules and reciprocal proposals."""
from itertools import combinations, product
from collections import Counter

POS = (0, 1, 2, 3)
NEG = (4, 5, 6)
DIGITS = POS+NEG
FREE = ((0, 1, 4), (2, 3, 5))


def signs(v):
    return (-1) ** sum(c in NEG for c in v)


def switch(v, i, c):
    return v[:i]+(c,)+v[i+1:]


def pairs(d):
    return {key: val for a, b in zip((c for c in POS if c not in d),
                                     (c for c in NEG if c not in d), strict=True)
            for key, val in ((a, b), (b, a))}


OUT = [pairs(d) for d in FREE]
BASE = pairs((0,))
LOCAL = {1: 4, 4: 1, 3: 5, 5: 3}


def excluded(v, f):
    n = len(f)
    for i, c in enumerate(v):
        row = int(i >= n and v[f[i-n]] in NEG)
        if c in OUT[row]:
            return switch(v, i, OUT[row][c])
    return None


def base(v):
    for i, c in enumerate(v):
        if c:
            return switch(v, i, BASE[c])
    return None


def legal(f, v):
    n = len(f)
    return (all(c in FREE[0] for c in v[:n])
            and all(v[n+j] in FREE[int(v[p] in NEG)] for j, p in enumerate(f)))


def word_test(f, v):
    # One subset-image equality, plus syntax.
    n = len(f)
    if any(c not in FREE[0] for c in v[:n]):
        return False
    if any(c not in FREE[0]+FREE[1] for c in v[n:]):
        return False
    return tuple(j for j in range(n) if v[n+j] in FREE[1]) == tuple(
        j for j, p in enumerate(f) if v[p] in NEG)


def bucket(f, h):
    n = len(f)
    message = []
    for i in range(n):
        A = tuple(j for j in range(n) if f[j] == i)
        ranks = tuple(combinations(range(n), len(A)))
        q = ranks.index(A) // (h+1)
        message.append((len(A), q))
    return tuple(message)


def mate(v, info, h, role):
    n = len(info)
    for j, c in enumerate(v[n:], n):
        if c in LOCAL:
            return switch(v, j, LOCAL[c]), 0
    for i, c in enumerate(v[:n]):
        if c == 0:
            continue
        d, q = info[i]
        options = tuple(combinations(range(n), d))[q*(h+1):(q+1)*(h+1)]
        assert 1 <= len(options) <= h+1
        for k, T in enumerate(options):
            w = list(v)
            w[i] = 4 if c == 1 else 1
            for j in T:
                w[n+j] = 2 - w[n+j]
            if k+1 == len(options):
                return tuple(w), k
            if role(tuple(w)):
                return tuple(w), k+1
    return None, 0


def check():
    stats = Counter()
    for n in range(1, 4):
        for f in product(range(n), repeat=n):
            stats["tables"] += 1
            free = set()
            for v in product(DIGITS, repeat=2*n):
                stats["words"] += 1
                w = excluded(v, f)
                assert (w is None) == legal(f, v) == word_test(f, v)
                if w is None:
                    free.add(v)
                else:
                    assert excluded(w, f) == v and signs(v) == -signs(w)
                b = base(v)
                if b is None:
                    assert not any(v)
                else:
                    assert base(b) == v and signs(v) == -signs(b)
            # Subdividing the base edges inserts one internal vertex per
            # positive word. The initial all-zero word has the fresh source.
            assert len(free) == 3 ** (2*n)
            assert sum(map(signs, free)) == 1
            for j in range(2*n+1):
                per_prefix = Counter()
                for v in free:
                    per_prefix[v[:j]] += signs(v[j:])
                assert len(per_prefix) == 3**j
                assert set(per_prefix.values()) == {1}
                stats["prefixes"] += len(per_prefix)
            for h in range(4):
                message = bucket(f, h)
                pairs_now = {}
                for v in free:
                    w, calls = mate(v, message, h, free.__contains__)
                    assert calls <= h
                    stats["proposals"] += 1
                    stats["queries"] += calls
                    if w is not None:
                        assert w in free and signs(w) == -signs(v)
                        pairs_now[v] = w
                assert all(pairs_now[w] == v for v, w in pairs_now.items())
                assert free - set(pairs_now) == {(0,)*(2*n)}
    print(dict(stats))


if __name__ == "__main__":
    check()
