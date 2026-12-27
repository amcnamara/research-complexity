"""Read a three-permutation alphabet by local walks.

The machine fixture has states 0 through halt. At state i < halt it
must read a blank, writes 1 and moves right. Its accepting halt is final.
"""
from dataclasses import dataclass, replace
from itertools import combinations
from random import Random
from masks import SIZE, TRUE, SUB, counted, passes


@dataclass(frozen=True)
class Label:
    a: int
    x: bool
    y: bool
    slot: tuple | None
    expand: bool
    tag: int = -1
    bit: bool = False
    head: bool = False

    @property
    def active(self):
        return self.tag >= 0


def need(p):
    if not p:
        raise ValueError("local failure")


def walk(u, path, step):
    for c in path:
        u = step(u, c)
    return u


def test(u, read, step, halt):
    def child(v, i, j):
        return walk(v, "J"+"V"*j+"H"*i, step)

    c = read(u)
    h, v = step(u, "H"), step(u, "V")
    r, up = read(h), read(v)
    need(c.expand == r.expand == up.expand)
    need((c.a, c.x) == (up.a, up.x))
    need((c.active, c.y) == (r.active, r.y))
    if c.slot is None:
        need(c.a == 0 and c.x and c.y and u == h == v)
    else:
        i, j = c.slot
        p = walk(u, "h"*i+"v"*j+"j", step)
        need(read(p).expand and i < len(SUB[read(p).a]) and child(p, i, j) == u)
    if c.expand:
        need(not c.active)
        rows = [[], []]
        m = len(SUB[c.a])
        for j, line in enumerate(rows):
            for i, a in enumerate(SUB[c.a]):
                z = child(u, i, j)
                line.append(z)
                f = read(z)
                need(f.slot == (i, j) and f.a == a)
                need((f.x, f.y) == (c.x and not i, c.y and not j))
                need(step(z, "H") == (child(u, i+1, j) if i+1 < m else child(h, 0, j)))
                need(step(z, "V") == (child(u, i, 1) if not j else child(v, i, 0)))
        return rows
    need(r.tag == c.tag and -1 <= c.tag <= halt)
    if c.y:
        need(c.tag == 0 and not c.bit and c.head == c.x)
    running = c.active and c.tag != halt
    if up.y:
        need(not running)
    elif not running:
        need(not up.active)
    else:
        need(up.tag == c.tag+1)
        need(not c.head or not (c.bit or r.x))
        need(up.bit == (c.bit or c.head))
        need(up.head == (not c.x and read(step(u, "h")).head))
    return ()


def sample(height, halt, seed=31):
    assert 0 <= halt < 2**height
    data = []
    links = {a: [] for a in "HVJ"}
    word = [(0, None, None)]  # letter, parent column and offset
    start = 0
    prev = width = None
    for level in range(height+1):
        prev_width, width = width, len(word)
        rows = 2**level
        for y in range(rows):
            tag = y if level == height and y <= halt else -1
            for x, (a, old, i) in enumerate(word):
                slot = (i, y % 2) if level else None
                data.append(Label(a, x == 0, y == 0, slot, level < height,
                                  tag, x < tag, x == tag))
                links["H"].append(start+(x+1) % width+width*y)
                links["V"].append(start+x+width*((y+1) % rows))
                links["J"].append(None)
                if slot == (0, 0):
                    links["J"][prev+old+prev_width*(y//2)] = len(data)-1
        prev, start = start, len(data)
        word = [(b, x, i) for x, (a, _, _) in enumerate(word)
                for i, b in enumerate(SUB[a])]
    free = sorted(set(range(len(data)))-set(links["J"]))
    Random(seed).shuffle(free)
    links["J"] = [free.pop() if x is None else x for x in links["J"]]
    assert not free
    return data, links


def expected(h, t):
    a, b = 1, 0
    n = votes = 0
    for i in range(h+1):
        copies = 2**i + (t+1 if i == h else 0)
        n += copies*(a*SIZE[0]+b*SIZE[1])
        votes += copies*(a*TRUE[0]+b*TRUE[1])
        a, b = 3*a+4*b, 2*a+3*b
    return n, votes


def read_all(data, links, halt):
    cells = set(range(len(data)))
    paths = links.copy()
    for k, f in links.items():
        assert set(f) == cells
        inv = [None]*len(f)
        for x, y in enumerate(f):
            inv[y] = x
        paths[k.lower()] = inv

    def step(x, k):
        return paths[k][x]

    good = set()
    blocks = {}
    for x in cells:
        try:
            rows = test(x, data.__getitem__, step, halt)
        except ValueError:
            continue
        good.add(x)
        if rows:
            blocks[x] = rows
    roots = {x for x, l in enumerate(data) if l.slot is None}
    active = {x for x, l in enumerate(data) if l.active}
    project, n, b = counted([l.a for l in data], links["H"], blocks, roots, good, active)
    project(good & roots)
    project({x for x in good if data[x].x})
    used = set()
    clean = 0
    for root in roots & good:
        todo = [root]
        ok = True
        tree = set()
        while todo:
            x = todo.pop()
            assert x not in used
            used.add(x)
            tree.add(x)
            if x not in good:
                ok = False
            for row in blocks.get(x, ()):
                todo.extend(row)
        if ok:
            clean += 1
            cost = sum(SIZE[data[x].a]*(1+data[x].active) for x in tree)
            assert cost >= expected(halt.bit_length(), halt)[0]
    failures = len(cells-good)
    assert clean >= len(roots & good)-failures
    if passes(n, b):
        assert clean and n >= expected(halt.bit_length(), halt)[0]
    return n, b, failures, clean


def union(parts):
    labels = []
    links = {k: [] for k in "HVJ"}
    for data, routes in parts:
        for k, p in routes.items():
            links[k].extend(len(labels)+x for x in p)
        labels.extend(data)
    return labels, links


def exercise():
    rng = Random(814)
    valid = fields = swaps = clean_swaps = 0
    for h in range(5):
        for t in range(2**h):
            data, links = sample(h, t, t+101)
            n, b, d, clean = read_all(data, links, t)
            assert not d and clean == 1 and passes(n, b)
            assert (n, b) == expected(h, t)
            assert n >= expected(t.bit_length(), t)[0]
            valid += 1
            if h > 2:
                continue
            for u, c in enumerate(data):
                edits = [replace(c, a=1-c.a), replace(c, x=not c.x), replace(c, y=not c.y),
                         replace(c, slot=(0, 0) if c.slot is None else None)]
                if not c.expand:
                    edits.append(replace(c, tag=-1 if c.active else 0))
                if c.active:
                    edits.extend((replace(c, bit=not c.bit), replace(c, head=not c.head)))
                for alt in edits:
                    data[u] = alt
                    n, b, d, clean = read_all(data, links, t)
                    assert d and not clean and not passes(n, b)
                    fields += 1
                data[u] = c
            for name, p in links.items():
                pairs = combinations(range(len(data)), 2) if h <= 1 else (
                    rng.sample(range(len(data)), 2) for _ in range(40))
                for x, y in pairs:
                    p[x], p[y] = p[y], p[x]
                    n, b, d, clean = read_all(data, links, t)
                    spare = name == "J" and not (data[x].expand or data[y].expand)
                    assert passes(n, b) == (d == 0) == bool(clean) == spare
                    p[x], p[y] = p[y], p[x]
                    swaps += 1
                    clean_swaps += spare
    print("realizations", valid, "label errors", fields, "link swaps", swaps,
          "swaps of spare outputs", clean_swaps)


def mixtures():
    valid = sample(1, 1)
    bad = sample(1, 1)
    # A written symbol on the halt row is missing. Only the predecessor
    # checks that bit. All links and letter counts remain correct.
    x = next(i for i, c in enumerate(bad[0]) if c.tag == 1 and c.x)
    bad[0][x] = replace(bad[0][x], bit=False)
    n, b, _, _ = read_all(*valid, 1)
    m, c, d, clean = read_all(*bad, 1)
    assert n == m and d == 1 and not clean and not passes(m, c)
    assert b-c == 34
    for count in (1, 2, 9, 70):
        z, w, f, a = read_all(*union([bad]*count), 1)
        assert f == count and not a and not passes(z, w)
    q = 0
    while not passes(q*n+m, q*b+c):
        q += 1
    for copies in (q-1, q):
        z, w, f, a = read_all(*union([valid]*copies+[bad]), 1)
        assert f == 1 and a == copies and passes(z, w) == (copies == q)
    print("one failure loses", b-c, "votes, first passing number of intact copies", q)
    q = 1
    while not passes(q*n+1, q*b):
        q += 1
    print("first passing number with an extra isolated vertex at unit scale", q)


def horizons():
    last = 0
    for t in range(50001):
        h = t.bit_length()
        n, b = expected(h, t)
        assert passes(n, b) and 4*b <= n
        assert last < n <= 492*(2*(t+1))**4
        assert n < expected(h+1, t)[0]
        if t and h == (t-1).bit_length():
            assert n-last == n-expected(h, t-1)[0]
        last = n
    queries = 0
    for d in range(1, 5):
        times = [2*j+3+(j+2)**d for j in range(1, 10)]
        costs = [expected(t.bit_length(), t)[0] for t in times]
        for mask in range(512):
            hits = [cost for i, cost in enumerate(costs) if mask >> i & 1]
            for j, k in enumerate([0]+costs):
                for s in range(max(0, k-1), k+2):
                    upto = j-int(s < k)
                    assert any(v <= s for v in hits) == bool(mask & ((1 << upto)-1))
                    queries += 1
    print("times including zero", 50001, "inclusive comparisons", queries)


if __name__ == "__main__":
    exercise()
    mixtures()
    horizons()
