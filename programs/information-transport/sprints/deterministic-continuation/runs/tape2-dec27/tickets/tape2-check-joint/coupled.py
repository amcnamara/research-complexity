"""Finite stress test of joint stopping on actual opposite MCSP labels.

This is a small, fixed-length diagnostic, outside the asymptotic B range.
Bit i of a packed word is the value at address i. The first 64 bits are zero.
"""
from collections import Counter, defaultdict
from itertools import combinations, product

B, W = 64, 8
MASK = (1 << B) - 1
INITIAL = sum((i * 7 % 11 < 4) << i for i in range(B))


def catalogue():
    # Jointly available wires retain sharing. For nonconstant functions
    # propagation eliminates constants, and both constants cost at most 1.
    full = (1 << (2 * B)) - 1
    inputs = tuple(sum(((i >> j) & 1) << i for i in range(2 * B)) for j in range(7))
    all_yes = {0, full, *inputs}
    states = {inputs}
    for depth in range(1, 5):
        more = set()
        for wires in states:
            new = {full ^ a for a in wires}
            for a, b in combinations(wires, 2):
                new.update((a & b, a | b))
            all_yes.update(new)
            if depth < 4:
                new.difference_update(wires, (0, full))
                more.update(tuple(sorted((*wires, c))) for c in new)
        states = more
    return len(all_yes), sorted(v >> B for v in all_yes if not (v & MASK))


def read(word):
    # Unrolled finite control, independent of elapsed time. On a one, pause once.
    # On a one in lane 1, make a two-step excursion without advancing.
    # Store the scanned input before the last step of each letter, which
    # advances and moves right. The configuration at the marker has head B.
    moves, steps = 0, 0
    ports = []
    for i in range(0, B, W):
        byte = (word >> i) & 255
        p = W + 2 * ((byte >> 1) & 1)
        out = (word >> (i+W)) & 1 if i+W < B else 2
        ports.append((byte & 1, out, p, i, i+W))
        moves += p
        steps += p + byte.bit_count()
    return moves, steps, ports


def walks(word):
    # Post-marker visits. Each entry gives the departure tile and the
    # successive head positions including the last landing. On the first
    # pass a high lane-7 bit causes two extra internal traversals. States
    # agree at tile boundaries and no post-marker step changes the tape.
    yield -1, (B, B-1)
    for phase in range(3):
        for j in (range(8) if phase == 1 else reversed(range(8))):
            a, b = j*W, (j+1)*W-1
            if phase == 1:
                path = tuple(range(a, b+2))
            else:
                extra = ()
                if phase == 0 and word >> b & 1:
                    extra = tuple(range(b, a, -1)) + tuple(range(a, b))
                path = extra + tuple(range(b, a-2, -1))
            yield j, path
        if phase < 2:
            yield (-1, (-1, 0)) if phase == 0 else (-1, (B, B-1))
    # From -1 a final scan in finite control can identify the unchanged
    # suffix and give exactly one verdict by the complete catalogue.


R, U, CAP = 8, 3, 3


def observe(word, target):
    # Index an edge by its right endpoint. The old span is [0,64].
    edges, sites, moves, segments = Counter(), [], [], []
    first = second = 0
    n = 0
    for j, path in walks(word):
        for k, (x, y) in enumerate(zip(path, path[1:]), 1):
            assert abs(x-y) == 1
            n += 1
            e = max(x, y)
            edges[e] += 1
            if 0 < e <= B and edges[e] <= CAP and len(moves) < target:
                moves.append(e)
            for s in (e-1, e):
                if 0 <= s < B and ((word ^ INITIAL) >> s) & 1:
                    if s not in sites and min(edges[s], edges[s+1]) >= U:
                        sites.append(s)
            if len(sites) >= R and not first:
                first = n
            if len(moves) == target and not second:
                second = n
            if first and second:
                segments.append((j, path[:k+1]))
                order = (first > second) - (first < second)
                return segments, sites[:R], moves, order
        segments.append((j, path))
    raise AssertionError("both toy targets must be reached")


def signatures(word, segments):
    # Keep the endpoint tile and last, possibly unfinished, visit fixed.
    # A number of complete visits fixes the phases and directions here.
    _, _, ports = read(word)
    last, path = segments[-1]
    fixed = {last, path[-1] // W}
    counts = Counter(j for j, _ in segments)
    return {j: (j, ports[j], counts[j]) for j in range(8) if j not in fixed}


def alternatives(y, choices):
    # Keep the reference plus one donor with the opposite excursion bit
    # if possible, then another distinct byte.
    return sorted(choices, key=lambda v: (v != y, not ((v ^ y) & 128), v))[:3]


def replay(word, z, obs, changed, protected, retained):
    original, _, _, _ = obs
    before, ticks, ports = read(word)
    after, time, new_ports = read(z)
    assert (before, ports) == (after, new_ports)
    assert z != word and ((z ^ word) & ~sum(255 << (j*W) for j in changed)) == 0
    # Replay through the same visit endpoint, even when the new observer
    # would stop elsewhere. Compare with the actual run on the mixed word.
    edges, length = Counter(), 0
    for k, ((j, prev), (tile, now)) in enumerate(zip(original, walks(z))):
        assert j == tile
        if k+1 == len(original):
            assert j not in changed
            now = now[:len(prev)]
        if j not in changed:
            assert prev == now
        else:
            assert (prev[0], prev[-1]) == (now[0], now[-1])
        length += len(now)-1
        edges.update(max(a,b) for a,b in zip(now, now[1:]))
    assert k+1 == len(original)
    for s in protected:
        assert (z >> s & 1) == (word >> s & 1) != (INITIAL >> s & 1)
        assert min(edges[s], edges[s+1]) >= U
    assert Counter(retained) <= edges
    assert sum(min(CAP, edges[e]) for e in range(1,B+1)) >= len(retained)
    old_length = sum(len(path)-1 for _, path in original)
    return ticks != time, length < old_length, len(changed)


def check(yes, target):
    pool = defaultdict(set)
    observations = {}
    for y in yes:
        observations[y] = obs = observe(y, target)
        for j, sig in signatures(y, obs[0]).items():
            pool[sig].add(y >> (j*W) & 255)
    labels = set(yes)
    results = Counter()
    for y, obs in observations.items():
        segs, sites, moves, order = obs
        options = {j: alternatives(y >> (j*W) & 255, pool[sig])
                   for j, sig in signatures(y, segs).items() if len(pool[sig]) > 1}
        # Fix ONE pair for all its mixtures. Charge adjacent cells and
        # both endpoints of every clipped move, even on a tile boundary.
        def exposed(x, pair):
            return x // W in pair
        candidates = []
        for pair in combinations(options, 2):
            keep = [s for s in sites if not any(exposed(a, pair) for a in (s-1,s,s+1))]
            kept = [e for e in moves if not (exposed(e-1, pair) or exposed(e, pair))]
            if 2*len(keep) >= R and 2*len(kept) >= target:
                score = len(keep)*target + len(kept)*R
                candidates.append((score, pair, keep, kept))
        if not candidates:
            continue
        _, pair, keep, kept = max(candidates)
        rejected = set()
        for a,b in product(*(options[j] for j in pair)):
            z = y
            for j, v in zip(pair, (a,b)):
                z = (z & ~(255 << (j*W))) | (v << (j*W))
            if z in labels:
                continue
            delta = {j for j in pair if (z ^ y) >> (j*W) & 255}
            waits, shorter, count = replay(y, z, obs, delta, keep, kept)
            assert z not in rejected
            rejected.add(z)
            results["NO"] += 1
            results["both tiles"] += count == 2
            results["read duration changed"] += waits
            results["shorter return"] += shorter
            results["stop order changed"] += observe(z, target)[3] != order
            results[("clip last", "tie", "sites last")[order+1]] += 1
        results["families"] += len(rejected) >= 2
    return results


def control(yes):
    # Deleting the move field merges records for the first tile. A zero
    # suffix and a repeated 0xaa are genuine YES donors. Substituting just
    # the first byte yields a NO with the same held symbols and extrema.
    y, donor, z = 0, MASK // 3 * 2, 0xaa
    assert y in yes and donor in yes and z not in yes
    a, b = read(y)[2][0], read(donor)[2][0]
    assert a[:2] + a[3:] == b[:2] + b[3:] and read(y)[0]+2 == read(z)[0]
    # Equal displacements and endpoint need not give the same span.
    left, right = (0, -1, 0, 1), (0, 1, 0, 1)
    assert left[-1] == right[-1] and len(left) == len(right) and min(left) != min(right)


def read_stops(yes):
    # Stop after an exact move budget. Vary a completed tile with a
    # matching record. Count stops on a pause and on marker arrival.
    by_port = defaultdict(set)
    for y in yes:
        by_port[read(y)[2][0]].add(y & 255)
    labels = set(yes)
    paid = Counter()
    for y in yes:
        p, _, visits = read(y)
        # Position of an excursion relative to the start of this read.
        holds, moves = set(), 0
        for visit in visits:
            if visit[2] == W+2:
                holds.update((moves+2, moves+3))
            moves += visit[2]
        for budget in (58, 66, 70):
            if p < budget:
                continue
            for v in by_port[visits[0]]:
                z = (y & ~255) | v
                if z in labels:
                    continue
                # Everything after this first tile is kept. The next
                # exposed letter agrees at the join.
                assert read(z)[0] == p >= budget and visits[0][2] < budget
                paid["NO"] += 1
                paid["during hold"] += budget in holds
                paid["on marker arrival"] += budget == p
    assert min(paid.values()) > 0
    return paid


if __name__ == "__main__":
    full, positives = catalogue()
    print("full catalogue and zero-prefix completions", full, len(positives))
    assert (full, len(positives)) == (29983, 1954)
    control(positives)
    print("read stops", read_stops(positives))
    combined = Counter()
    for target in (80, 160):
        counts = check(positives, target)
        print(target, counts)
        assert counts["families"] == len(positives)
        combined.update(counts)
    assert all(combined[k] > 0 for k in (
        "clip last", "tie", "sites last", "both tiles", "read duration changed",
        "shorter return", "stop order changed"))
    print("combined", combined)
