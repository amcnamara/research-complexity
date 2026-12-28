"""Small exact, finite signed readers. Test prefixes by comparing two counts.

The work path changes with supplied bits. A site can serve several fresh
requests and be crossed in both directions. The test oracle has the full
event log. The block estimator gets only local flags, saturated traces and
raw counts. This tests the mathematics of the records, not their tape cost.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

m = c = 4
N = 5 * m + 4 * c
W, K, P, S = 12, 10, 3, 5
size = W * K
bands = [tuple(i * W + j for j in (4, 6, 8)) for i in range(K)]
cuts = sum(bands, ())
M = 460
tot = Counter()


def legal(ones):
    if len(ones) != 4:
        return False
    r = [n for k, n in ones if k == "r"]
    z = [n for k, n in ones if k == "c"]
    if len(r) != 2 or len(z) != 2 or r[0] != r[1] or z[0] != z[1]:
        return False
    x, a = divmod(r[0], 2)
    j, b = divmod(z[0], 2)
    return a ^ b == (0, x & 1, x >> 1, x.bit_count() % 2)[j]


def run(strip, bits, phases):
    # Fixed finite instance. Store the selected tags (up to overflow) and
    # parity in the crossing state. Tour the strip three times. A 1 also
    # triggers an excursion and return before reading the next bit.
    h = 0
    it = iter(bits)
    trace = []
    local = Counter()
    selected, parity = (), 0

    def move(direction, action):
        nonlocal h
        piece = h // 2
        local[piece] += 1
        mark = local[piece] % P == phases[piece]
        trace.append(("m", h, direction, (sweep, action, selected, parity), mark))
        h += direction
        assert 0 <= h < size

    for sweep, way in enumerate((1, -1, 1)):
        for j in range(size):
            for idx, tag in enumerate(strip[sweep, h]):
                v = next(it, None)
                trace.append(("b", h, v, None, False))
                if v is None:
                    return trace, False
                if v:
                    if tag[0] == "y":
                        parity ^= 1
                    elif len(selected) < 5:
                        selected += (tag,)
                    direction = 1 if h < size // 2 else -1
                    for step in range(7):
                        move(direction, ("out", idx, step, direction))
                    for step in range(7):
                        move(-direction, ("in", idx, step, direction))
            if j + 1 < size:
                move(way, "scan")
    v = next(it, None)
    trace.append(("b", h, v, None, False))
    # "legal" compares to the selected signs. Toggle one sign twice
    # in the record when parity is odd, one occurrence per mirror.
    norm = [(kind, n ^ int(kind == "c" and parity)) for kind, n in selected]
    return trace, v is None and legal(norm)


def levels(log):
    return [i + 1 for i, event in enumerate(log) if event[-1]]


def supplied(log):
    return [v for op, _, v, _, _ in log if op == "b" and v is not None]


def exterior(log, cut, p, column, histories, key_vectors, projections):
    # p indexes an event, not an input position.
    left = log[p][1] >= cut
    key = []
    vector = [0] * 5
    hist = []
    ones = 0
    for i, (op, h, v, state, mark) in enumerate(log):
        out = (h < cut) == left
        if i == p:
            designation = (ones, len(key))
        if op == "m" and min(h, h + v) == cut - 1:
            key.append((v, state, ones))
        if out:
            hist.append((op, h, v, mark))
            if op == "b" and v == 0:
                vector[ones] += 1
        if op == "b" and v == 1:
            ones += 1
    assert ones == 4
    k = (cut, left, column, tuple(key), designation)
    key_vectors[k].add(tuple(vector))
    assert len(key_vectors[k]) <= 2 * c
    assert histories.setdefault((k, tuple(vector)), hist) == hist
    tot["exteriors"] += 1
    # Count the projected values directly on this exterior.
    n = len(key)
    if n > S:
        return n
    outside_cuts = [b for b in cuts if (b < cut if left else b > cut)]
    accum = Counter()
    waiting = []
    for op, h, v, mark in hist:
        if op == "b":
            if v != 0:
                projections[n].update(waiting)
                waiting = [0] if v == 1 else []
            else:
                waiting = [x + 1 for x in waiting]
            if v is not None:
                accum.update(b for b in outside_cuts if (h < b) == left)
        if mark:
            waiting.append(0)
        leaves = op == "m" and min(h, h + v) == cut - 1
        if leaves:
            waiting.clear()
        if leaves or mark or (op == "b" and v == 1):
            projections[n].update(accum.values())
    return n


def chunk_test(log, phases, chunk=2):
    # Each local piece has 2 sites and P > chunk. Compare clipped
    # per-piece predictions to the unbounded local ordinal clock.
    moves = [x for x in log if x[0] == "m"]
    phase, fresh = Counter(), Counter()
    j = 0
    while j < len(log):
        start = log[j][1] // 2
        dist = {}
        for i in range(max(start - 1, 0), min(start + 2, size // 2)):
            d = (phases[i] - phase[i] - 1) % P + 1
            dist[i] = min(chunk + 1, d)
        inc, bits = Counter(), Counter()
        while j < len(log) and sum(inc.values()) < chunk:
            op, h, v, _, mark = log[j]
            i = h // 2
            if op == "m":
                inc[i] += 1
                assert mark == (dist[i] == inc[i])
            elif v is not None:
                bits[i] += 1
            j += 1
        phase.update(inc)
        fresh.update(bits)
    assert sum(fresh.values()) == len(supplied(log))
    assert sum(phase.values()) == len(moves)
    tot["chunks checked"] += 1


def measure(log, p, table, projections, minima, train=False):
    # Generate the live data. An unlisted crossing key in a trial fails.
    edges = {k: [] for k in cuts}
    counts = Counter()
    end = log[-1][1] + (log[-1][2] if log[-1][0] == "m" else 0)
    special = {0, end}
    for op, h, v, state, _ in log:
        if op == "b":
            assert v is not None
            counts[h // 2] += 1
            if v:
                special.add(h)
        else:
            edge = max(h, h + v)
            if edge in edges and len(edges[edge]) < S:
                edges[edge].append((v, state))

    selected = [min(band, key=lambda i: len(edges[i])) for band in bands]
    bounds = [0] + selected + [size]
    blocks = []
    psite = log[p][1]
    for lo, hi in zip(bounds, bounds[1:]):
        if lo <= psite < hi:
            center = len(blocks)
        true = sum(counts[j] for j in range(lo // 2, hi // 2))
        if lo == 0 or hi == size or any(lo <= x < hi for x in special):
            n = true
            tot["raw"] += 1
        elif S in (len(edges[lo]), len(edges[hi])):
            n = true
            tot["saturated"] += 1
        else:
            key = (lo, hi, tuple(edges[lo]), tuple(edges[hi]))
            if train:
                table.setdefault(key, true)
            if key not in table:
                tot["failed lookup"] += 1
                return None
            n = table[key]
            assert n == true
            tot["lookup"] += 1
        blocks.append(n)

    # Only the test checks the existence of the proof's neighboring cut.
    # The actual encoding is a search for a list containing the integer.
    n = blocks[center]
    for order, step in ((range(center), 1), (range(K, center, -1), -1)):
        val = 0
        for j in order:
            val += blocks[j]
            b = j if step == 1 else j - 1
            proof_band = b + step
            if train and (psite // W - proof_band) * step >= 1:
                s = minima[proof_band]
                if s <= S:
                    assert val in projections[s]
                    tot["compressed"] += 1
            if train and len(edges[selected[b]]) < minima[b]:
                tot["future crossings"] += 1
        n += val
    assert n == len(supplied(log))
    tot["measured"] += 1
    return n


def seek(log, p, start, C, table, projections, minima, required=None):
    # log starts with the entire snapshot. Its tail is an experiment
    # supplying only zeros. start is the event index of the last fresh one.
    marks = [start + 1] + [j for j in levels(log) if j > start + 1]

    def trial(i):
        if i >= len(marks):
            return None
        return measure(log[:marks[i]], p, table, projections, minima)

    n = trial(0)
    if n is None or n > C:
        return None
    lo, hi = 0, M + 1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        v = trial(mid)
        if v is not None and v <= C:
            lo = mid
        else:
            hi = mid

    end = marks[lo]
    n = trial(lo)
    remain = C - n
    site = log[end-1][1] + (log[end-1][2] if lo else 0)
    if required is not None:
        assert end == max(j for j in marks if j <= required)
        i, j = sorted((site // W, log[p][1] // W))
        if j - i > 8:
            s = min(minima[i + 3:j - 2])
            if s <= S:
                assert remain in projections[s]
                tot["far returns"] += 1
    moves = 0
    for j in range(end, len(log)):
        if log[j][0] == "m":
            moves += 1
            if moves > W:
                return None
        elif remain:
            remain -= 1
        else:
            assert C == len(supplied(log[:j]))
            if required is not None:
                assert j == required
            return j
    return None


def example(strip, phases):
    slots = [t for i in range(3) for j in (range(size) if i != 1
             else reversed(range(size))) for t in strip[i, j]]
    assert len(slots) == N
    projections = [{0} for _ in range(S+1)]
    table = {}
    histories, key_vectors = {}, defaultdict(set)
    cases = []
    for r, z in product(range(2*m), range(2*c)):
        hot = {("r", r), ("c", z)}
        bits = [int(t in hot) for t in slots]
        log, ok = run(strip, bits, phases)
        assert ok == legal(sorted(hot)*2)
        if not ok:
            continue
        pbit = slots.index(("r", r))
        req = [i for i, e in enumerate(log) if e[0] == "b"]
        p = req[pbit]
        assert sum(e[4] for e in log) <= M
        chunk_test(log, phases)
        prev = 0
        for i, e in enumerate(x for x in log if x[0] == "m"):
            if e[-1]:
                prev = i + 1
            if i + 1 - prev >= W:
                return False
        k = {cut: exterior(log, cut, p, z, histories, key_vectors, projections)
             for cut in cuts}
        minima = [min(k[u] for u in group) for group in bands]
        cases.append((log, bits, pbit, p, req, minima))

    for i in range(S):
        projections[i+1].update(projections[i])
    tot["keys"] += len(key_vectors)
    tot["distinct histories per key summed"] += len(histories)
    # Train the count table on all eligible genuine prefix points only.
    for log, bits, _, p, req, minima in cases:
        for j in levels(log) + [req[i]+1 for i in range(N) if bits[i]]:
            if j > p:
                measure(log[:j], p, table, projections, minima, True)
    tot["table entries"] += len(table)

    for log, bits, pbit, p, req, minima in cases:
        for start in range(pbit, N):
            if not bits[start]:
                continue
            C = next((i for i in range(start+1, N) if bits[i]), N)
            virtual = bits[:start+1] + [0]*(N-start)
            trial, ok = run(strip, virtual, phases)
            assert not ok and trial[:req[C]] == log[:req[C]]
            got = seek(trial, p, req[start], C, table, projections, minima, req[C])
            assert got == req[C]
            tot["exact calls"] += 1

            # Include incompatible requests, wrong prefixes and unknown keys.
            for target in (start, min(N, C+3), N):
                bad = virtual.copy()
                # Keep the designated and current ones, perturb a different bit.
                if pbit < start and start >= 2:
                    j = next(j for j in range(start) if j != pbit)
                    bad[j] ^= 1
                if pbit == start and start:
                    bad[max(0, pbit - 1)] = 1
                alt, _ = run(strip, bad, phases)
                new = [i for i, e in enumerate(alt) if e[0] == "b"]
                got = seek(alt, new[pbit], new[start], target, table, projections, minima)
                if got is None:
                    tot["adverse failed"] += 1
                else:
                    assert got == new[target]
                    tot["adverse exact"] += 1
    return True


def main():
    rnd = Random(303)
    for test in range(12):
        # Separate mirror copies even in ordered instances.
        chunks = [[(kind, i) for i in range(8)] for kind in "cr"]
        order = list(combinations(range(4), 2))[test % 6]
        chunks = [chunks[0] if i in order else chunks[1] for i in range(4)]
        labels = sum(chunks, []) + [("y", i) for i in range(m)]
        if test >= 6:
            rnd.shuffle(labels)
        strip = defaultdict(list)
        sites = sorted((rnd.randrange(3), rnd.randrange(size)) for _ in labels)
        for (sweep, index), t in zip(sites, labels):
            strip[sweep, index if sweep != 1 else size - 1 - index].append(t)
        for _ in range(200):
            phases = [rnd.randrange(P) for _ in range(size // 2)]
            previous = tot.copy()
            if example(strip, phases):
                break
            tot.clear()
            tot.update(previous)
            tot["resampled"] += 1
        else:
            raise AssertionError("no good phases")
    for key in ("lookup", "compressed", "far returns", "saturated",
                "failed lookup", "adverse exact", "adverse failed"):
        assert tot[key], key
    print(dict(sorted(tot.items())))


if __name__ == "__main__":
    main()
