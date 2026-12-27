"""Replay a fixed local rule on an uncoloured adjacency list, starting at F.

All paths have fixed length bounds from the alphabet. A singleton is held as
its one vertex after checking it. No graph partition is given to the reader.
"""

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


def voters(g, letters, local, mode, *, guard=True):
    """Return all successful first choices, including mode 3 for the surplus test."""
    assert mode in (1, 2, 3)
    k = 10 + len(letters)
    c = 3 + 8 * (k + 1)
    iso = {a for a, row in enumerate(g) if not row}
    positive = set(range(len(g))) - iso
    if not iso or (guard and not any(positive - g[x] - {x} for x in positive)):
        return set()
    # The singleton/emptiness test uses the predicates I and not F.
    result = set() if mode == 3 else {f for f in iso if len(iso - {f}) == mode - 1}
    longest = c+3 if mode == 3 else c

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
        corner = int(letter.x and letter.y)
        stop = c+3*corner if mode == 3 else c - corner * (2-mode)
        chain = []
        prev, at = root, role[0]
        for j in range(1, stop+1):
            chain.append(at)
            if j == stop:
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
        require(len(set(positions)) == len(positions) == c + stop)
        require(joins[2][::-1] == joins[3] and joins[tag][::-1] == joins[6])
        return letter, (chain if mode == 3 else chain[:c-corner]), (h, v), joins

    @cache
    def neighbors(root):
        dest = {}
        for d, reverse in ((4, 5), (5, 4), (7, 8), (8, 7)):
            joint = cell(root)[3][d]
            far = opposite(*joint)
            nxt = follow(far, 3 if d < 6 else 6)
            require(cell(nxt)[2][int(d > 6)] == far)
            require(cell(nxt)[3][reverse] == joint[::-1])
            dest[d] = nxt
        return dest

    @cache
    def allowed(root):
        try:
            ns = neighbors(root)
            for u in ns.values():
                neighbors(u)
            cross = neighbors(ns[4])[7]
            require(cross == neighbors(ns[7])[4])
            neighbors(cross)
            if mode == 3:
                require(cell(cross)[0].x == cell(ns[4])[0].x)
                require(cell(cross)[0].y == cell(ns[7])[0].y)
            # The upstream fixture rule raises ValueError on failure.
            local(cell(root)[0], *(cell(ns[d])[0] for d in (5, 4, 8, 7)))
            return cell(root)[1]
        except (KeyError, Failed, ValueError):
            return ()

    for f in positive:
        try:
            view = depths(g, f, longest+k)
            prev, at = f, unique({x for x, ds in view.items() if ds.bit_count() >= 2})
            for d in range(1, longest+1):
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
