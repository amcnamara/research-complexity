"""Uncoloured rank-five support at girth seven. Simple subcubic hosts."""

from collections import Counter


def edge(g, x, y):
    assert x != y and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def union(*parts):
    g = []
    for part in parts:
        n = len(g)
        g.extend({n+v for v in vs} for vs in part)
    return g


def cycle(n):
    assert n >= 3
    return [{(v-1) % n, (v+1) % n} for v in range(n)]


def theta(*lengths):
    g = [set(), set()]
    for n in lengths:
        v = 0
        for _ in range(n-1):
            g.append(set())
            edge(g, v, len(g)-1)
            v = len(g)-1
        edge(g, v, 1)
    return g


def layers(g, r):
    seen = front = {r}
    out = []
    for _ in range(4):
        front = {y for x in front for y in g[x]} - seen
        seen = seen | front
        out.append(front)
    return out


def profile(g, r):
    if not g[r]:
        return "I"
    a, b, c, d = layers(g, r)
    third, fourth = set(), set()
    for x in c:
        lateral = g[x] & c
        if not lateral:
            third.add("N")
        else:
            label = "Q" if g[x] & d else "P"
            third.add(label.lower() if len(lateral)+1 == len(c) else label)
    for y in d:
        if c <= g[y]:
            fourth.add("V" if g[y] == c else "U")
        else:
            fourth.add("S" if g[y] <= c else "G")
    return "".join(sorted(third))+"-"+"".join(sorted(fourth))


def histogram(g):
    return Counter(profile(g, r) for r in range(len(g)))


def valid(g, cubic=False):
    for r, ns in enumerate(g):
        if r in ns or len(ns) not in ((3,) if cubic else (0, 2, 3)):
            return False
        if any(r not in g[x] for x in ns):
            return False
        if not ns:
            continue
        a, b, c, d = layers(g, r)
        if (len(b) != sum(len(g[x])-1 for x in a)
                or len(c) != sum(len(g[x])-1 for x in b)):
            return False
    return True
