"""Exercise walk records on split tori. No compiler or measure assumptions.

The encoder sees names. The equality decoder sees only offsets, slots and a
bounded mask per reading. It is tested even on short horizontal periods.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

rng = Random(270018)
stats = Counter()
HEIGHT = 47
LIMIT = 16
assert HEIGHT > 2*LIMIT


def graph(width):
    g = {}
    for i, j, slot in product(range(width), range(HEIGHT), range(2)):
        same = (i, j, 1-slot)
        g[i,j,slot] = {same} | {((i+(1-slot)*d) % width,
                                 (j+slot*d) % HEIGHT, slot) for d in [-1,1]}
    return g


def union(g, centres, radius):
    u = defaultdict(set)
    for c in centres:
        seen = {c}
        for _ in range(radius):
            seen.update(set().union(*(g[x] for x in seen)))
        for x in seen:
            u[x].update(seen & g[x])
    return dict(u)


def tours(u):
    # Use all edges in each direction, including edges outside a search tree.
    outgoing = {x: sorted(nbrs) for x, nbrs in u.items()}
    for line in outgoing.values():
        rng.shuffle(line)
    for x in outgoing:
        if not outgoing[x] and u[x]:
            continue
        todo, order = [x], []
        while todo:
            here = todo[-1]
            if outgoing[here]:
                todo.append(outgoing[here].pop())
            else:
                order.append(todo.pop())
        assert order[0] == order[-1]
        yield order


def encode(lines, width, reflection):
    # One line or two having a recorded common occurrence. A different
    # reflection and a different slot dictionary may be used for each call.
    if len(lines) == 2:
        common = set(lines[0]) & set(lines[1])
        if not common:
            return None
        origin = rng.choice(sorted(common))
        stats["intersecting pairs"] += 1
    else:
        origin = rng.choice(lines[0])
    out, hits = [], defaultdict(list)
    span = 0
    for line in lines:
        steps = []
        pos = [(0,0)]
        for a, b in zip(line, line[1:]):
            dx = ((b[0]-a[0]+1) % width - 1)*reflection
            dy = (b[1]-a[1]+1) % HEIGHT - 1
            assert abs(dx)+abs(dy) <= 1
            steps.append((dx,dy))
            x, y = pos[-1]
            pos.append((x+dx,y+dy))
        ix = line.index(origin)
        u, v = pos[ix]
        for name, (x,y) in zip(line,pos,strict=True):
            hits[name[:2]].append((x-u,y-v))
        slots = tuple(a[2] ^ int(reflection < 0) for a in line)
        out.append((ix,tuple(steps),slots))
        span += len(steps)
    mask = 0
    for group in hits.values():
        for (x,y), (a,b) in product(group, repeat=2):
            assert y == b
            mask |= 1 << (span+a-x)
    assert mask.bit_length() <= 2*span+1
    stats["nontrivial masks"] += mask != 1 << span
    stats["charts"] += 1
    return out, mask


def decode(data):
    # Returns all equal occurrences across two lines (or within one).
    if data is None:
        return set()
    fields, mask = data
    coords = []
    span = sum(len(steps) for _, steps, _ in fields)
    for index, steps, slots in fields:
        path = [(0,0)]
        for dx, dy in steps:
            x, y = path[-1]
            path.append((x+dx,y+dy))
        a, b = path[index]
        coords.append([(x-a,y-b,s) for (x,y),s in zip(path,slots,strict=True)])
    ans = set()
    for i,(x,y,s) in enumerate(coords[0]):
        for j,(a,b,t) in enumerate(coords[-1]):
            assert abs(a-x) <= span
            if (s,y) == (t,b) and mask >> (span+a-x) & 1:
                ans.add((i,j))
                stats["returns used"] += x != a
    return ans

def trial(width, g, query, radius):
    u = union(g, query, radius)
    roots = {v for v in query if v[2] == 0}
    classes = sorted({v[1] for v in roots})
    ranks = {v: classes.index(v[1]) for v in roots}
    r = len(classes)
    lines, large, initial = [], [], []
    recorded = set()
    total = 0
    for walk in tours(u):
        length = len(walk)-1
        total += length
        last = None
        for step,v in enumerate(walk):
            if v not in roots or v in recorded:
                continue
            recorded.add(v)
            if last is None:
                initial.append(ranks[v])
            else:
                t, a = last
                change = (ranks[v]-a+r//2) % r - r//2
                assert (a+change) % r == ranks[v]
                assert abs(change) <= step-t
                stats["rank wraps"] += a+change != ranks[v]
                stats["rank magnitude"] += abs(change)
            last = step,ranks[v]
        if last is None:
            initial.append(r)
        if length <= LIMIT:
            lines.append(walk)
        else:
            for s in range(0,length,LIMIT):
                large.append(len(lines))
                lines.append(walk[s:s+LIMIT+1])
    assert recorded == roots and total == sum(map(len,u.values()))
    stats["darts"] += total
    counts = Counter(initial)
    assert sorted(initial) == [v for v in range(r+1) for _ in range(counts[v])]
    occ = {(a,i):v for a,line in enumerate(lines) for i,v in enumerate(line)}
    parent = {o:o for o in occ}

    def find(o):
        while parent[o] != o:
            parent[o] = parent[parent[o]]
            o = parent[o]
        return o

    pairs = [(a,a) for a in range(len(lines))] + list(combinations(large,2))
    for a,b in pairs:
        data = encode([lines[a]] if a == b else [lines[a],lines[b]], width,
                      1 if a == b else -1)
        for i,j in decode(data):
            parent[find((a,i))] = find((b,j))
    # The decoder takes edges exactly from consecutive occurrences.
    rebuilt = {find(o):set() for o in occ}
    for a,line in enumerate(lines):
        for i in range(len(line)-1):
            v, w = find((a,i)), find((a,i+1))
            rebuilt[v].add(w)
            rebuilt[w].add(v)
    # Only for comparison with the original do we consult the names again.
    assert all(occ[find(o)] == v for o,v in occ.items())
    assert len(rebuilt) == len(u)
    assert {occ[v]:{occ[w] for w in ns} for v,ns in rebuilt.items()} == u
    stats["tours"] += len(initial)
    stats["pieces"] += len(lines)
    stats["vertices"] += len(rebuilt)
    stats["multi-piece vertices"] += sum(n >= 3 for n in Counter(
        v for line in lines for v in set(line)).values())
    stats["trials"] += 1


def main():
    for width in [3,4,7,19]:
        g = graph(width)
        for radius in [1,2]:
            trial(width,g,{(0,j,0) for j in range(HEIGHT)},radius)
            trial(width,g,{(i,0,0) for i in range(width)},radius)
            trial(width,g,{(0,j,1) for j in range(0,HEIGHT,8)},radius)
            for _ in range(16):
                query = {(rng.randrange(width),rng.randrange(HEIGHT),rng.randrange(2))
                         for _ in range(rng.randint(1,20))}
                trial(width,g,query,radius)
    assert stats["returns used"] and stats["rank wraps"]
    assert stats["multi-piece vertices"] and stats["intersecting pairs"]
    assert stats["rank magnitude"] <= stats["darts"]
    print(sorted(stats.items()))


if __name__ == "__main__":
    main()
