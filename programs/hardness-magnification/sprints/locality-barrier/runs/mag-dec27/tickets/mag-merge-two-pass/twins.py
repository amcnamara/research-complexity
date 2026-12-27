"""Finite controls for the two-pass argument. No circuit minimization."""

from collections import Counter, deque
from itertools import combinations, permutations, product


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def sequence():
    # Inputs from low to high are u, y, w, four x bits, two unreserved bits.
    # The omitted twin bit v has no occurrence. Evaluate every stage on
    # every input using composition back to the initial table.
    points = range(512)
    terms = [sum(8 << i for i in pair) for pair in combinations(range(4), 2)]
    start = [sum(1 << (tail * 128 + 120) for tail in bits(mask))
             for mask in range(16)]
    paths = set()
    stages = 0
    for family in range(64):
        back = list(points)
        expected = 0
        for term in bits(family):
            mask = terms[term]
            substitutions = [
                lambda i: i | ((i & 1) << 1),
                *(lambda i, j=j: i if i & (1 << j) else i & ~1
                  for j in bits(mask)),
                lambda i: i | ((i >> 2) & 1),
            ]
            for step, mapping in enumerate(substitutions):
                back = [back[mapping(i)] for i in points]
                stages += 1
                # The restriction on w=0 remains the prescribed set, with
                # no new preimage. On w=1, verify the common subexpression.
                for i in points:
                    assert i & 4 == back[i] & 4
                    if i & 4:
                        prefix = list(bits(mask))[:step]
                        live = (step == 3 or i & 1) and all(i >> j & 1 for j in prefix)
                        want = i & 2 or expected >> i & 1 or live
                        assert bool(back[i] & 2) == bool(want)
                    else:
                        for support in start:
                            assert (support >> back[i]) & 1 == (support >> i) & 1
            expected |= sum(1 << i for i in points if i & mask == mask)
        paths.add(tuple(bool(back[4 + x] & 2) for x in terms))
    assert len(paths) == 64
    return len(paths), stages, stages * len(points)


def parity(a, b):
    # Two row parities over the two halves, with four 2-bit columns each.
    change = a ^ b
    return ((change & 0x55).bit_count() % 2,
            (change & 0xAA).bit_count() % 2)


def outputs(fs, a):
    return tuple((f >> (a >> (2 * i) & 3)) & 1 for i, f in enumerate(fs))


def red_tests():
    # Equality of two 8-bit halves is the toy promise. Each red reader
    # sees a 2-bit column, each blue reader sees a single opposite bit.
    # Normalize arbitrary red truth tables at first vector zero by output
    # complementation. Blue readers can be taken to reveal their raw input.
    count = Counter()
    for fs in product(range(0, 16, 2), repeat=4):
        count["normalized"] += 1
        bad = next((d for d in range(1, 256)
                    if parity(d, 0) == (0, 0) and not any(outputs(fs, d))), None)
        if bad is not None:
            count["fail_at_empty"] += 1
            continue
        count["pass_at_empty"] += 1
        choices = [i for i, f in enumerate(fs) if f & 2 and f & 8]
        assert len(choices) >= 2
        i, j = choices[:2]
        base = (1 << (2 * i)) | (1 << (2 * j))
        changed = base | (base << 1)
        assert changed != base
        assert parity(base, base) == parity(changed, base) == (0, 0)
        assert outputs(fs, base) == outputs(fs, changed)
        count["fail_at_pair"] += 1
    assert count["fail_at_pair"] == count["pass_at_empty"] > 0
    for a, b in product(range(256), repeat=2):
        blue = [(b >> i) & 1 for i in range(8)]
        # Allow the red readers to see their two blue answers.
        flags = [((a >> (2 * i)) & 3) != blue[2*i] + 2*blue[2*i+1]
                 for i in range(4)]
        exact = not any(flags) and not any(parity(a, b))
        assert exact == (a == b)
        count["ordered_inputs"] += 1
    return dict(count)


def parallel():
    # Two disjoint pairs with their first incidences canceled. Each possible
    # pair toggle is a single coordinate in a local square.
    checks = 0
    for word in product(range(2), repeat=4):
        for a, b in combinations(range(4), 2):
            assert word.count(word[a]) > 1 or word.count(word[b]) > 1
            checks += 1
    return checks


def closures(edges):
    """One shortest detour per edge, fixed independently of the other target.

    Edge fields are two first-part vertices, the red color, and a tuple
    of the one or two selected contexts. A loop has an empty detour.
    """
    adj = {}
    for index, (a, b, color, _) in enumerate(edges):
        for i, j in ((a, b), (b, a)):
            adj.setdefault(i, []).append((j, color, index))
    result = {}
    for index, (a, b, color, _) in enumerate(edges):
        queue = deque([a])
        paths = {a: {index}}
        while queue and b not in paths:
            i = queue.popleft()
            for j, c, edge in adj[i]:
                if c != color and j not in paths:
                    paths[j] = paths[i] | {edge}
                    queue.append(j)
        if b in paths:
            assert len(paths[b]) <= 5
            result[index] = paths[b]
    return result


def geometry(width, cells, heavy, stats):
    # Context number i in column x has a=i%width, red part x.
    # On the light test b is a permutation per column. In the heavy
    # test b is constant there and cells list the matched pairs.
    edges = []
    opposite = {}
    index = {}
    for x, cell in enumerate(cells):
        for a in range(width):
            opposite[x * width + a] = x if heavy else cell[a]
        for row in (cell if heavy else ((a,) for a in range(width))):
            ctx = tuple(x * width + a for a in row)
            for i in ctx:
                index[i] = len(edges)
            edges.append((row[0], row[1] if heavy else cell[row[0]], x, ctx))
    paths = closures(edges)
    stats["graphs"] += 1
    stats["no_detour"] += len(edges) - len(paths)

    def sides(d):
        x = d // width
        if heavy:
            return [index[d]]
        return [index[i] for i in range(x * width, (x + 1) * width) if i != d]

    for x, y in permutations(range(4), 2):
        for a in range(width):
            d, t = x * width + a, y * width + a
            for left, right in product(sides(d), sides(t)):
                stats["distinct_trials"] += 1
                if left not in paths or right not in paths:
                    stats["bad_edge"] += 1
                    continue
                if any(edges[i][2] == y for i in paths[left]) or any(
                        edges[i][2] == x for i in paths[right]):
                    stats["other_target"] += 1
                    continue
                if paths[left] & paths[right]:
                    stats["shared"] += 1
                support = {e for i in paths[left] ^ paths[right] for e in edges[i][3]}
                record = 0
                for e in support:
                    record ^= (1 << (e % width)) ^ (1 << opposite[e])
                assert record == 0
                # Toggle d,t only on v=0.
                assert record ^ (1 << (d % width)) ^ (1 << (t % width)) == 0
                for color, z, edge in ((x, d, left), (y, t, right)):
                    local = {i for i in support if i // width == color}
                    assert local == set(edges[edge][3])
                    assert (z in local) == heavy
                    assert len(local - {z}) == 1
                    assert {len(local), len(local ^ {z})} == {1, 2}
                stats["pass"] += 1


def detours():
    light, heavy = Counter(), Counter()
    for cells in product(permutations(range(3)), repeat=4):
        geometry(3, cells, False, light)
    matchings = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
    for cells in product(matchings, repeat=4):
        geometry(4, cells, True, heavy)
    for stats in [light, heavy]:
        assert stats["pass"] and stats["other_target"] and stats["shared"]
        assert stats["pass"] + stats["other_target"] + stats["bad_edge"] == stats["distinct_trials"]
    return dict(light), dict(heavy)


if __name__ == "__main__":
    print("middle layers, stages and input checks", sequence())
    print("parallel singleton-fiber checks", parallel())
    print("red functions and ordered feedback", red_tests())
    print("light and heavy geometry", detours())
