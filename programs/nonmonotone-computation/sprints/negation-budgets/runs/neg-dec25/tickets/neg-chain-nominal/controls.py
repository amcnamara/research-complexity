"""Finite certificate checks for the nominal projections. Standard library only."""
from functools import cache
from itertools import combinations, product


def positions(s):
    return set(product(range(s), repeat=2))


def components(s, edges):
    adj = [set() for _ in range(2 * s)]
    for i, j in edges:
        assert 0 <= i < s and 0 <= j < s
        adj[i].add(s + j)
        adj[s + j].add(i)
    seen = set()
    for v in range(2 * s):
        if v in seen:
            continue
        part = {v}
        todo = [v]
        while todo:
            new = adj[todo.pop()] - part
            part.update(new)
            todo.extend(new)
        seen.update(part)
        yield part


@cache
def hall(rows):
    # Literal Hall inequalities only on the small components of the tests.
    for width in range(1, len(rows) + 1):
        for subset in combinations(rows, width):
            if len(set().union(*subset)) < width:
                return False
    return True


def facts(s, edges):
    parts = list(components(s, edges))
    even = all(len(c) % 2 == 0 for c in parts)
    pm = even
    if even:
        for c in parts:
            rows = tuple(frozenset(j for r, j in edges if r == i)
                         for i in sorted(c) if i < s)
            if len(rows) * 2 != len(c) or not hall(rows):
                pm = False
                break
    return len(edges) - 2 * s + len(parts), even, pm


def embed(t, edges, a):
    m = max(3, t, a)
    block = positions(m) - {(i, i) for i in range(a)}
    image = (block | {(m + i, m + j) for i, j in edges}
             | {(i, i) for i in range(m + t, 2 * m)})
    return (m - 1)**2, facts(2 * m, image)


def forward():
    count = [0, 0]
    for s in (2, 3):
        tree = ({(s, i) for i in range(s)} | {(i, s) for i in range(s)}
                | {(s, s + 1), (s, s), (s + 1, s)})
        for w in range(s * s + 1):
            for subset in combinations(sorted(positions(s)), w):
                x = set(subset)
                d, even, pm = facts(s, x)
                for a in range((s - 1)**2 + 1):
                    base, value = embed(s, x, a)
                    assert value == (base - a + d, even, pm)
                    count[0] += 1
                for a in range(s * s + 1):
                    base, value = embed(s + 2, x | tree, a)
                    assert value == (base - a + w, True, pm)
                    count[1] += 1
    print("All graphs, all starts on sides 2 and 3, nullity and weight", *count)


def reverse():
    pivotal = ends = 0
    for n in range(6, 11):
        m, h = n // 2, n - n // 2
        base = (m - 1)**2
        for i, j in positions(n):
            r = [x for x in range(n) if x != i]
            c = [x for x in range(n) if x != j]
            graph = set(product(r[:m], c[:m])) | set(zip(r[m:], c[m:]))
            assert facts(n, graph) == (base, False, False)
            assert facts(n, graph | {(i, j)}) == (base, True, True)
            pivotal += 1
        block = positions(m)
        top = block | {(i, 0) for i in range(m, n)} | {(0, i) for i in range(m, n)}
        assert facts(n, block)[0] == base
        chords = sorted(positions(n) - top)
        assert len(chords) == (n - 1)**2 - base
        for span in range(len(chords) + 1):
            graph = top | set(chords[:span])
            assert facts(n, graph)[0] == base + span
            assert len(graph) - len(block) == 2 * h + span
            ends += 1
    print("Pivotal edges and reverse chain endpoints on sides 6 through 10", pivotal, ends)


def side():
    count = 0
    for s in range(3, 6):
        # By row/column permutations the designated edge is (0,0).
        # Transpose if necessary so the second position is in a different row.
        rect = {(i, j) for i, j in positions(s) if i}
        e = (0, 0)
        for f in sorted(rect):
            r, c = f
            perm = list(range(s))
            if r == c:
                other = 1 if r > 1 else 2
                perm[r], perm[other] = perm[other], perm[r]
            root = 1 if r > 1 else 2
            # Star from root and one edge of the matching at every other row.
            tree = {(root, j) for j in range(s)} | {(i, perm[i]) for i in range(1, s)}
            assert len(tree) == 2 * s - 2 and f not in tree
            extras = sorted(rect - tree - {f}) + [f]
            for a in range(len(extras) + 1):
                low = tree | set(extras[:a])
                assert facts(s, low) == (a, False, False)
                assert facts(s, low | {e}) == (a, True, True)
                if f not in low:
                    assert len(low | {f}) == len(low | {e})
                    assert facts(s, low | {f})[1:] == (False, False)
                count += 1
    print("Side witnesses on sides 3 through 5, with edge symmetry", count)


def strict():
    tab = []
    for mask in range(1 << 9):
        graph = {divmod(i, 3) for i in range(9) if mask & (1 << i)}
        tab.append(facts(3, graph))
    repairs = 0
    for i, (di, ei, _) in enumerate(tab):
        for j, (dj, ej, _) in enumerate(tab):
            repair = ei and ej and not tab[i & j][1]
            surplus = tab[i | j][0] + tab[i & j][0] - di - dj
            assert surplus >= int(repair)
            repairs += repair
    print("Ordered pairs and strict EVEN tests at side 3", len(tab)**2, repairs)


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    forward()
    reverse()
    side()
    strict()
