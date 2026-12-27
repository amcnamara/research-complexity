"""Finite stress tests for the compression and support arguments."""
from collections import defaultdict
from itertools import combinations, product


def graph(m):
    # Root (i,1) has neighbors, (i,0) is isolated. The pair points are
    # named by two positive-neighbor letters. x connects along a path.
    g = {v: set() for v in ["x", "spare", *product(range(m), (0, 1))]}
    for i, j in combinations(range(m), 2):
        c = ("pair", i, j)
        g[c] = {(i, 1), (j, 1)}
        if j == i+1:
            g[c].add("x")
        for v in g[c]:
            g[v].add(c)
    return g


def table(g, chosen):
    # Only the quantified occurrences in "the root has a neighbor".
    # Return all capped cells and the names with canonical point names.
    roots = {(j, sign): (i, sign) for j, i in enumerate(chosen) for sign in (0, 1)}
    assert all(sign == bool(g[v]) for (_, sign), v in roots.items())
    cols = {x: {u: (x == v, v in g[x], bool(g[v])) for u, v in roots.items()} for x in g}
    assert cols["x"] == cols["spare"]
    cells = defaultdict(list)
    for x in g:
        for (i, a), (j, b) in product(roots, repeat=2):
            cells[i, j, a, b, cols[x][i, a], cols[x][j, b]].append(x)
    indexed = {v: u for u, v in roots.items()}
    for i, j in combinations(range(len(chosen)), 2):
        indexed["pair", chosen[i], chosen[j]] = ("pair", i, j)
    names = {s: xs[0] for s, xs in cells.items() if len(xs) == 1}
    assert set(names.values()) == set(indexed)
    fixed = ({s: min(2, len(xs)) for s, xs in cells.items()},
             {s: indexed[v] for s, v in names.items()},
             {idx: cols[v] for v, idx in indexed.items()},
             {idx: {indexed[y] for y in g[v] & indexed.keys()} for v, idx in indexed.items()})
    row = {s: int(v in g["x"]) for s, v in names.items()}
    return fixed, row


def fits(row, colors):
    t = {}
    for (i, j, *tags), bit in row.items():
        entry = (colors[i], colors[j], (i > j)-(i < j), *tags)
        if t.setdefault(entry, bit) != bit:
            return False
    return True


def marked():
    trials = 0
    for k in range(4, 10):
        orig, path = table(graph(k), list(range(k)))
        assert sum(path.values()) == 2*(k-1)
        # Any collision of colors among the first k-1 indices fails.
        # Use the name for the pair with second index j+1.
        for i, j in combinations(range(k-1), 2):
            colors = list(range(k))
            colors[j] = colors[i]
            assert not fits(path, colors)
        large = graph(2*k)
        blank, plain = table(large, list(range(0, 2*k, 2)))
        assert blank == orig and fits(plain, [0]*k) and sum(plain.values()) == 0
        for p in range(k-1):
            keep = [2*i-int(i > p) for i in range(k)]
            same, row = table(large, keep)
            assert same == orig
            high = [s[:2] for s, b in row.items() if b]
            assert set(high) == {(p, p+1), (p+1, p)}
            colors = [0]*k
            colors[p:p+2] = [1, 2]
            assert fits(row, colors)
            assert not fits(row, [0]*k)
            trials += 1
    print(trials, "prescribed rows with the same genuine tables and both aliases")


def deletion():
    # Abstract support systems, not compiled graph syntax. Word j is
    # 0^j 1^(k-j). At each round a word needs its next larger neighbor.
    for k in range(1, 81):
        words = {"0"*j+"1"*(k-j) for j in range(k+1)}
        safe = {"a"*k, "b"*k}
        targets = {w: {w.replace("1", "0", 1)} if "1" in w else set() for w in words}
        targets["a"*k] = {"b"*k}
        targets["b"*k] = {"a"*k}
        active = words | safe
        for step in range(k+1):
            assert safe <= active and len(active) == k+3-step
            active = {w for w in active if targets[w] & active}
        assert active == safe == {w for w in active if targets[w] & active}
    print("80 deletion chains with up to 81 strict rounds and a surviving cycle")


def scan(forbidden, word):
    # Lengths of the as yet unmatched suffixes.
    active = list(forbidden)
    history = [tuple(active)]
    for a in word:
        active = [s[1:] if s.startswith(a) else s for s in active]
        history.append(tuple(active))
    return history


def inflate(word, forbidden):
    run = scan(forbidden, word)
    blocks = []
    start = 0
    for i in range(len(word)):
        if run[i] != run[i+1]:
            blocks.extend([(True, word[start:i]), (False, word[i])])
            start = i+1
    blocks.append((True, word[start:]))
    assert len(blocks) <= 2*sum(map(len, forbidden))+1
    # A synchronized selection uses even repetition indices in all gaps.
    blown = ""
    points, tags = [], []
    for j, (moving, part) in enumerate(blocks):
        for a in part:
            tags.append((j, a))
            offset = 2*len(points)*len(part) + part.index(a) if moving else 0
            points.append(len(blown)+offset)
        blown += part*(2*len(word) if moving else 1)
    assert scan(forbidden, blown)[-1] == run[-1]
    assert all(i < j for i, j in zip(points, points[1:]))
    assert "".join(blown[i] for i in points) == word
    # Both marked singleton symbols are retained when present.
    for a in "XY":
        assert word.count(a) == blown.count(a)
    return len(tags)-len(set(tags))


def gaps():
    forbidden = ("abc", "bba", "cccc", "XX", "YY", "YX")
    total = repeats = 0
    for n in range(7):
        for w in map("".join, product("abcXY", repeat=n)):
            if "" not in scan(forbidden, w)[-1]:
                repeats += inflate(w, forbidden)
                total += 1
    print(total, "avoiding words with", repeats, "positions reusing a key")


if __name__ == "__main__":
    marked()
    deletion()
    gaps()
