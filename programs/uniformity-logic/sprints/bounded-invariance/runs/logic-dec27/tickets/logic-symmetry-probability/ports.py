"""Three permutations with variable vote counts, degree three, uncoloured.

Adapted from logic-symmetry-degree/ports.py at
65c92b2356fd6c203e4bb7815879cd642ee42c06. Only adjacency, the finite
alphabet and a machine description are supplied to the decoder.
"""
from dataclasses import dataclass, replace
from functools import cache
from random import Random
from hierarchy import test, sample, need, read_all
from masks import SIZE, TRUE, passes


def one(xs):
    need(len(xs) == 1)
    return next(iter(xs))


DIRECTIONS = {"H": 4, "h": 5, "V": 10, "v": 11, "J": 13, "j": 14}


def sizes(q):
    k = q+16
    g = 5+14*(k+1)
    return k, g, (g+k+1+98)//99


def weights(label, scale):
    mult = (1+label.active)*scale
    return SIZE[label.a]*mult, TRUE[label.a]*mult


def make(data, links, alphabet, seed):
    k, fixed, scale = sizes(len(alphabet))
    assert all(sorted(row) == list(range(len(data))) for row in links.values())
    labels = list(range(sum(weights(c, scale)[0] for c in data)))
    Random(seed).shuffle(labels)
    g = [set() for _ in labels]
    spare = iter(labels)

    def edge(a, b):
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)

    def path(a, length):
        seq = []
        for _ in range(length):
            b = next(spare)
            edge(a, b)
            seq.append(b)
            a = b
        return seq

    blocks = []
    for lab in data:
        label = 15+alphabet.index(lab)
        root, h, u, v, z = [next(spare) for _ in range(5)]
        n, b = weights(lab, scale)
        assert n-fixed >= b+k+1
        tail = path(root, n-fixed)
        tips = {}
        for hub, codes in [(root, (2, label)), (h, (3, 4, 5)), (u, (6, 7, 8)),
                           (v, (9, 10, 11)), (z, (12, 13, 14))]:
            for code in codes:
                arm = path(hub, k)
                edge(arm[code-1], next(spare))
                tips[code] = arm[-1]
        for a, c in [(2, 3), (label, 6), (7, 9), (8, 12)]:
            edge(tips[a], tips[c])
        blocks.append((root, tail, tips))
    assert not list(spare)
    for j, (_, _, tips) in enumerate(blocks):
        for name, row in links.items():
            a = DIRECTIONS[name]
            edge(tips[a], blocks[row[j]][2][a+1])
    assert all(1 <= len(row) <= 3 for row in g)
    return g, blocks


def terminal_depths(g, f, radius):
    """For each first neighbor, terminal distances on increasing-layer paths."""
    first = {v: set() for v in g[f]}
    level = {v: {v} for v in g[f]}
    seen = {f} | set(level)
    for i in range(1, radius+1):
        after = {}
        for v, sources in level.items():
            forward = g[v]-seen
            if not forward:
                for a in sources:
                    first[a].add(i)
            for w in forward:
                after.setdefault(w, set()).update(sources)
        if not after:
            break
        level = after
        seen.update(level)
    return first


@dataclass
class Block:
    points: set
    tail: list
    tips: dict
    index: int
    hubs: tuple


def reader(g, alphabet, halt):
    k, fixed, scale = sizes(len(alphabet))
    limit = max(weights(lab, scale)[1] for lab in alphabet)

    @cache
    def port(hub):
        depths = terminal_depths(g, hub, k-1)
        codes = {}
        for v, d in depths.items():
            code = one(d)-1 if d else 0
            need(code not in codes and (not d or 2 <= code <= k-2))
            codes[code] = v
        return codes

    def move(prev, at):
        # Remove the previous singleton and every side leaf.
        return one({w for w in g[at]-{prev} if g[w]-{at}})

    def walk(hub, code, length):
        a, b = hub, port(hub)[code]
        for _ in range(length-1):
            a, b = b, move(a, b)
        return b

    @cache
    def weak(root):
        p = port(root)
        label = one(set(p)-{0, 2})
        need(15 <= label <= k-2 and set(p) == {0, 2, label})
        h, u = walk(root, 2, 2*k+1), walk(root, label, 2*k+1)
        v, z = walk(u, 7, 2*k+1), walk(u, 8, 2*k+1)
        points = {root, h, u, v, z}
        need(len(points) == 5)
        n, _ = weights(alphabet[label-15], scale)
        c = n-fixed

        def fresh(x):
            need(x not in points)
            points.add(x)

        # All edges checked by the walk, side leaves, and exact neighbor sets.
        tail = []
        prev, at = root, p[0]
        for i in range(1, c+1):
            fresh(at)
            tail.append(at)
            if i < c:
                prev, at = at, one(g[at]-{prev})
            else:
                need(g[at] == {prev})

        tips = {}
        links = {}
        for hub, codes in [(root, (0, 2, label)), (h, (3, 4, 5)), (u, (6, 7, 8)),
                           (v, (9, 10, 11)), (z, (12, 13, 14))]:
            need(set(port(hub)) == set(codes))
            for code in codes:
                if code == 0:
                    continue
                prev, at = hub, port(hub)[code]
                for j in range(1, k+1):
                    fresh(at)
                    leaves = {w for w in g[at]-{prev} if g[w] == {at}}
                    if j == code:
                        fresh(one(leaves))
                    else:
                        need(not leaves)
                    if j < k:
                        prev, at = at, move(prev, at)
                    else:
                        tips[code] = at
                        links[code] = one(g[at]-{prev})
        for a, b in [(2, 3), (label, 6), (7, 9), (8, 12)]:
            need(links[a] == tips[b] and links[b] == tips[a])
        assert len(points) == n
        return Block(points, tail, {i: (tips[i], links[i]) for i in DIRECTIONS.values()},
                     label-15, (h, v, z))

    @cache
    def neighbor(root, direction):
        tip, other = weak(root).tips[direction]
        a, b = tip, other
        for _ in range(k):
            a, b = b, move(a, b)
        idx = 0 if direction < 6 else 1 if direction < 12 else 2
        dest = b
        for code in ((3,), (9, 6), (12, 6))[idx]:
            dest = walk(dest, code, 2*k+1)
        reverse = {4: 5, 5: 4, 10: 11, 11: 10, 13: 14, 14: 13}[direction]
        need(weak(dest).hubs[idx] == b)
        need(weak(dest).tips[reverse] == (other, tip))
        return dest

    @cache
    def checked(root):
        return {k: neighbor(root, i) for k, i in DIRECTIONS.items()}

    def step(root, name):
        to = checked(root)[name]
        checked(to)
        return to

    def label(root):
        return alphabet[weak(root).index]

    @cache
    def good(root):
        checked(root)
        test(root, label, step, halt)
        return weak(root)

    def read(f):
        try:
            ds = terminal_depths(g, f, limit+k)
            prev, at = f, one({a for a in ds if len(ds[a]) >= 2})
            i = 1
            while i < limit and len(g[at]-{prev}) == 1:
                prev, at = at, one(g[at]-{prev})
                i += 1
            block = good(at)
            need(i <= weights(label(at), scale)[1] and block.tail[i-1] == f)
            return at
        except (KeyError, ValueError):
            return None

    return read, weak


def check(g, alphabet, halt, expected=None):
    read, weak = reader(g, alphabet, halt)
    hits = {}
    for f in range(len(g)):
        r = read(f)
        if r is not None:
            hits[f] = r
    covered = set()
    scale = sizes(len(alphabet))[2]
    for r in set(hits.values()):
        cell = weak(r)
        assert not covered & cell.points
        covered.update(cell.points)
        b = weights(alphabet[cell.index], scale)[1]
        assert all(f in cell.tail[:b] for f, z in hits.items() if z == r)
    assert 4*len(hits) <= len(covered) <= len(g)
    if expected is not None:
        assert hits == expected, (len(hits), len(expected))
    return len(hits)


def graphs():
    total = 0
    for height, t in [(0, 0), (1, 0), (1, 1)]:
        data, links = sample(height, t, seed=height+t)
        x = next(i for i, c in enumerate(data) if c.active and c.x and c.tag == t)
        damage = data.copy()
        damage[x] = replace(damage[x], bit=not damage[x].bit)
        alphabet = list(dict.fromkeys(data+damage))
        scale = sizes(len(alphabet))[2]
        for i, letters in enumerate((data, damage)):
            n, b, d, clean = read_all(letters, links, t)
            g, blocks = make(letters, links, alphabet, seed=377+i)
            assert len(g) == n*scale
            lost = x if t == 0 else links["V"].index(x)
            expected = {f: root for j, (root, tail, _) in enumerate(blocks)
                        if not i or j != lost for f in tail[:weights(letters[j], scale)[1]]}
            votes = check(g, alphabet, t, expected)
            assert votes == b*scale and d == i and clean == 1-i
            assert passes(len(g), votes) == (i == 0)
            total += n*scale
            print("levels", height+1, "halt", t, "damaged", i, "n", len(g), "b", votes)
    print("starts in realizations and single-symbol changes", total)


def broken():
    data, links = sample(0, 0)
    g, blocks = make(data, links, data, seed=801)
    root, tail, tips = blocks[0]
    b = weights(data[0], sizes(1)[2])[1]
    assert passes(len(g), b)
    assert not passes(len(g)+1, check(g+[set()], data, 0, {f: root for f in tail[:b]}))

    def toggle(a, z):
        g[a] ^= {z}
        g[z] ^= {a}

    edits = [[(tips[a], tips[c])] for a, c in [(2, 3), (4, 5), (15, 6), (7, 9),
                                                (8, 12), (10, 11), (13, 14)]]
    edits.extend([[(tail[0], root)], [(tail[-2], tail[-1])],
                  [(tail[b-1], tail[b+2])], [(tail[-1], tips[13])],
                  [(tips[4], tips[5]), (tips[10], tips[11]), (tips[4], tips[11]),
                   (tips[10], tips[5])]])
    # Move a side leaf to a free tail position.
    leaf = next(a for a, nbrs in enumerate(g) if len(nbrs) == 1 and a != tail[-1])
    edits.append([(leaf, one(g[leaf])), (leaf, tail[3])])
    for changes in edits:
        for a, z in changes:
            toggle(a, z)
        assert all(len(row) <= 3 for row in g)
        check(g, data, 0, {})
        for a, z in changes:
            toggle(a, z)
    print("extra isolate and", len(edits), "edge mutations", (len(edits)+1)*len(g)+1, "starts")


if __name__ == "__main__":
    graphs()
    broken()
