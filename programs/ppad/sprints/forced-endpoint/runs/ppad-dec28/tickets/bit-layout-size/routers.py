"""Boolean wiring for two-stage packing, with small test schedules.

Gate terminals 0 and 1 are constants. Each list of links is indexed by
destination, with (source, enable gate) pairs. Links never depend on input
values at compile time. The polynomial bounds use the graphs in routing.md,
not the finite fallback in Tiny.
"""
from collections import defaultdict


def prefix(g, flags):
    """First true flag, with an explicit wire per earlier candidate."""
    return [g.all(b, *(g.neg(x) for x in flags[:i])) for i, b in enumerate(flags)]


def single(g, occupied):
    """Is exactly one edge active? Only O(D log(D+1)) wires for D ports."""
    clashes = []
    for b in range((len(occupied)-1).bit_length()):
        sides = [g.any(*(flag for i, flag in enumerate(occupied) if (i >> b) & 1 == s))
                 for s in (0, 1)]
        clashes.append(g.all(*sides))
    return g.all(g.any(*occupied), g.neg(g.any(*clashes)))


def peel(g, flags, batches):
    """Each batch supplies a fixed list of buckets for one peeling round."""
    links = []
    for buckets in batches:
        choices = defaultdict(list)
        at = len(links)
        for j, src in enumerate(buckets):
            good = single(g, [flags[i] for i in src])
            links.append([])
            for i in src:
                choices[i].append((at+j, good))
        after = list(flags)
        for i, options in choices.items():
            eligible = [ok for _, ok in options]
            for (dst, _), gate in zip(options, prefix(g, eligible)):
                links[dst].append((i, g.all(flags[i], gate)))
            after[i] = g.all(flags[i], g.neg(g.any(*eligible)))
        flags = after
    return links, flags


class Sparse:
    """Theoretical interface. graph(L,k) lists right buckets of input IDs."""
    def __init__(self, padding, rounds, graph):
        self.padding, self.rounds, self.graph = padding, rounds, graph

    def pack(self, g, flags, k):
        assert 1 <= k <= len(flags)
        if len(flags) == 1:
            links, left = [[(0, flags[0])]], [0]
        else:
            buckets = self.graph(len(flags), max(k, 2))
            links, left = peel(g, flags, [buckets]*self.rounds)
        assert len(links) <= self.padding*k
        return links + [[]]*(self.padding*k-len(links)), g.neg(g.any(*left))


class Tiny:
    """Fixed small tests only. One isolation pass followed by priority slots."""
    padding = 2

    @staticmethod
    def pack(g, flags, k):
        assert 1 <= k <= len(flags) <= 64
        buckets = [list(range(j, len(flags), k)) for j in range(k)]
        links, left = peel(g, flags, [buckets])
        # Guarantee k transfers on these finite instances even if all collided.
        # Allow over-cap success when an isolated transfer already took place.
        for _ in range(k):
            wins = prefix(g, left)
            links.append(list(enumerate(wins)))
            left = [g.all(b, g.neg(w)) for b, w in zip(left, wins)]
        return links, g.neg(g.any(*left))


def move(g, links, payload):
    width = len(payload[0])
    return [[g.any(*(g.all(en, payload[i][j]) for i, en in group))
             for j in range(width)] for group in links]


def transposed(links, length):
    reverse = [[] for _ in range(length)]
    for j, group in enumerate(links):
        for i, en in group:
            reverse[i].append((j, en))
    return reverse


def direct(g, table, queries):
    """The active flag comes first, then the low bit of the address."""
    return [g.all(q[0], g.any(*(g.all(g.match(q[1:], j), b)
                              for j, b in enumerate(table)))) for q in queries]


def packed(g, table, queries, digit, policy):
    length, radix = len(table), 1 << digit
    assert length == len(queries) == 1 << (len(queries[0])-1)
    if length <= radix:
        return direct(g, table, queries)
    chunk = length // radix
    slack = policy.padding
    cols = [q[:-digit] for q in queries]
    # Each chunk holds the data followed by its vector of query records.
    candidates, use, routes = [], [], []
    for row in range(radix):
        marks = [g.all(q[0], g.match(q[-digit:], row)) for q in queries]
        trials = [policy.pack(g, marks, j*chunk) for j in range(1, radix+1)]
        accepted = prefix(g, [ok for _, ok in trials])
        grouped = [[] for _ in range(slack*length)]
        for (links, _), winner in zip(trials, accepted):
            for cell, options in enumerate(links):
                grouped[cell].extend((i, g.all(winner, en)) for i, en in options)
        routes.append(grouped)
        records = move(g, grouped, cols)
        for j in range(slack*radix):
            use.append(g.any(*accepted[j//slack:]))
            window = records[j*chunk:(j+1)*chunk]
            candidates.append(table[row*chunk:(row+1)*chunk] +
                              [bit for rec in window for bit in rec])

    slots, _ = policy.pack(g, use, 2*slack*radix)
    children = move(g, slots, candidates)
    replies = []
    width = len(cols[0])
    for block in children:
        child = [block[j:j+width] for j in range(chunk, len(block), width)]
        replies.append(packed(g, block[:chunk], child, digit, policy))
    restored = move(g, transposed(slots, len(candidates)), replies)
    back = []
    for row, links in enumerate(routes):
        area = restored[row*radix*slack:(row+1)*radix*slack]
        bits = [[v] for packet in area for v in packet]
        back.append(move(g, transposed(links, length), bits))
    return [g.any(*(line[i][0] for line in back)) for i in range(length)]


def mux(g, choose, first, second):
    return g.any(g.all(choose, first), g.all(g.neg(choose), second))


def word_lt(g, x, y):
    """Balanced comparison, low bit first. Each pair is (equal, less)."""
    states = [(g.same(a, b), g.all(g.neg(a), b)) for a, b in zip(x, y)]
    while len(states) > 1:
        step = []
        for (le, ll), (he, hl) in zip(states[::2], states[1::2]):
            step.append((g.all(le, he), g.any(hl, g.all(he, ll))))
        states = step + (states[-1:] if len(states) % 2 else [])
    return states[0][1]


def sorted_reads(g, table, queries):
    """Bitonic sort, copy the most recent data bit, reverse each swap."""
    length = len(table)
    assert length == len(queries) == 1 << (len(queries[0])-1)
    width = length.bit_length()-1
    records = [[0]+[(i >> j) & 1 for j in range(width)]+[v]
               for i, v in enumerate(table)]
    records.extend([1]+q[1:]+[0] for q in queries)
    n = len(records)
    trace = []
    size = 2
    while size <= n:
        shift = size//2
        while shift:
            for i in range(n):
                j = i ^ shift
                if i >= j:
                    continue
                u, v = records[i], records[j]
                a, b = (u, v) if i & size else (v, u)
                swap = word_lt(g, a[:-1], b[:-1])
                trace.append((i, j, swap))
                records[i] = [mux(g, swap, z, y) for y, z in zip(u, v)]
                records[j] = [mux(g, swap, y, z) for y, z in zip(u, v)]
            shift //= 2
        size *= 2
    state = [(g.neg(rec[0]), rec[-1]) for rec in records]
    step = 1
    while step < n:
        following = state[:step]
        for (lh, lv), (rh, rv) in zip(state, state[step:]):
            following.append((g.any(lh, rh), mux(g, rh, rv, lv)))
        state = following
        step *= 2
    bits = [v for _, v in state]
    for i, j, swap in reversed(trace):
        x, y = bits[i], bits[j]
        bits[i], bits[j] = mux(g, swap, y, x), mux(g, swap, x, y)
    return [g.all(q[0], v) for q, v in zip(queries, bits[length:])]
