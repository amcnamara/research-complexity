"""Replay the two automorphism groups and the simultaneous trial switches."""

from itertools import permutations


def edge(a, b):
    return tuple(sorted((a, b)))


def rename(graph, perm):
    return {edge(perm[a], perm[b]) for a, b in graph}


def swap(*pairs):
    d = {}
    for a, b in pairs:
        assert a != b and a not in d and b not in d
        d[a], d[b] = b, a
    return tuple(d.get(x, x) for x in range(14))


def word_action(old, new, word):
    out = list(range(14))
    for group, p in word:
        fixed = (old, new)[group]
        assert rename(fixed, p) == fixed
        out = [p[j] for j in out]
    return tuple(out)


def check():
    # Two old triples, three singles and two isolates. Promote 0--1 by 0--6.
    old = {(0, 1), (2, 3), (4, 5), (8, 9), (8, 10), (11, 12), (11, 13)}
    new = old | {(0, 6)}
    s = 7
    words = {6: [(0, swap((s, 6)))]}

    def conjugate(g, p, w):
        return [(g, p), *w, (g, p)]

    words[1] = conjugate(1, swap((1, 6)), words[6])
    words[0] = conjugate(0, swap((0, 1)), words[1])
    for a in (2, 4):
        p = swap((0, a), (1, a+1))
        for b in range(2):
            words[a+b] = conjugate(0, p, words[b])
    for a in (8, 11):
        p = swap((0, a), (1, a+1), (6, a+2))
        words[a] = conjugate(1, p, words[0])
        for b, c in permutations((a+1, a+2)):
            words[b] = conjugate(1, swap((0, a), (1, c), (6, b)), words[6])
    for j, w in words.items():
        assert word_action(old, new, w) == swap((s, j))
        assert sum(g for g, _ in w) <= (2 if j < 6 else 4)

    # The temporary position and the promoted isolate are both restored.
    checks = trials = 0
    for image in permutations(range(8, 14)):
        word = []
        for x, y in enumerate(image):
            word += words[x] + words[y] + words[x]
        p = word_action(old, new, word)
        assert p == swap(*enumerate(image))
        assert sum(g for g, _ in word) <= 48
        checks += 1
        forward = (old - {(0, 1)}) | {(0, 2), (1, 4)}
        if rename(forward, p) == forward:
            source = (forward - {edge(p[0], p[2]), edge(p[1], p[4])}) | {edge(p[0], p[1])}
            assert source == rename(old, p)
            trials += 1
    assert (checks, trials) == (720, 8)
    return len(words), checks, trials


if __name__ == "__main__":
    print("swaps, block correspondences, aligned reverse switches", check())
