"""Small independent challenges to separation, clipping and visit replay."""

from functools import cache
from itertools import combinations, product
from math import prod


def fresh_read(word, tracks, packet):
    """Consume new letters only on rightward steps. Tags are independent of data."""
    assert len(word) % (packet * tracks) == 0
    length = len(word) // tracks
    strip = [[None] * tracks for _ in range(length)]
    head = -length
    moves = 0
    while head < 0:  # lead-in
        head += 1
        moves += 1
    cursor = 0
    for start in range(0, length, packet):
        for t in range(tracks):
            if t:
                while head > start:
                    head -= 1
                    moves += 1
            for j in range(packet):
                assert head == start + j and strip[head][t] is None
                strip[head][t] = word[cursor]
                cursor += 1
                head += 1
                moves += 1
    assert cursor == len(word) and head == length and moves == 2 * len(word)
    return strip


def send(region, bits, trace):
    """Sweeps. None labels an ordinary move, including the rightward scan."""
    for b in bits:
        trace.extend([None] * (len(region) - 1))
        for edge in reversed(region[:-1]):
            trace.append((edge, b))


def observe(trace, cells, stop):
    records = [''] * (cells - 1)
    for step in trace[:stop]:
        if step is not None:
            edge, bit = step
            records[edge] += bit
    return records


def pass_test(x, y, width):
    # Existence of a hitting subset is equivalent to the entire equality set hitting.
    assert len(x) == len(y)
    gap = 0
    for a, b in zip(x, y):
        gap = 0 if a == b else gap + 1
        if gap >= width:
            return False
    return True


def rows(value):
    return [[value >> (4 * u + v) & 1 for v in range(4)] for u in range(4)]


@cache
def reports(value, index):
    # Four slabs by four columns outside a fixed calibration sample, at one
    # argument. Each reader uses a new one-bit direction and all older energies.
    directions = (1, 2, 3)
    data = rows(value)
    tracks = 1 << index
    strip = fresh_read([b for row in data for b in row], tracks, 4)
    cells = len(strip)
    trace = []
    old = ''
    for delta in directions[:index]:
        energy = sum((c[u] + c[u ^ delta]) ** 2 for c in strip
                     for u in range(tracks) if u < (u ^ delta))
        old += format(energy, '06b')
    send(range(cells), old, trace)

    # Each physical block holds at least two slabs. The toy Toeplitz check
    # is a single parity row, so a changed slab needs more than one edit.
    delta = directions[index]
    for start in range(0, cells, min(8, cells)):
        region = range(start, min(start + 8, cells))
        message = ''
        for t in range(tracks):
            for s in range(region.start, region.stop, 4):
                row = [strip[s + v][t] for v in range(4)]
                message += str(sum(row) % 2)
                for v in range(4):
                    if v < (v ^ delta):
                        message += format(row[v] + row[v ^ delta], '02b')
        send(region, message, trace)
        if region.stop != cells:
            trace.extend([None] * len(region))
    stop = len(trace)
    full = observe(trace, cells, stop)
    early = observe(trace, cells, stop // 2)
    return full, early


def separation():
    attempts = early = wide = singles = 0
    masks = [sum(1 << j for j in js)
             for d in range(1, 4) for js in combinations(range(16), d)]
    for seed in range(16):
        y = sum(((seed >> (u ^ v)) & 1) << (4 * u + v)
                for u in range(4) for v in range(4))
        own = [0] * 3
        for diff in masks:
            z = y ^ diff
            full = []
            for i in range(3):
                left, _ = reports(y, i)
                right, _ = reports(z, i)
                passed = pass_test(left, right, 3)
                full.append(passed)
                own[i] += passed
            assert sum(full) <= 1
            singles += sum(full)
            attempts += 1
            # Weaken only the first observation. Neither experiment is part
            # of the large-length claim where the full signals fit.
            if full[1] or full[2]:
                a, cut_a = reports(y, 0)
                b, cut_b = reports(z, 0)
                early += pass_test(cut_a, cut_b, 3)
                wide += pass_test(a, b, 9)
        if seed == 1:
            assert all(own)
            print("individual counts on the identity array", own)
    assert early > 0 and wide > 0
    print("pairs, single passes, double passes after clipping or wider gaps",
          attempts, singles, early, wide)
    reports.cache_clear()


def walked(tiles):
    # Four adjacent three-cell tiles. During a left sweep take one extra
    # bounce in each odd-leading tile. During the right sweep do so in
    # each even-leading tile. The joint move cost per tile stays fixed.
    moves = []
    head = 3 * len(tiles)

    def step(direction, label=None):
        nonlocal head
        if label is not None:
            assert direction == -1 and head % 3 == 0
        moves.append(None if label is None else (head - 1, str(label)))
        head += direction

    step(-1)
    for i in reversed(range(len(tiles))):
        v = tiles[i]
        assert head == 3 * i + 2
        if v & 1:
            step(-1)
            step(1)
        step(-1)
        step(-1)
        step(-1, v.bit_count() % 2 if i else None)
    assert head == -1
    step(1)
    for i, v in enumerate(tiles):
        assert head == 3 * i
        if not v & 1:
            step(1)
            step(-1)
        step(1)
        step(1)
        step(1)
    assert head == 3 * len(tiles) and len(moves) == 8 * len(tiles) + 2
    return moves


def replay():
    words = short_changes = multiple = 0
    for seed in range(8):
        # The four local patterns share the same three seed bits.
        def plant(i, s):
            return s ^ (3 * i % 8)
        base = tuple(plant(i, seed) for i in range(4))
        choices = []
        for i, v in enumerate(base):
            choices.append({plant(i, s) for s in range(8)
                            if (plant(i, s).bit_count() - v.bit_count()) % 2 == 0})
        ref = walked(base)
        seen = set()
        for candidate in product(*choices):
            hybrid = walked(candidate)
            assert len(hybrid) == len(ref)
            assert observe(hybrid, 12, len(ref)) == observe(ref, 12, len(ref))
            if any(observe(hybrid, 12, j) != observe(ref, 12, j)
                   for j in range(len(ref))):
                short_changes += 1
            seen.add(candidate)
            multiple += sum(x != y for x, y in zip(candidate, base)) > 1
        assert len(seen) == 4**4
        words += len(seen)
    assert short_changes > 0
    print("products, multi-tile changes, differing shorter observations",
          words, multiple, short_changes)


def mismatch():
    # At this shorter stop the second run owes two extra moves in the
    # rightmost tile. The eventual crossing labels do not expose that delay.
    a = walked([0, 0, 0, 0])
    b = walked([0, 0, 0, 3])
    p = 1 + 3 * 3
    assert observe(a, 12, p) != observe(b, 12, p)
    assert observe(a, 12, p) == observe(b, 12, p + 2)
    assert observe(a, 12, len(a)) == observe(b, 12, len(b))


def tile_bounds():
    # Test the pool argument using integer arithmetic. The samples stress
    # roundings and large fixed track counts, not the enabling schedule.
    from math import isqrt
    cases = 0
    for mu_den, exponent, tracks in product(
            (10, 80), (1023, 1024, 1025, 2047, 2048), (1, 16, 1 << 20)):
        n = mu_den * exponent + mu_den // 2
        B = 1 << (n - 1)
        S = isqrt(1 << (2 * exponent + 1))
        Z = S * (S - 1).bit_length()
        Q = 1 << (((Z.bit_length() - 1) // 2) - 8)
        D = Q * Q
        assert (D << 16) <= Z < (D << 18)
        degree = 4 * mu_den
        R = 1 + max(degree, tracks)
        W = D // R**8
        M = W * tracks
        P = B * Z // ((1 << 21) * R**20)
        assert 4 * P * R**12 <= B * W
        chunks = M // Q
        loss = 2 * tracks * Q + degree * chunks * (chunks - 1) // 2
        assert 4 * loss <= M <= Z
        packets = B // (tracks * D)
        eligible = B // M - 2 * packets - 4
        headers = 64 * n * (B // M + 1)
        bits = headers + 16 * R * (1 + P // W)
        needed = (32 * Z + M - 1) // M
        assert eligible - 8 * bits // M >= needed
        assert 32 * Z <= needed * M <= 33 * Z
        cases += 1
    print("rounded tile and catalogue margins", cases)


def valuation(z, prime):
    result = 0
    while z % prime == 0:
        z //= prime
        result += 1
    return result


def progressions():
    primes = (2, 3, 5, 7, 11)
    count = 0
    for levels in product((2, 3, 6, 27), repeat=5):
        initial = 2 * prod(p ** (v - 2) for p, v in zip(primes, levels))
        for b in (1, 2, 3, 100, 2310):
            n = initial * (1 + b * prod(primes))
            assert tuple(2 + valuation(n // 2, p) for p in primes) == levels
            count += 1
    print("five simultaneous valuations", count)


if __name__ == "__main__":
    separation()
    replay()
    mismatch()
    tile_bounds()
    progressions()
