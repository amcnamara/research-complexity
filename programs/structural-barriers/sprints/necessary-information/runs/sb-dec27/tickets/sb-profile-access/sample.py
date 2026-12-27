"""Trace-level tests of phase recovery, the third one and the final parity.

This checks the finite directory logic. Unlike walk.py it does not count the
implementation cost of the sweeps. The scans are bounded in transfer.md.
"""

from collections import Counter
from random import Random
from itertools import product

from profile import a, m, c, table, bit, active, mask, describe

ROW, COL = 4*m, 4*c
N = ROW+COL+m


def layout(rng):
    # Each entry is (base address, sign, first copy flag). The first
    # occurrence order is sorted by base, with random sign order.
    pending, rows, earlier = [], [], []
    for x in range(m):
        first = rng.randrange(2)
        for sign in (first, 1-first):
            while pending and rng.randrange(2):
                rows.append(pending.pop(rng.randrange(len(pending))))
            earlier.append(len(rows))
            rows.append((x, sign, True))
            pending.append((x, sign, False))
    rng.shuffle(pending)
    rows += pending
    columns = list(product(range(c), (0, 1), (True, False)))
    rng.shuffle(columns)
    return rows, columns, earlier


def fresh(span, repeats):
    # Symbols 1..repeats count down at the head. The two end marks are
    # fixed geometry in the trace generator. A second track records visits.
    return 0, 1, [(repeats, 0)]*span


def step(config, repeats):
    pos, direction, cells = config
    q, v = cells[pos]
    assert v < 32
    cells[pos] = (q-1 if q > 1 else repeats, v+1)
    if q == 1:
        if not 0 <= pos+direction < len(cells):
            direction = -direction
        pos += direction
    return pos, direction, cells


def pack(config, reference, width):
    pos, direction, cells = config
    bits = 0
    for j in range((reference-1)*width, (reference+2)*width):
        q, v = cells[j] if 0 <= j < len(cells) else (0, 0)
        assert 0 <= q < 16 and 0 <= v < 32
        code = (q << 7) + (v << 2) + (1 + int(direction > 0) if pos == j else 0)
        bits = (bits << 11) | code
    return bits


def code(bits, seed):
    # Each successive row of the linear map moves the seed by one bit.
    return tuple(((bits & (seed >> i)).bit_count() & 1) for i in range(5*a))


def directory(earlier, span, repeats, width, period, rng):
    last, phase, ref = earlier[-1], 0, 0
    exits, samples, queries = {}, {}, []
    state = fresh(span, repeats)
    for n in range(last+1):
        p, d, cells = state
        if abs(p//width-ref) == 2:
            exits[phase] = n
            phase, ref = phase+1, p//width
        bits = pack(state, ref, width)
        if n % period == last % period:
            assert (phase, bits) not in samples
            samples[phase, bits] = n
        queries.append((phase, ref, n % period, (p, d, cells[:])))
        state = step(state, repeats)
    seed = rng.getrandbits(33*width + 5*a-1)
    index = {(phase, code(bits, seed)): j for (phase, bits), j in samples.items()}
    assert len(index) == len(samples)
    modes = Counter()

    def recover(phase, ref, residue, state):
        # Trial has no absolute request ordinal, no saved query index.
        p, d, cells = state
        config = p, d, cells[:]
        fresh_count = 0
        while residue != last % period:
            config = step(config, repeats)
            fresh_count += 1
            assert fresh_count < period
            if abs(config[0]//width-ref) == 2:
                modes["exit"] += 1
                return exits[phase]-fresh_count
            residue = (residue+1) % period
        modes["sample"] += 1
        return index[phase, code(pack(config, ref, width), seed)]-fresh_count

    recovered = [recover(*q) for q in queries]
    assert recovered == list(range(last+1))
    blocks = {}
    h = 4
    for i, t in enumerate(earlier):
        region = queries[t][-1][0]//width
        x = i//2
        start = (x//h)*h
        prior = earlier[2*start]
        payload = [prior]
        for slot in earlier[2*start+1:2*(start+h)]:
            payload.append(slot-prior)
            prior = slot
        blocks.setdefault(region, {})[start] = payload
    names = {}
    for t in earlier:
        region = queries[t][-1][0]//width
        for start, gaps in blocks[region].items():
            position = 0
            for order, gap in enumerate(gaps):
                position += gap
                if position == recovered[t]:
                    assert t not in names
                    names[t] = start+order//2
    assert names == {slot: i//2 for i, slot in enumerate(earlier)}
    return names, modes, len(index)


def accept(T, rows, cols, ones, length):
    if length != N:
        return False
    values = []
    for tags, base in ((rows, 0), (cols, ROW)):
        live = [tags[j-base] for j in ones if base <= j < base+len(tags)]
        if len(live) != 2 or live[0][:2] != live[1][:2] or live[0][2] == live[1][2]:
            return False
        values.append(live[0][:2])
    (x, sign), (z, beta) = values
    p = sum(j >= ROW+COL for j in ones) & 1
    return p == bit(T[z], x) ^ sign ^ beta


def tests():
    rng = Random(351)
    A, B = [table(i, True) for i in ((0, 0, 0, 0), (1, 2, 2, 1))]
    stats = Counter()
    packed = list(describe(A, B, 0, 32))+list(describe(A, B, 32, 64))
    for _ in range(12):
        rows, cols, earlier = layout(rng)
        for params in ((147, 1, 7, 19), (97, 2, 12, 17),
                       (64, 5, 9, 13), (71, 4, 33, 256)):
            names, modes, count = directory(earlier, *params, rng)
            stats.update(modes)
            stats["entries"] += count
        # Position of the third one relative to the column segment is
        # known modulo 256. Exactly 172 physical column positions exist.
        col_by_residue = {(ROW+i) % 256: z for i, (z, _, _) in enumerate(cols)}
        assert len(col_by_residue) == COL

        def model(ones, length):
            supplied = set(ones)
            first_three = sorted(j for j in ones if j < length-1)[:3]
            if len(first_three) == 3:
                x = names.get(first_three[0])
                z = col_by_residue.get(first_three[2] % 256)
                if x is not None and z in active:
                    center, changed, flip, errors = packed[x]
                    if changed:
                        pair = [bit(center[side ^ flip], z-active.start)
                                for side in (0, 1)]
                        for side, col in errors:
                            pair[side] ^= (z == col)
                        if pair[0] ^ pair[1]:
                            supplied.symmetric_difference_update({length-1})
                            stats["toggle"] += 1
            return accept(A, rows, cols, supplied, length)

        slots = {}
        for i, (x, sign, _) in enumerate(rows):
            slots.setdefault((x, sign), set()).add(i)
        for i, (z, beta, _) in enumerate(cols):
            slots.setdefault((m+z, beta), set()).add(ROW+i)
        for x, z in product(range(m), range(c)):
            hit = slots[x, rng.randrange(2)] | slots[m+z, rng.randrange(2)]
            inner = {rng.randrange(ROW+COL, N-1) for _ in range(3)}
            for tail in (set(), {N-1}):
                word = hit | inner | tail
                assert model(word, N) == accept(B, rows, cols, word, N)
                stats["valid selectors"] += 1
            for bad, length in ((word ^ {rng.randrange(ROW+COL)}, N),
                                (word - {N-1}, N-1), (word, N+1)):
                assert not accept(B, rows, cols, bad, length)
                assert not model(bad, length)
                stats["invalid"] += 1
    print(dict(stats))
    assert all(stats[label] for label in ("sample", "exit", "toggle", "invalid"))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    tests()
