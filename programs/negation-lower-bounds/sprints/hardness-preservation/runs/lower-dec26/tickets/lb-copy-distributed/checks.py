"""Finite checks of selection, routing and the first incorrect slot word."""

from itertools import combinations, product


def pool(payload, selectors, all_bits):
    """The gate formula (3) on all coordinates packed into one integer."""
    out = all_bits
    for value, s in zip(payload, selectors, strict=True):
        out &= value | (all_bits if s else 0)
    return out


def erasures():
    cases = 0
    for size in range(13, 17):
        for live in combinations(range(16), size):
            # Test symbolic conjunctions. A zero in bit i names contributor i.
            full = (1 << 16) - 1
            payloads = [full ^ (1 << i) if i in live else full for i in range(16)]
            for offset in range(size):
                roles = (live[offset:] + live[:offset])[:13]
                pools = [pool(payloads, [i != r for i in range(16)], full) for r in roles]
                assert pools == [full ^ (1 << r) for r in roles]
                assert len(set(pools)) == 13
                assert pool(payloads, [True]*16, full) == full
                cases += 1
    print("selector layouts", cases)


SIDE = 53
N = SIDE**2
ALL = (1 << N) - 1
GROUP = 36
COPIES = 2 * GROUP
DEPTH = 5


def index(x, y):
    return (x % SIDE)*SIDE + (y % SIDE)


def neighbors(v):
    x, y = divmod(v, SIDE)
    out = {v}
    for sign, shift in product((-1, 1), (0, 1)):
        out.add(index(x + sign*(y+shift), y))
        out.add(index(x, y + sign*(x+shift)))
    return sorted(out)


GRAPH = [neighbors(v) for v in range(N)]
PATHS = [[index(step*y, y) for step in range(length+1)]
         for y, length in zip((18, 19, 20, 21), (2, 3, 4, 5), strict=True)]
assert all(w in GRAPH[v] for path in PATHS for v, w in zip(path, path[1:]))
assert all(path[-1] not in GRAPH[path[0]] for path in PATHS)
assert len({v for path in PATHS for v in path}) == sum(map(len, PATHS))
assert min(v for path in PATHS for v in path) >= 17
assert N-1 in GRAPH[N-2]


def mask(sites):
    return sum(1 << i for i in sites)


def environment(helpers):
    # Balanced blocks, each containing its prescribed start.
    starts = [path[0] for path in PATHS]
    rest = [v for v in range(N) if v not in starts]
    blocks = [{s} | set(rest[i::4]) for i, s in enumerate(starts)]
    selected = {(v, w) for path in PATHS for v, w in zip(path, path[1:])}
    selected |= {(path[-1], path[-1]) for path in PATHS}
    flags = [(v, w) in selected for v in range(N) for w in GRAPH[v]]
    flags.extend(v in starts for v in range(N))
    flags.extend([False, False])
    first = helpers + 1
    stop = N if helpers == 12 else N - N//4
    width = stop - first
    assert helpers*width >= len(flags)
    fields = [mask(first+j for j, high in enumerate(flags[i*width:(i+1)*width]) if high)
              for i in range(helpers)]
    return blocks, fields, first, stop


def symbolic_cells(blocks, fields, first, stop):
    bits = iter((word >> i) & 1 for word in fields for i in range(first, stop))
    move = [[w for w in adj if next(bits)] for adj in GRAPH]
    start = {v for v in range(N) if next(bits)}
    bypass = [next(bits), next(bits)]
    assert not any(bypass)
    # Each value is the support of a positive OR on the data variables.
    data = [{v} if v >= first else set() for v in range(N)]
    for _ in range(DEPTH):
        data = [set().union(*(data[w] for w in adj)) for adj in move]
    results = []
    for i in (0, 2):
        terms = [{v} | data[v] for v in (blocks[i] | blocks[i+1]) & start]
        support = set.union(*terms)
        expected = {path[end] for path in PATHS[i:i+2] for end in (0, -1)}
        assert support == expected
        results.append(mask(support))
    return results


def layouts(helpers, guarded):
    blocks, source, first, stop = environment(helpers)
    counts = [0]*5
    for left in range(GROUP+1):
        # Every split of exactly half the copies. Scatter within each group.
        live = {g*GROUP + ((11*j+left) % GROUP) for g, size in
                enumerate((left, GROUP-left)) for j in range(size)}
        assert len(live) == COPIES//2
        for g in range(2):
            members = list(range(g*GROUP, (g+1)*GROUP))
            kept = [i for i in members if i in live]
            if len(kept) < first:
                continue
            roles = kept[:first]
            available = live - set(roles)
            assert len(available) >= 2
            # Stand-in predicate flag: low on selected copies, high on
            # discarded copies. (14) supplies this for actual realizations.
            def switches(r):
                return [((i != roles[r]) if i in live else guarded or helpers == 12)
                        for i in members]

            discard = ALL if helpers == 12 else 0
            known = [ALL if i in live else discard for i in members]
            for r, word in enumerate(source, 1):
                known[roles[r]-g*GROUP] = word
            fields = [pool(known, switches(r), ALL) for r in range(1, first)]
            if not guarded and helpers == 16 and len(kept) < GROUP:
                assert not any(fields)
                counts[4] += 1
                continue
            assert fields == source
            masks = symbolic_cells(blocks, fields, first, stop)
            counts[0] += 1
            if helpers == 16:
                # The last two sites in the extra quarter form a unit edge.
                for pair in range(4):
                    for r in range(1, first):
                        known[roles[r]-g*GROUP] = source[r-1] | (pair << (N-2))
                        field = pool(known, switches(r), ALL)
                        assert bool(field >> stop) == bool(pair)
                        assert field & ((1 << stop)-1) == source[r-1]
            for x in range(4):
                active = [PATHS[x & 1], PATHS[2 + (x >> 1)]]
                positions = [path[end] for path in active for end in (0, -1)]
                u = [(x ^ 3) if i == roles[0] else (i % 4 if i in live else 3)
                     for i in members]
                control = pool(u, switches(0), 3)
                assert control == x ^ 3

                def cells(z):
                    known[roles[0]-g*GROUP] = z
                    selected = pool(known, switches(0), ALL)
                    return [bool(selected & subset) for subset in masks]

                # Unused groups bypassed, available tags low, helper pairs high.
                for b in range(16):
                    z = mask(v for j, v in enumerate(positions) if (b >> j) & 1)
                    expected = [bool(b & 3), bool(b & 12)]
                    assert cells(z) == expected
                    counts[1] += 1
                    if b == 12:
                        other = PATHS[1 - (x & 1)][-1]
                        assert not all(cells(z)) and all(cells(z | (1 << other)))
                        counts[2] += 1
                for i in range(2):
                    # Two rows, each column reads both local control positions.
                    common = cells(masks[1-i])
                    for half in (1, 2, 3):
                        z = mask(positions[2*(1-i)+j] for j in range(2) if half >> j & 1)
                        assert cells(z) == common
                        for l in range(2):
                            flag = bool(control & (1 << l))
                            assert all(v or flag for v in common) == flag
                            counts[3] += 1
    print("helpers, protected, layouts, active words, false positives, probes, disabled",
          helpers, guarded, *counts)


if __name__ == "__main__":
    assert __debug__
    erasures()
    layouts(12, False)
    layouts(16, False)
    layouts(16, True)
