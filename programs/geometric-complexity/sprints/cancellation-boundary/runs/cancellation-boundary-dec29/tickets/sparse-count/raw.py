"""Replay the sparse affine readings directly on triangular assignment bits."""
from collections import Counter
from itertools import product
from math import comb
from random import Random

from mask import placements
from prices import U, chart, dot, primary, probes


def order(plan, mode, rng=None):
    groups, links = plan
    N = sum(map(len, groups))
    size = 11*N//2
    rows = list(range(size))
    if mode == 'short':
        edges = [(e, u//3, v//3) for u, v, e in links if u % 3 == 0]
        edges.sort(key=lambda p: (sum(p[0]), p[0]) if p[0] else (2*len(groups), ()))
        rows = []
        for _, b, c in edges:
            for q in (b, c):
                rows.extend([q, N+3*q, N+3*q+1, N+3*q+2])
        rows.extend(range(4*N, size))
    if mode == 'shuffle':
        rng.shuffle(rows)
    assert sorted(rows) == list(range(size))
    return {row: i for i, row in enumerate(rows)}


def pos(loc, row, partner):
    assert row != partner
    return loc[partner]+int(loc[partner] < loc[row])


def length(plan, loc):
    groups, links = plan
    N = sum(map(len, groups))
    bit = 0
    for b in range(N):
        sites = [pos(loc, b, N+3*b+j) for j in range(3)]
        bit += max(sites)-min(sites)
    chain = len(links)
    for u, v, _ in links:
        for j, k in ((u, v), (v, u)):
            chain += 1 + abs(pos(loc, N+j, j//3)-pos(loc, N+j, N+k))
    return bit+chain


def physical(plan, loc):
    groups, links = plan
    N = sum(map(len, groups))
    sites = {}
    wires = {}
    def a(i, j):
        return ('a', i, pos(loc, i, j))
    for b in range(N):
        terminals = sorted(a(b, N+3*b+j) for j in range(3))
        for left, right in zip(terminals, terminals[1:]):
            wires[b, left] = [(('a', b, j), ('a', b, j+1), 0)
                              for j in range(left[2], right[2])]
        for j in range(3):
            sites['b', 3*b+j] = a(b, N+3*b+j)
            sites['y', 3*b+j] = a(N+3*b+j, b)
    for j in range(3*N, 9*N//2):
        sites['y', j] = a(N+j, 0)

    def row(j, k):
        y, pair = sites['y', j], a(N+j, N+k)
        lo, hi = sorted((y, pair))
        path = [lo]+[('s', N+j, i) for i in range(lo[2], hi[2])]+[hi]
        return [(l, r, int(r == hi)) for l, r in zip(path, path[1:])]

    for u, v, _ in links:
        cross = [(a(N+u, N+v), a(N+v, N+u), 0)]
        wires['e', u] = row(u, v)+cross+row(v, u)
    count = sum(map(len, wires.values()))
    active = set(sites.values()) | {q for chain in wires.values()
                                    for l, r, _ in chain for q in (l, r)}
    assert count == length(plan, loc) and len(active) == 4*N+count
    assert len({frozenset((l, r)) for path in wires.values() for l, r, _ in path}) == count

    def readings(vals):
        costs = Counter()
        for key, path in wires.items():
            cost = sum(vals[l] ^ vals[r] ^ flip for l, r, flip in path)
            costs[key if key[0] == 'e' else key[0]] += cost
        out = {('x', i): vals[sites['b', 3*i+1]] for i in range(N)}
        out[U] = 0
        for j in range(9*N//2):
            out['y', j] = vals[sites['y', j]]
            if j < 3*N:
                z = vals[sites['b', j]] * out['y', j]
                if j % 3 != 2:
                    out['z', j] = z
                else:
                    out[U] += z
        for u, v, _ in links:
            cost = costs['e', u] + (4*costs[u//3] if u % 3 == 2 else 0)
            twice = 2-out['y', u]-out['y', v]-cost
            assert twice % 2 == 0
            out['e', u] = twice//2
        return out, costs
    return active, readings


def mixed(loc, active, bits, choice):
    out = {}
    for name, row, k in active:
        if row < len(bits):
            assert name == 'a'
            out[name, row, k] = bits[row]
        else:
            dest = pos(loc, row, choice[row])
            out[name, row, k] = int(dest == k if name == 'a' else dest <= k)
    return out


def checks(n, mode):
    rng = Random(191+n)
    plan = placements(n)
    groups, links = plan
    N = sum(map(len, groups))
    s = 9*N//2
    loc = order(plan, mode, rng)
    active, extract = physical(plan, loc)
    original = primary(*plan)
    c, h = probes(plan, [list(range(n-2)), list(reversed(range(n-2)))])
    total = 0
    for x in product((0, 1), repeat=n):
        target = chart(plan, x)
        choices = {N+j: j//3 if j < 3*N else 0 for j in range(s)}
        for u, v, _ in links:
            if target['e', u]:
                choices[N+u], choices[N+v] = N+v, N+u
        vals = mixed(loc, active, [target['x', j] for j in range(N)], choices)
        actual, _ = extract(vals)
        assert actual == target
        total += 1
    for _ in range(36):
        # Random unrestricted mixed choices, allowing links outside the mask.
        rows = list(range(N, N+s))
        rng.shuffle(rows)
        choices = {r: rng.randrange(N) for r in rows}
        for i in range(0, rng.randrange(s//2+1)*2, 2):
            u, v = rows[i:i+2]
            choices[u], choices[v] = v, u
        bits = [rng.randrange(2) for _ in range(N)]
        obs, costs = extract(mixed(loc, active, bits, choices))
        for u, v, _ in links:
            assert obs['e', u] == int(choices[N+u] == N+v)
        # No mixed or endpoint constraints on the raw triangular input.
        raw = {k: rng.randrange(2) for k in active}
        obs, costs = extract(raw)
        gap = s-dot(original, obs)
        assert gap >= sum(costs.values()) and h-dot(c, obs) >= gap
    return total


def intervals():
    tested = 0
    for length0 in range(1, 10):
        for flip in (set(), {0, length0-1} if length0 > 1 else set()):
            table = Counter()
            for bits in product((0, 1), repeat=length0+1):
                val = sum(a ^ b ^ int(j in flip)
                          for j, (a, b) in enumerate(zip(bits, bits[1:])))
                table[bits[0], bits[-1], val] += 1
                tested += 1
            for (a, b, k), count in table.items():
                assert (a ^ b) == k % 2 and count == comb(length0, k)
    print("raw path patterns", tested)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    intervals()
    tests = sum(checks(n, mode) for n in range(4, 9)
                for mode in ('dense', 'short', 'shuffle'))
    print("correlation records, arbitrary mixed, unrestricted", tests, 15*36, 15*36)
    for n in (8, 16, 32, 64, 128):
        plan = placements(n)
        costs = [length(plan, order(plan, mode)) for mode in ('dense', 'short')]
        print("inputs, bit-first length, interleaved length", n, *costs)
