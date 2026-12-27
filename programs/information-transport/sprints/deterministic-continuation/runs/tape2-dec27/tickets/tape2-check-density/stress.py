"""Finite checks of the two-edge crop, the local replay and both schedules."""

from collections import Counter
from itertools import product
from math import isqrt


def crop(lo, width, hits, u, changed):
    cold = [e for e in range(lo, lo + width + 1) if hits[e] < u]
    interior = set() if len(cold) < 2 else set(range(cold[0], cold[-1]))
    exterior = set(range(lo, lo + width)) - interior
    paid = {x for x in changed if min(hits[x], hits[x+1]) >= u}
    fringe = (exterior & changed) - paid
    assert len(fringe) <= 2
    if fringe:
        assert fringe <= {cold[0]-1, cold[-1]}
    return interior, exterior & changed, paid


def all_profiles():
    tested = tight = 0
    for width in range(1, 9):
        for profile in product((0, 1), repeat=width+1):
            hits = dict(enumerate(profile))
            for mask in range(1 << width):
                changed = {s for s in range(width) if (mask >> s) & 1}
                interior, outside, paid = crop(0, width, hits, 1, changed)
                enters = sum(hits[e] for e in range(width+1)
                             if ((e-1 in interior) != (e in interior)))
                assert enters == 0
                tested += 1
                tight += len(outside - paid) == 2
    print("profiles with changes, tight fringe counts", tested, tight)


# A finite local scan with nonblank initialization. Edge e joins e-1 to e.
W = 9
TILES = 26
B = W * TILES
START = tuple((i % 3 == 0) for i in range(B))
TARGET = 48
DONORS = (22, 23)


def source(seed):
    # Five repeated bits drive one interior position per tile.
    return tuple((seed >> ((x // W) % 5)) & 1 if x % W == 4 else 1
                 for x in range(B))


def read(bits):
    tape = list(START[:len(bits)])
    log = []
    for x, bit in enumerate(bits):
        if x % W == 0:
            # Carry the new, unconsumed letter across two visits.
            log.append((x, x-1, x, x, bit, bit))
            log.append((x-1, x, x, x, bit, bit))
        tape[x] ^= bit
        log.append((x, x+1, x, x+1, bit, bits[x+1] if x+1 < len(bits) else None))
    return tape, log


def after(tape, u):
    # From marker landing B, take an excursion on the right, then go
    # left. Do local bounces for selected positions, reading only at
    # departure. Layout tags (offset, initial bit, ends) are fixed.
    moves = []
    for x in range(B, B + 19):
        moves.append((x, x+1, 'out', 'out' if x < B + 18 else 'left'))
    for x in range(B + 19, -1, -1):
        busy = x <= B and (x % W in (0, 1, 5, 8) or
                           (x % W == 4 and tape[x] != START[x]))
        loops = ((u-1)//2 + (x % W == 4)) if busy else 0
        state = 'left'
        for i in range(loops):
            moves.append((x, x-1, state, ('back', i)))
            state = ('resume', i)
            moves.append((x-1, x, ('back', i), state))
        moves.append((x, x-1, state, 'left'))
    return moves


def watch(tape, moves, u, end=None):
    changed = {x for x in range(B) if tape[x] != START[x]}
    hits = Counter()
    paid = set()
    for i, (x, y, q, r) in enumerate(moves, 1):
        if i > 1:
            assert moves[i-2][1] == x and moves[i-2][3] == q
        hits[max(x, y)] += 1
        for s in (x, y):
            if s in changed and min(hits[s], hits[s+1]) >= u:
                paid.add(s)
        if (end is None and len(paid) >= TARGET) or (end is not None and moves[i-1] == end):
            assert len(paid) <= TARGET+1 or end is not None
            return moves[:i], hits, paid
    raise AssertionError("observation endpoint missing")


def filtered(moves, region):
    return [m for m in moves if m[0] in region]


def crossings(moves, region):
    return [m for m in moves if (m[0] in region) != (m[1] in region)]


def check_replays():
    count = different_times = below = above = 0
    for u in (3, 5, 7):
        library = {}
        for seed in range(32):
            y = source(seed)
            tape, log = read(y)
            assert len(log) == B + 2*TILES and log[-1][1] == B
            moves, hits, paid = watch(tape, after(tape, u), u)
            library[seed] = y, tape, log, moves, hits, paid
        for seed in range(32):
            y, tape, log, moves, hits, paid = library[seed]
            changed = {x for x in range(B) if tape[x] != START[x]}
            for alter in product((0, 1), repeat=2):
                z = list(y)
                substituted = set()
                spoiled = set()
                replacements = []
                for tile, bit in zip(DONORS, alter):
                    lo = W*tile
                    sites = set(range(lo, lo+W))
                    other = seed ^ (bit << (tile % 5))
                    patch, arr, seen, walk, freq, _ = library[other]
                    # The tapes agree exactly on exterior sites. Only the
                    # record of visits to the cropped interior is sent.
                    sub, ext, _ = crop(lo, W, hits, u, changed)
                    new = {x for x in sites if arr[x] != START[x]}
                    sub2, ext2, _ = crop(lo, W, freq, u, new)
                    assert sub == sub2 == set(range(lo+2, lo+7))
                    assert ext == ext2
                    assert crossings(log, sites) == crossings(seen, sites)
                    assert crossings(moves, sub) == crossings(walk, sub)
                    assert sum(m[1] in sub for m in crossings(walk, sub)) <= 1 + 2*u
                    z[lo:lo+W] = patch[lo:lo+W]
                    substituted.update(sub)
                    spoiled.update(range(lo-1, lo+W+1))
                    replacements.append((sub, walk))
                arrival, hybrid_log = read(z)
                assert len(hybrid_log) == len(log)
                new_moves = after(arrival, u)
                # The reference can stop mid-bounce. Locate the exact
                # transition by both states and both sites.
                end = moves[-1]
                assert new_moves.count(end) == 1
                prefix = new_moves[:new_moves.index(end)+1]
                _, counts, now_paid = watch(arrival, prefix, u, end=end)
                assert [m for m in moves if m[0] not in substituted] == [
                    m for m in prefix if m[0] not in substituted]
                for sub, walk in replacements:
                    assert filtered(prefix, sub) == filtered(walk, sub)
                good = paid - spoiled
                assert len(good) >= TARGET // 2 and good <= now_paid
                for s in good:
                    assert tape[s] == arrival[s] != START[s]
                    assert min(counts[s], counts[s+1]) >= u
                    assert filtered(prefix, {s}) == filtered(moves, {s})
                assert sum(m[0] in good for m in prefix) >= u * len(good)
                count += 1
                different_times += len(prefix) != len(moves)
                below += len(now_paid) < TARGET
                above += len(now_paid) > TARGET
    assert below and above and different_times
    print("replays, duration changes, below target, above target",
          count, different_times, below, above)


def exposed_letter():
    # Stop in a hold immediately after crossing from the second tile
    # back to the first. The current letter is the first of tile two.
    base = (0,) * (W + 4)
    _, log = read(base)
    cap = W + 3
    assert log[cap-1][2:4] == (W, W)
    same = seen = 0
    for tail in product((0, 1), repeat=4):
        _, candidate = read(base[:W] + tail)
        assert len(log) == len(candidate)
        same += log[:cap] == candidate[:cap]
        seen += log[:cap] != candidate[:cap]
        assert (log[:cap] == candidate[:cap]) == (tail[0] == 0)
        assert candidate[-1][3:] == (len(base), tail[-1], None)
    print("held-letter matches and failures", same, seen)


def ceildiv(x, y):
    return (x + y - 1) // y


def check_bounds():
    # Exact floors for mu=1/den and n/den=exponent+1/2.
    trials = light = 0
    for den, exponent in product((10, 32, 96), (1023, 1024, 1025)):
        n = den * exponent + den // 2
        length = 1 << (n-1)
        S = isqrt(1 << (2*exponent + 1))
        Z = S * (S-1).bit_length()
        Q = 1 << ((Z.bit_length()-1)//2 - 8)
        t = isqrt((Q*Q)//n)
        H = Q * (Q//t)
        assert Q*Q//2 <= t*H <= Q*Q and n*t <= 2*H
        assert (Q*Q << 16) <= Z < (Q*Q << 18)
        count = ceildiv(32*Z, H)
        assert count * H <= 33 * Z
        assert 2*H * (1 + 4*t) * count < length
        for i in (1, 2, 11, n//2, n):
            j = 64 * i
            assert j**13 <= t
            R = length * t // j**12
            D = length * H // j**10
            assert D >= R
            u = ceildiv(H, j**4)
            loads = (0, 1, length-1, length, length+1,
                     (1 << (isqrt(n).bit_length()-1))*length,
                     (1 << (isqrt(n).bit_length()-1))*length+1,
                     R-1, R)
            for read_moves in loads:
                # Pinned schedule.
                a = 1 + read_moves//length
                tile = j**4 * a * H
                copies = j**7 * a
                ell = (2*a-1).bit_length()
                r = ceildiv(length, j**14 * a * ell)
                assert copies*j**5 <= 2*t
                assert copies * H * j**5 <= 2 * Q*Q
                assert (count*(tile+2) < r and count*(tile+1)*tile < D)
                assert copies * n * read_moves * j**9 <= 2 * length * tile
                assert copies * D * j**7 <= length * tile
                assert copies * r * j**7 * ell <= 2 * length
                # Independent proof. Round up to a power of two, and pay
                # for sites only when that power is at most sqrt(n).
                units = max(1, ceildiv(read_moves, length))
                a = 1 << (units - 1).bit_length()
                tile = j**4 * a * H
                copies = j**7 * a
                assert copies * j**5 <= 2*t
                assert copies * n * R * j**9 <= 2 * length * tile
                assert read_moves * j**4 * H <= length * tile
                if a*a <= n:
                    group = j**14 * a**3
                    r = ceildiv(length, j**14 * a**2)
                    assert ceildiv(a * length, group) == r
                    assert group < tile and count*(tile+2) < r
                    assert 2 * j**18 * r * u >= length * t
                    assert copies * r * j**7 * a <= 2*length
                    light += 1
                trials += 1
    print("paired schedule checks and light cases", trials, light)


if __name__ == "__main__":
    all_profiles()
    exposed_letter()
    check_replays()
    check_bounds()
