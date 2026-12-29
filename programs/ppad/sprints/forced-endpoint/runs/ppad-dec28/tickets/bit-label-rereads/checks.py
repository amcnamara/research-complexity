"""Finite, deterministic controls on the two synthetic unary layers."""
from collections import Counter, defaultdict
from itertools import combinations, product


def bit(x, i):
    return x >> i & 1


def mask(indices):
    return sum(1 << i for i in set(indices))


def coords(x):
    return [i for i in range(x.bit_length()) if bit(x, i)]


class Data:
    def __init__(self, n):
        self.n = n
        # Bit 0 is colour. Cycle edges in order, then chords.
        self.edges = [None] + [(i, (i + k) % n) for i in range(n) for k in (0, 1)]
        self.edges += [(i, (i + 2) % n) for i in range((n + 1) // 2)]
        self.d = len(self.edges)
        self.side = [[self.word(z, p) for z in range(1 << n)] for p in (0, 1)]
        a, b = map(set, self.side)
        self.yes = (a ^ b) - {0}
        assert len(a & b) == 2 and 0 in a - b and len(self.yes) == 2 ** (n + 1) - 5

    def word(self, z, p):
        return mask(i for i, e in enumerate(self.edges) if i
                    and (bit(z, e[p]) ^ (e[0] == 0)))

    def corrected(self, i, b):
        return b ^ (self.edges[i][0] == 0)


def circle(g):
    """Return a fixed schedule. Each test uses a preceding cycle edge and a new one."""
    plan = [(0, 'colour', 0), (1, 'start', 0)]
    for i in range(1, 2 * g.n + 1):
        nxt = i % (2 * g.n) + 1
        p = (i + 1) % 2
        v = g.edges[i][p]
        assert g.edges[nxt][p] == v
        for j in range(2 * g.n + 1, g.d):
            if g.edges[j][p] == v:
                plan.append((j, 'chord', p))
        if nxt != 1:
            plan.append((nxt, 'vertex', p))
        else:
            # This last step uses a saved bit, without consuming another read.
            plan.append((None, 'end', p))
    return plan


def circle_run(g, plan, x):
    ok = [True, True]
    valid, nz, first, prev, third = True, 0, 0, 0, None
    trace = [(1, 1, 1, 0, 0, 0, None)]
    for i, op, p in plan:
        if op == 'colour':
            valid = not bit(x, i)
        else:
            if i is not None:
                b = bit(x, i)
                nz |= b
                value = g.corrected(i, b)
            else:
                value = first
            if op == 'start':
                first = prev = value
            elif op == 'chord':
                third = value
            else:
                ok[p] &= (prev == value and (third is None or prev == third))
                prev, third = value, None
        trace.append((*ok, valid, nz, first, prev, third))
    # Fold the deterministic final comparison into the last read.
    del trace[-2]
    return bool(valid and nz and (ok[0] ^ ok[1])), trace


def adaptive(g, x):
    """Track the indices for auditing only. Future order depends on first change."""
    order = [0, 1]
    valid, nz = not bit(x, 0), bit(x, 1)
    first = g.corrected(1, nz)
    for i in range(2, g.d):
        order.append(i)
        raw = bit(x, i)
        nz |= raw
        if g.corrected(i, raw) == first:
            continue
        fails = next(p for p in (0, 1)
                     if any(g.edges[k][p] == g.edges[i][p] for k in range(1, i)))
        keep = 1 - fails
        for v in range(g.n):
            seen = None
            for j in range(1, g.d):
                if g.edges[j][keep] != v:
                    continue
                if j <= i:
                    val = first ^ (j == i)
                else:
                    order.append(j)
                    raw = bit(x, j)
                    nz |= raw
                    val = g.corrected(j, raw)
                valid &= seen is None or seen == val
                seen = val
        break
    else:
        valid = False
    assert sorted(order) == list(range(g.d))
    return bool(valid and nz), tuple(order)


def splice_test(g, schedule, traces, step):
    """Test every product in the replay cover and omit the shared tag as a control."""
    cuts = list(range(step, len(schedule), step))
    times = [0, *cuts, len(schedule)]
    blocks = [mask(schedule[i:j]) for i, j in zip(times, times[1:])]
    shared = mask(i for i in range(g.d) if sum(bit(b, i) for b in blocks) > 1)
    homes, seen = [], 0
    for b in blocks:
        homes.append(b & ~seen)
        seen |= b
    assert seen == 2 ** g.d - 1
    stats = []
    for keep in [True, False]:
        groups = defaultdict(list)
        for x, tr in traces.items():
            groups[tuple(tr[i] for i in cuts) + ((x & shared) if keep else 0,)].append(x)
        spliced = set()
        for xs in groups.values():
            values = [{x & b for x in xs} for b in homes]
            spliced.update(map(sum, product(*values)))
        if keep:
            assert spliced == g.yes
        stats.append(len(spliced - g.yes))
    return stats[1]


def separation(g, schedule, block_size):
    blocks = [schedule[i:i+block_size] for i in range(0, len(schedule), block_size)]
    occ = {e: mask(i for i, b in enumerate(blocks) if e in b) for e in range(1, g.d)}
    # Count the incidences in (3) and test the random colouring probabilities exactly.
    heavy = {e for e, ids in occ.items() if ids.bit_count() >= 4}
    light = set(occ) - heavy
    r = sum(occ[e].bit_count() - 1 for e in light)
    x, total = 0, 0
    for p in (0, 1):
        for v in range(g.n):
            star = [e for e in occ if g.edges[e][p] == v]
            parts = []
            for e in star:
                if e in heavy:
                    continue
                component = occ[e]
                for group in parts.copy():
                    if group & component:
                        component |= group
                        parts.remove(group)
                parts.append(component)
            support = sum(parts)
            total += support.bit_count()
            if len(parts) < 2 or any(e in heavy for e in star):
                continue
            x += 1
            ids = coords(support)
            assert len(ids) <= 9
            good = 0
            for z in range(1 << len(ids)):
                red = mask(j for i, j in enumerate(ids) if bit(z, i))
                if red and red != support and all(occ[e] & red in (0, occ[e]) for e in star):
                    good += 1
            assert good == (1 << len(parts)) - 2 and good * 256 >= 1 << len(ids)
    assert total <= 2 * g.n + 2 * len(heavy) + 2 * x + 2 * r
    return len(heavy), x


def plain(n):
    g = Data(n)
    plan = circle(g)
    schedule = [i for i, _, _ in plan if i is not None]
    assert set(schedule) == set(range(g.d))
    assert len(schedule) - g.d == (n + 1) // 2
    orders, traces = set(), {}
    widths = [set() for _ in range(len(schedule)+1)]
    for x in range(1 << g.d):
        ans, tr = circle_run(g, plan, x)
        alt, order = adaptive(g, x)
        assert ans == alt == (x in g.yes)
        orders.add(order)
        for i, state in enumerate(tr):
            widths[i].add(state)
        if ans:
            traces[x] = tr
    bad = max(splice_test(g, schedule, traces, k) for k in range(1, len(schedule)+1))
    assert bad > 0
    sizes = []
    for k in range(1, len(schedule)+1):
        sizes.append(separation(g, schedule, k))
        # A deliberately overused chord, revisited in many different blocks.
        sizes.append(separation(g, [j for i in schedule for j in (i, g.d - 1)], k))
    assert max(v[0] for v in sizes) > 0
    print('plain', n, g.d, len(g.yes), len(schedule) - g.d,
          max(map(len, widths)), len(orders), bad, max(v[1] for v in sizes))


# Padded controls below use four labels per shore.


def essential(layer, n, d):
    return [mask(i for i in range(n)
                 if any(bit(layer[z] ^ layer[z ^ (1 << i)], j)
                        for z in range(1 << n)))
            for j in range(d)]


def small_cover(supports, capacity):
    # All candidate bags on exactly eight test vertices, including both shores.
    full = (1 << len(supports)) - 1
    bags = {}
    for indices in combinations(range(8), capacity):
        b = mask(indices)
        covered = mask(j for j, support in enumerate(supports) if not support & ~b)
        bags[covered] = b
    for k in range(1, 9):
        for choice in combinations(bags, k):
            left, steps = full, []
            for covered in choice:
                assigned = left & covered
                if assigned:
                    steps.append((coords(bags[covered]), coords(assigned)))
                    left &= ~covered
            if left == 0:
                assert len(steps) == k
                return steps
    raise AssertionError('unexpected test size')


def interval_test(d, g, schedule, accepted, traces):
    # Check all intervals against (7) directly using the projection records.
    count = Counter(schedule)
    tokens = [i < g.d or count[i] > 1 for i in schedule]
    assert set(schedule) == set(range(d))
    assert sum(tokens) <= g.d + 2 * (len(schedule) - d)
    checked = 0
    for i in range(len(schedule)):
        seen, charged = 0, 0
        for j in range(i, len(schedule)):
            name = schedule[j]
            seen |= 1 << name
            if tokens[j]:
                charged |= 1 << name
            projection = {}
            for x in accepted:
                tr = traces[x]
                key = (tr[i], tr[j+1], x & charged)
                assert projection.setdefault(key, x & seen) == x & seen
            checked += 1
    return checked


def padded(kind):
    g = Data(4)
    diag = (1, 3, 5, 7)
    d = g.d + 6
    # Raw edges in each XOR, or in a three-bit controlled XOR.
    choices = {
        'copy': [(1,)] * 6,
        'pairs': list(combinations(diag, 2)),
        'triples': list(combinations(diag, 3)) + [(1, 3, 5), (3, 5, 7)],
        'mixed': [(1, 2), (2, 3), (1, 3, 5), (1, 5, 7), (1, 6, 7), (1, 7, 9)],
    }[kind]

    def encode(x):
        result = x
        for j, row in enumerate(choices, g.d):
            if kind == 'mixed' and len(row) == 3:
                val = bit(x, row[0]) & (bit(x, row[1]) ^ bit(x, row[2]))
            else:
                val = (x & mask(row)).bit_count() % 2
            result ^= val << j
        return result

    layers = [list(map(encode, layer)) for layer in g.side]
    answers = set(map(encode, g.yes))
    assert (set(layers[0]) ^ set(layers[1])) - {0} == answers
    supports = [essential(layer, g.n, d) for layer in layers]
    union = [a | b << g.n for a, b in zip(*supports)]
    if kind == 'mixed':
        # Two raw edges at left vertex 0 cancel exactly on that layer.
        assert supports[0][g.d] == 0 and supports[1][g.d] == 3
    bags = small_cover(union, 6)
    schedule = []
    commands = []
    for bag, names in bags:
        for label in bag:
            # A diagonal edge gives either representative, with the same offset.
            anchor = diag[label % g.n]
            schedule.append(anchor)
            commands.append(('load', label))
        for name in names:
            schedule.append(name)
            commands.append(('test', name))
        commands[-1] = ('last', commands[-1][1])

    def run(x, record):
        left, right, nz, values = True, True, 0, 0
        tr = [(left, right, nz, values)] if record else None
        for name, (op, k) in zip(schedule, commands):
            b = bit(x, name)
            if op == 'load':
                values |= g.corrected(name, b) << k
            else:
                assert name == k
                # Unloaded labels are set to zero. The bag contains all essential ones.
                left &= bit(layers[0][values & 15], name) == b
                right &= bit(layers[1][values >> 4], name) == b
                nz |= b
                if op == 'last':
                    values = 0
            if record:
                tr.append((left, right, nz, values))
        return bool(nz and (left ^ right)), tr

    traces, inconsistent = {}, 0
    for x in range(1 << d):
        y = encode(x)
        assert encode(y) == x and bit(y, 0) == bit(x, 0)
        result, tr = run(x, x in answers)
        assert result == (x in answers)
        if result:
            traces[x] = tr
        elif (x & ((1 << g.d) - 1)) in g.yes:
            inconsistent += 1
    assert inconsistent == len(answers) * 63
    checked = interval_test(d, g, schedule, answers, traces)
    print('padded', kind, d, len(bags), len(schedule) - d, len(answers),
          inconsistent, checked)


def two_cycles():
    g = Data(6)
    # In cyclic order the two paths closed by chords 13 and 15 use
    # disjoint vertices. Deleting edge 1 leaves a tree after contraction.
    cycles = ({2, 3, 4, 13}, {6, 7, 8, 15})
    twice = {1, 14}
    kept = set(range(1, g.d)) - twice
    vertices = []
    for i in range(g.n):
        vertices.extend([(0, i), (1, (i + 1) % g.n)])
    used = set()
    for cycle in cycles:
        deg = Counter((p, g.edges[j][p]) for j in cycle for p in (0, 1))
        assert cycle <= kept and set(deg.values()) == {2} and used.isdisjoint(deg)
        used.update(deg)
    assert len(kept) == len(vertices) - 1 + len(cycles)
    # Two extra copies of one chord, supplied by a cap-two shear.
    copies = {13: [g.d, g.d + 1]}
    d = g.d + 2
    expected = {x | (bit(x, 13) * mask(copies[13])) for x in g.yes}
    stages = []
    live, first, schedule = set(), set(), [0]
    peak = 0
    for p, v in vertices:
        commands = []
        for j in range(1, g.d):
            if g.edges[j][p] != v:
                continue
            read = j not in live
            keep = read and j in kept
            aliases = copies.get(j, []) if j not in first else []
            first.add(j)
            if read:
                schedule.extend([j, *aliases])
                if keep:
                    live.add(j)
            else:
                live.remove(j)
            commands.append((j, read, keep, aliases))
        peak = max(peak, len(live))
        stages.append((p, commands))
    assert not live and set(schedule) == set(range(d))
    assert {j for j, k in Counter(schedule).items() if k == 2} == twice
    assert len(schedule) == d + 2
    for x in range(1 << d):
        valid, nonzero, ok, saved = not bit(x, 0), 0, [True, True], {}
        for p, commands in stages:
            prev = None
            for j, read, keep, aliases in commands:
                if read:
                    raw = bit(x, j)
                    nonzero |= raw
                    for other in aliases:
                        valid &= raw == bit(x, other)
                    value = g.corrected(j, raw)
                    if keep:
                        saved[j] = value
                else:
                    value = saved.pop(j)
                ok[p] &= prev is None or prev == value
                prev = value
        assert not saved
        assert bool(valid and nonzero and (ok[0] ^ ok[1])) == (x in expected)
    print('two cycles with copies', d, len(expected), len(schedule) - d, peak)


if __name__ == '__main__':
    for n in range(3, 7):
        plain(n)
    for kind in ('copy', 'pairs', 'triples', 'mixed'):
        padded(kind)
    two_cycles()
