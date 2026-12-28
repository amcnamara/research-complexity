"""Finite replay of the bounded projections. Simple graph = list of neighbour sets."""
from collections import Counter, defaultdict
from itertools import combinations, pairwise, product


def edge(a, b):
    return (a, b) if a < b else (b, a)


def graph(n, edges):
    g = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and b not in g[a]
        g[a].add(b)
        g[b].add(a)
    assert all(len(v) <= 3 for v in g)
    return g


def pairs(g):
    return [(u, v) for u in range(len(g)) for v in sorted(g[u]) if u < v]


def cycles(g, bound):
    def grow(path):
        x, u = path[0], path[-1]
        if len(path) >= 3 and x in g[u] and path[1] < path[-1]:
            yield path
        if len(path) < bound:
            for v in g[u]:
                if v > x and v not in path:
                    yield from grow(path+(v,))
    return sorted((p for x in range(len(g)) for p in grow((x,))), key=lambda p: (len(p), p))


def components(vertices, adj):
    rest = set(vertices)
    while rest:
        seen = {rest.pop()}
        todo = list(seen)
        while todo:
            new = rest & adj[todo.pop()]
            todo.extend(new)
            rest -= new
            seen |= new
        yield seen


def compose(f, h):
    return [h[v] for v in f]


def collapse(g, groups, limit, omit=()):
    index = {}
    k = 0
    for block in groups:
        assert 0 < len(block) <= limit
        for x in block:
            assert x not in index
            index[x] = k
        k += 1
    for x in range(len(g)):
        if x not in index:
            index[x] = k
            k += 1
    m = [index[x] for x in range(len(g))]
    return graph(k, {edge(m[x], m[y]) for x, y in pairs(g)
                     if m[x] != m[y] and (x, y) not in omit}), m


def maximal(collection):
    used, result = set(), []
    for item in collection:
        if used.isdisjoint(item):
            used.update(item)
            result.append(item)
    return result


def patches(g, include_twins):
    choices = []
    if include_twins:
        by_tips = defaultdict(list)
        for r, nb in enumerate(g):
            if len(nb) == 3:
                by_tips[tuple(sorted(nb))].append(r)
        choices += [tips + rr for tips, rs in by_tips.items() for rr in combinations(rs, 2)]
    choices.extend(cycles(g, 3))
    return collapse(g, maximal(choices), 5)


def low(g):
    attached = defaultdict(list)
    for x in range(len(g)):
        high = [y for y in g[x] if len(g[y]) == 3]
        if 0 < len(g[x]) < 3 and high:
            attached[min(high)].append(x)
    groups = [[u]+vs for u, vs in attached.items()]
    used = set().union(*groups)
    groups.extend(maximal([(x, y) for x, y in pairs(g) if x not in used and y not in used
                           and len(g[x]) <= 2 and len(g[y]) <= 2]))
    return collapse(g, groups, 4)


def ladder(part, adj, minimum):
    # Look for the first long ladder. Past the first two rungs each
    # continuation has at most one choice in the component.
    for x in sorted(part):
        for y in sorted(adj[x]):
            for a, b in product(adj[x]-{y}, adj[y]-{x}):
                if b not in adj[a]:
                    continue
                rungs = [(x, y), (a, b)]
                seen = {x, y, a, b}
                for _ in range(2):
                    while True:
                        u, v = rungs[-1]
                        nxt = [(i, j) for i, j in product(adj[u]-seen, adj[v]-seen)
                               if i in adj[j]]
                        if not nxt:
                            break
                        assert len(nxt) == 1
                        rungs.append(nxt[0])
                        seen.update(nxt[0])
                    rungs.reverse()
                if len(rungs) >= minimum and seen == part:
                    return rungs
    raise AssertionError("missing ladder")


def squares(g, log):
    family = [p for p in cycles(g, 4) if len(p) == 4]
    adj = defaultdict(set)
    for p in family:
        for x, y in pairwise(p+p[:1]):
            adj[x].add(y)
            adj[y].add(x)
    groups = []
    for part in components(adj, adj):
        spare = sum(3-len(adj[x]) for x in part)
        assert spare <= 4
        if spare <= 3 and len(part) <= 68:
            groups.append(part)
        else:
            groups.extend(ladder(part, adj, 2 if spare == 4 else 5))
            log["ladders"] += 1
    h, f = collapse(g, groups, 68)
    for p in family:
        assert any(f[x] == f[y] for x, y in pairwise(p+p[:1]))
    return h, f


def shorten(g, log):
    m = list(range(len(g)))
    for step in (lambda a: patches(a, True), low, low,
                 lambda a: patches(a, False), low, lambda a: squares(a, log), low):
        g, f = step(g)
        m = compose(m, f)
    return g, m


def links(g):
    for x, tips in enumerate(g):
        if len(tips) != 3:
            continue
        for middle in product(*(sorted(g[y]-{x}) for y in sorted(tips))):
            if len(set(middle)) < 3 or tips.intersection(middle):
                continue
            for z in set.intersection(*(g[t] for t in middle)):
                if z > x and z not in tips:
                    yield (x, z, tuple(zip(sorted(tips), middle)))


def vertices(link):
    x, z, matching = link
    return {x, z} | {i for pair in matching for i in pair}


def image(link, m):
    x, z, match = link
    x, z = m[x], m[z]
    pairs = [(m[a], m[b]) for a, b in match]
    if x > z:
        x, z = z, x
        pairs = [(b, a) for a, b in pairs]
    return x, z, tuple(sorted(pairs))


def fold(g, family, log):
    occupied, selected, groups = set(), set(), []
    for link in family:
        if occupied.isdisjoint(vertices(link)):
            x, z, matching = link
            groups.extend([(x, z), *matching])
            selected.update((x, z))
            occupied.update(vertices(link))
    log["first folds"] += len(selected)//2
    h, f = collapse(g, groups, 2)
    outside = defaultdict(set)
    keep = set()
    for link in family:
        a, b, pairs_ab = image(link, f)
        if a == b or b in h[a] or h[a] & h[b]:
            continue
        # No path can have lost an edge. An intersected star occurs in full.
        x, z, _ = link
        assert x in selected or z in selected
        for v in (x, z):
            if v not in selected:
                assert (g[v] | {v}).isdisjoint(occupied)
                outside[tuple(sorted(h[f[v]]))].add(f[v])
        assert len(vertices((a, b, pairs_ab))) == 8
        keep.add((a, b, pairs_ab))
    log["external twins"] += sum(len(s)-1 for s in outside.values())
    h, j = collapse(h, outside.values(), 2)
    groups = defaultdict(set)
    for link in keep:
        a, b, matching = image(link, j)
        assert {i for i, _ in matching} == h[a] and {i for _, i in matching} == h[b]
        assert all(k in h[i] for i, k in matching)
        groups[a, b].add(matching)
    return h, compose(f, j), groups


def order_path(part, adj):
    ends = [x for x in part if len(adj[x]) == 1]
    order = [min(ends or part)]
    seen = set(order)
    while adj[order[-1]] - seen:
        order.append(min(adj[order[-1]] - seen))
        seen.add(order[-1])
    assert len(order) == len(part)
    return order, not ends


def chains(h, groups, log):
    adj = defaultdict(set)
    for a, b in groups:
        adj[a].add(b)
        adj[b].add(a)
    used = set()
    for v in adj:
        assert len(adj[v]) <= 2
        star = {v} | h[v]
        assert len(star) == 4 and not (used & star)
        used |= star
    merges, cuts = [], {}
    for part in components(adj, adj):
        order, circular = order_path(part, adj)
        multiple = len(part) == 2 and len(groups[tuple(sorted(part))]) > 1
        if multiple or (circular and len(part) < 7):
            log["parallel" if multiple else "short circuits"] += 1
            merges.append(set().union(*(h[v] | {v} for v in part)))
            continue
        # Split the chain into intervals, recording a signed identifier
        # for each deferred link and the centres for each matching edge.
        segments = [[order[0]]]
        sequence = order + order[:int(circular)]
        for i, (a, b) in enumerate(pairwise(sequence)):
            (pairs_ab,) = groups[edge(a, b)]
            if circular or (i >= 6 and len(order)-i-2 >= 6):
                log["circuit cuts" if circular else "path cuts"] += 1
                for x, y in pairs_ab:
                    left, right = edge(a, b)
                    assert x in h[left] and y in h[right]
                    cuts[x, y] = (left, right)
                    cuts[y, x] = (right, left)
                if not circular or b != order[0]:
                    segments.append([b])
            else:
                segments[-1].append(b)
        for segment in segments:
            assert len(segment) <= 13
            merges.append(segment)
            rails = [[x] for x in sorted(h[segment[0]])]
            for a, b in pairwise(segment):
                (matching,) = groups[edge(a, b)]
                lookup = dict(matching if a < b else [(y, x) for x, y in matching])
                for rail in rails:
                    rail.append(lookup[rail[-1]])
            merges.extend(rails)
    for c in cycles(h, 5):
        assert all(e not in cuts for e in pairwise(c+c[:1]))
    y, m = collapse(h, merges, 52, cuts)
    return y, m, cuts


def reduce_word(w):
    stack = []
    for i in w:
        if stack and i == -stack[-1]:
            stack.pop()
        else:
            stack.append(i)
    return tuple(stack)


def reverse(w):
    return tuple(-i for i in reversed(w))


def short_projection(g):
    """WIDTH 7bd9e9215 sections 1 and 2. Words use distinct signed edge IDs."""
    live, used = [], set()
    family = cycles(g, 5)
    for c in family:
        p = c+c[:3]
        parts = set()
        if len(c) >= 4:
            for i in range(len(c)):
                w = p[i:i+4]
                parts.add(min(w, w[::-1]))
        if parts.isdisjoint(used):
            live.append(list(pairwise(c+c[:1])))
            used.update(parts)
    moves = []
    for _ in range(3*(3*2**11-2)+1):
        load = Counter(edge(a, b) for ds in live for a, b in ds)
        rest = []
        for ds in live:
            i = next((i for i, e in enumerate(ds) if load[edge(*e)] == 1), None)
            if i is None:
                rest.append(ds)
            else:
                moves.append((ds[i], ds[i+1:]+ds[:i]))
        if len(rest) == len(live):
            break
        live = rest
    adj = [set() for _ in g]
    for ds in live:
        for x, y in ds:
            adj[x].add(y)
            adj[y].add(x)
    block = {}
    for i, part in enumerate(components(range(len(g)), adj)):
        assert len(part) <= 3*2**10-2
        block.update((x, i) for x in part)
    route = {}
    for i, (x, y) in enumerate(pairs(g), 1):
        route[x, y] = (i,) if block[x] != block[y] else ()
        route[y, x] = reverse(route[x, y])
    for (x, y), path in reversed(moves):
        route[y, x] = tuple(z for e in path for z in route[e])
        route[x, y] = reverse(route[y, x])
    for c in family:
        assert not reduce_word(z for e in pairwise(c+c[:1]) for z in route[e])
    return route


def project(g, log):
    a, m = shorten(g, log)
    family = sorted(links(a))
    log["links"] += len(family)
    h, f, keep = fold(a, family, log)
    y, j, cuts = chains(h, keep, log)
    route = short_projection(y)
    offset = len(pairs(y))
    extra = {e: offset+i for i, e in enumerate(sorted(
        {edge(x, z) for x, z in cuts.values()}), 1)}

    def on_fold(u, v):
        if (u, v) in cuts:
            x, z = cuts[u, v]
            num = extra[edge(x, z)] * (1 if x < z else -1)
            return route[j[u], j[x]] + (num,) + route[j[z], j[v]]
        if j[u] == j[v]:
            return ()
        return route[j[u], j[v]]

    def on_link(u, v):
        return on_fold(f[u], f[v])

    for x, z, arms in family:
        assert len({reduce_word(on_link(x, u)+on_link(u, v)+on_link(v, z))
                    for u, v in arms}) == 1
    for c in cycles(a, 5):
        assert not reduce_word(i for u, v in pairwise(c+c[:1]) for i in on_link(u, v))
    traces = {(x, y): on_link(m[x], m[y]) for x in range(len(g)) for y in g[x]}
    for x, z in pairs(g):
        assert traces[x, z] == reverse(traces[z, x])
    for c in cycles(g, 5):
        assert not reduce_word(i for e in pairwise(c+c[:1]) for i in traces[e])
    return traces
