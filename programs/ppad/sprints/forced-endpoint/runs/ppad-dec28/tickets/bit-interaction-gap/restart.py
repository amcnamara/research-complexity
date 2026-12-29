"""Endpoint trials with a genuine incoming edge and reverse-chain validation."""
from collections import Counter
from itertools import product
from random import Random

from orbit import back, checkpoints, dictionary, endpoint


def word(S, u):
    vertices = [u]
    for _ in S:
        vertices.append(S[vertices[-1]])
    return tuple(vertices[1:])


def table(catalogue, b):
    n = len(catalogue[0])
    answer = {}
    for u in range(n):
        words = {S: word(S, u) for S in catalogue}
        counts = Counter(x[:j] for x in words.values() for j in range(n+1))
        by_word = {}
        for x in set(words.values()):
            cp = checkpoints(x, counts, b)
            ranks = [dictionary(counts, b, x[:i], j-1).index(x[:j-1])
                     for i, j in zip(cp, cp[1:])]
            by_word[x] = (cp, ranks)
        answer[u] = (counts, by_word)
    return answer


def reverse(P, u, v, i):
    seen = []
    for _ in range(i):
        if v == u:
            return None
        seen.append(v)
        v = P[v]
    return tuple(reversed(seen)) if v == u else None


def height(P, v):
    return next((i for i in range(len(P)) if back(P, v, i) is not None), None)


def run(S, P, b, tbl):
    sinks = {v for v in range(1, len(S)) if S[P[v]] == v and P[S[v]] != v}
    assert P[0] == 0 and S[0] and P[S[0]] == 0
    # Extra bookkeeping for checks only.
    visited = []
    depth = -1
    u = 0
    while True:
        h = height(P, u)
        assert h is not None and h > depth
        assert u == 0 or S[P[u]] == u
        x = word(S, u)
        path = (u,) + x
        t = next(k for k in range(len(S)) if P[path[k+1]] != path[k])
        sink = path[t]
        depth = h+t
        assert sink in sinks and sink not in visited and depth == height(P, sink)
        visited.append(sink)
        counts, words = tbl[u]
        cp, ranks = words[x]
        a, c = 0, len(cp)-1
        left_history = ()

        def test(k):
            i = cp[k]
            if not 0 < i <= len(S) or P[path[i]] != path[i-1]:
                return None
            return reverse(P, u, path[i], i)

        # Check every candidate for the single-path case, with cycles allowed.
        if len(sinks) == 1:
            assert all((test(k) is not None) == (cp[k] <= t)
                       for k in range(1,len(cp)))
        while c-a > 1:
            k = (a+c)//2
            rev = test(k)
            if rev is None:
                c = k
            else:
                a, left_history = k, rev
        lo, hi = cp[a], cp[c]
        assert t < hi
        options = dictionary(counts, b, left_history, hi-1) if counts[left_history] else []
        offered = 0
        if ranks[a] < len(options):
            prop = (u,) + options[ranks[a]] + path[hi:hi+1]
            stop = next((j for j in range(lo, len(prop)-1) if P[prop[j+1]] != prop[j]), None)
            if stop is not None:
                offered = prop[stop]
        if lo <= t:
            assert offered == sink
        if endpoint(S, P, offered):
            assert len(visited) <= len(sinks)
            return offered, len(visited)
        assert lo > t and path[lo] != u
        u = path[lo]


def small():
    maps = list(product(range(4), repeat=4))
    cat = [S for S in maps if S[0]]
    for b in (1,2,3):
        ctrl = table(cat, b)
        counts = Counter()
        for S in cat:
            for P in maps:
                if P[0] or P[S[0]]:
                    continue
                v, visits = run(S, P, b, ctrl)
                assert endpoint(S,P,v)
                counts[visits] += 1
        print("four vertices", b, dict(counts))


def many():
    rng = Random(63)
    size = 8
    samples = [tuple(range(1, size))+(size-1,)]
    samples.extend((rng.randrange(1, size),) + tuple(rng.randrange(size) for _ in range(size-1))
                   for _ in range(511))
    for b in (1,3):
        counts = Counter()
        ctrl = table(samples, b)
        for S in samples:
            for _ in range(32):
                P = [rng.randrange(size) for _ in range(size)]
                P[0] = P[S[0]] = 0
                v, visits = run(S, P, b, ctrl)
                assert endpoint(S, P, v)
                counts[visits] += 1
        print("eight vertices", b, dict(counts))


def restart_example():
    # All vertices are (colour,a,b,c), high bit first. The colour output
    # vanishes, so unused copies at colour one are isolated.
    S = tuple(4+(v >> 1 & 3) for v in range(16))
    alternative = tuple(4+(v >> 1 & 2) for v in range(16))
    P = tuple(4*(v & 1)+2*int((v & 6) == 6) for v in range(16))
    ctrl = table([S, alternative], 1)
    assert ctrl[0][1][word(S,0)][0] == [0,3,17]
    assert {(x,S[x]) for x in range(16) if P[S[x]] == x} == {(0,4), (6,7)}
    assert run(S,P,1,ctrl) == (7,2)
    print("verified restart on two paths at locality two")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small()
    many()
    restart_example()
