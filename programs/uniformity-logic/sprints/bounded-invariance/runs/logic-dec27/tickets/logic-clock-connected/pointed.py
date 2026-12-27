"""Replay a fixed local rule on an uncoloured adjacency list, starting at F.

Adapted from logic-clock-squares/pointed.py at
96da699cad6b69a26b11155aaf0a87ba2b5b401c for free tips and changed joins.
All paths have fixed length bounds from the alphabet. A singleton is held as
its one vertex after checking it. No graph partition is given to the reader.
"""

from dataclasses import replace
from functools import cache


class Failed(Exception):
    pass


def require(condition):
    if not condition:
        raise Failed


def unique(vertices):
    require(len(vertices) == 1)
    return next(iter(vertices))


def depths(g, f, radius):
    # Layer terminals propagated backwards, one predicate per possible depth.
    layers, seen = [{f}], {f}
    for _ in range(radius + 1):
        nxt = {y for x in layers[-1] for y in g[x]} - seen
        layers.append(nxt)
        if not nxt:
            break
        seen |= nxt
    # Batch the depth predicates as bits. A path continuing beyond
    # the last tested layer witnesses no terminal in range.
    codes = dict.fromkeys(layers[-1], 0)
    for i in range(len(layers)-2, 0, -1):
        for x in layers[i]:
            onward = layers[i+1] & g[x]
            mask = 0 if onward else 1 << i
            for y in onward:
                mask |= codes[y]
            codes[x] = mask
    return {x: codes[x] for x in g[f]}


def voters(g, letters, local, *, discard_free=False, returns=False):
    """Return the set of all first choices passing the partial-move rule."""
    k = 10 + len(letters)
    c = 3 + 8 * (k + 1)
    result = set()

    def advance(prev, at):
        return unique({x for x in g[at] - {prev} if g[x] != {at}})

    @cache
    def hub(a):
        roles = {}
        for first, terminals in depths(g, a, k-1).items():
            require(terminals.bit_count() <= 1)
            code = terminals.bit_length() - 2 if terminals else 0
            require(not terminals or 2 <= code <= k-2)
            require(code not in roles)
            roles[code] = first
        return roles

    def opposite(tip, other):
        require(other is not None)
        for _ in range(k):
            tip, other = other, advance(tip, other)
        return other

    @cache
    def arm(a, code):
        # Record the k vertices and one leaf, then the end of the join.
        prev, at = a, hub(a)[code]
        points = []
        for j in range(1, k+1):
            points.append(at)
            rest = g[at] - {prev}
            if j == code:
                leaf = unique({x for x in rest if g[x] == {at}})
                points.append(leaf)
                rest = rest - {leaf}
            if j == k and not rest:
                require(not discard_free)
                return points, (at, None)
            nxt = unique(rest)
            prev, at = at, nxt
        return points, (prev, at)

    def follow(a, code):
        return opposite(*arm(a, code)[1])

    @cache
    def cell(root):
        role = hub(root)
        tag = unique(set(role) - {0, 2})
        require(9 <= tag <= k-2 and set(role) == {0, 2, tag})
        letter = letters[tag-9]
        chain = []
        prev, at = root, role[0]
        for j in range(1, c+1):
            chain.append(at)
            if j == c:
                require(g[at] == {prev})
            else:
                prev, at = at, unique(g[at] - {prev})

        h, v = follow(root, 2), follow(root, tag)
        require(set(hub(h)) == {3, 4, 5} and set(hub(v)) == {6, 7, 8})
        positions = [root, h, v] + chain
        joins = {}
        for a, codes in ((root, (2, tag)), (h, (3, 4, 5)), (v, (6, 7, 8))):
            for code in codes:
                path, joins[code] = arm(a, code)
                positions.extend(path)
        require(len(set(positions)) == len(positions) == 2*c)
        require(joins[2][::-1] == joins[3] and joins[tag][::-1] == joins[6])
        return letter, chain, (h, v), joins

    @cache
    def neighbors(root):
        dest = {}
        for d, reverse in ((4, 7), (5, 8), (7, 4), (8, 5)):
            joint = cell(root)[3][d]
            if joint[1] is None:
                dest[d] = None
                continue
            far = opposite(*joint)
            nxt = follow(far, 6 if d < 6 else 3)
            require(cell(nxt)[2][int(d < 6)] == far)
            require(cell(nxt)[3][reverse] == joint[::-1])
            dest[d] = nxt
        return dest

    @cache
    def moves(root):
        physical = neighbors(root)
        if not returns:
            return physical
        # In the return variant, here.last marks the last column.
        here = cell(root)[0]
        out = physical.copy()
        for d, flag, other, vertical in ((4, here.last, "x", 5), (7, here.x, "last", 8)):
            far = physical[d]
            require((far is not None) == (not flag or physical[vertical] is None))
            if far is not None:
                neighbors(far)
                require(getattr(cell(far)[0], other) == flag)
            if flag:
                out[d] = None
        return out

    @cache
    def allowed(root):
        try:
            ns = moves(root)
            for u in ns.values():
                require(u != root)
                if u is not None:
                    neighbors(u)
            for i in (4, 7):
                for j in (5, 8):
                    a, b = ns[i], ns[j]
                    if a is not None:
                        require((moves(a)[j] is None) == (b is None))
                    if b is not None:
                        require((moves(b)[i] is None) == (a is None))
                    if a is not None and b is not None:
                        cross = moves(a)[j]
                        require(cross == moves(b)[i])
                        neighbors(cross)

            # Convert endpoints to the flags used in the pinned payload test.
            here = cell(root)[0]
            require(here.x == (ns[7] is None) and here.y == (ns[8] is None))

            def at(d, missing):
                return missing if ns[d] is None else cell(ns[d])[0]

            right, up = at(4, replace(here, x=True)), at(5, replace(here, y=True))
            require(right.x == (ns[4] is None) and up.y == (ns[5] is None))
            local(here, at(7, here), right, at(8, here), up)
            return cell(root)[1]
        except (KeyError, Failed, ValueError):
            return ()

    for f in range(len(g)):
        try:
            view = depths(g, f, c+k)
            prev, at = f, unique({x for x, ds in view.items() if ds.bit_count() >= 2})
            for d in range(1, c+1):
                onward = g[at] - {prev}
                if len(onward) != 1:
                    tail = allowed(at)
                    if d <= len(tail) and tail[d-1] == f:
                        result.add(f)
                    break
                prev, at = at, unique(onward)
        except Failed:
            pass
    return result
