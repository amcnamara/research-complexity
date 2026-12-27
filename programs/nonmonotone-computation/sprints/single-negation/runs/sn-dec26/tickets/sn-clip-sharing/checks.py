"""Finite tests of both-sign propagation and the lifted clips. Run with python3 -B."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Checks require assertions")


# A mask encodes the two presence bits in (5). The four values mean
# missing, zero, one, and contradictory. The formula uses binary gates.
def star(a, b):
    c0 = ((a & 1) & (b & 1)) | ((a >> 1) & (b >> 1))
    c1 = ((a & 1) & (b >> 1)) | ((a >> 1) & (b & 1))
    return c0 | (c1 << 1)


def cycle_checks(w):
    return tuple((i, (i + 1) % w, w + i) for i in range(w))


def cycle_code(x, w):
    bits = [(x >> i) & 1 for i in range(w)]
    return tuple(bits + [bits[i] ^ bits[(i + 1) % w] for i in range(w)])


def step(rails, checks):
    out = list(rails)
    for row in checks:
        prefix = [1]
        for i in row:
            prefix.append(star(prefix[-1], rails[i]))
        suffix = 1
        for j in reversed(range(len(row))):
            i = row[j]
            out[i] |= star(prefix[j], suffix)
            suffix = star(rails[i], suffix)
    return tuple(out)


def recover(rails, checks):
    for _ in range(len(rails)):
        new = step(rails, checks)
        if new == rails:  # further synchronous applications do nothing
            break
        rails = new
    return rails


def check_parities():
    for a, b, c in product(range(4), repeat=3):
        assert star(a, star(b, c)) == star(star(a, b), c)
        rails = {x ^ y for x, y in product(range(2), repeat=2)
                 if a & (1 << x) and b & (1 << y)}
        assert star(a, b) == sum(1 << x for x in rails)
    rows = cycle_checks(3)
    total = 0
    for rails in product(range(4), repeat=6):
        # Independent semantic check of one synchronous round.
        expected = list(rails)
        for row in rows:
            for i in row:
                j, k = [v for v in row if v != i]
                expected[i] |= star(rails[j], rails[k])
        assert tuple(expected) == step(rails, rows)
        if rails.count(0) <= 2:
            assert all(recover(rails, rows))
            total += 1
    for x in range(8):
        target = tuple(1 << b for b in cycle_code(x, 3))
        for mask in range(64):
            part = tuple(y if mask & (1 << i) else 0 for i, y in enumerate(target))
            got = recover(part, rows)
            assert all(a == 0 or a == b for a, b in zip(got, target))
            if mask.bit_count() >= 4:
                assert got == target
    print("one-round inputs", 4**6, "completion cases", total, "truthful subsets", 8*64)


# A concrete smaller instance. n=2, d=2, w=8, k=16. Each cyclic window
# appears at two cells. The toy alphabet has 7 bits and tolerates two
# missing positions. These constants replace (1) just for this test.
W = 8
K = 2*W
ROWS = cycle_checks(W)
LISTS = tuple(tuple((i//2 + j) % K for j in range(7)) for i in range(2*K))
EMPTY = (0,) * (2*K)
PAIRS = ((0, 1), (1, 2))


@lru_cache(None)
def letters(message):
    c = cycle_code(message, W)
    return tuple(1 << sum(c[v] << j for j, v in enumerate(line)) for line in LISTS)


def project(x, message):
    return tuple(mask if x & (1 << (i // K)) else 0
                 for i, mask in enumerate(letters(message)))


@lru_cache(8192)
def decode(block):
    init = [0]*K
    for cell, line in zip(block, LISTS):
        while cell:
            j = (cell & -cell).bit_length()-1
            cell &= cell-1
            for h, pos in enumerate(line):
                init[pos] |= 1 << ((j >> h) & 1)
    rec = recover(tuple(init), ROWS)
    assert all(rec)
    return rec[:W]


def check_lists():
    max_avoiding = 0
    for missing in combinations(range(K), 3):
        count = sum(set(missing).isdisjoint(line) for line in LISTS)
        max_avoiding = max(max_avoiding, count)
        assert count < K
    for i in (1, 2):
        for missing in combinations(range(K), i):
            assert any(len(set(row).intersection(missing)) == 1 for row in ROWS)
    for x, msg in product((1, 2, 3), range(256)):
        rec = decode(project(x, msg))
        assert rec == tuple(1 << ((msg >> j) & 1) for j in range(W))
    print("max cells missing a fixed triple", max_avoiding, "occupied threshold", K)


def true_rail(rails, minterms):
    # Positive DNF for each of the four increasing nonconstant bits.
    return any(all(rails[i] & 2 for i in range(2) if term & (1 << i))
               for term in minterms)


def bit(x, minterms):
    return any((x & t) == t for t in minterms)


@lru_cache(16384)
def summary(block):
    filled = [sum(bool(b) for b in block[i*K:i*K+K]) for i in range(2)]
    a = int(filled[0] == K) | (2 * (filled[1] == K))
    d = int(filled[0] > 0) | (2 * (filled[1] > 0))
    mass = sum(b.bit_count() for b in block)
    return a, d, sum(filled), mass


def lifted(blocks, minterms, p, stats):
    a, d, occupied, mass = zip(*(summary(b) for b in blocks))
    high = sum(mass) >= K*p
    old = any(bit(x, minterms) for x in a)
    low = high or any(bit(x, minterms) or x.bit_count() >= p for x in a)
    override = (sum(occupied) != sum(mass) or bool(d[0] and d[2])
                or any(bit(x, minterms) and x.bit_count() >= p for x in d))
    early = override
    for port, (i, j) in enumerate(PAIRS):
        if min(occupied[i], occupied[j]) < K:
            continue
        stats["enabled"] += 1
        left, right = decode(blocks[i]), decode(blocks[j])
        result = [star(left[t], right[t]) for t in range(4*port, 4*port+4)]
        assert all(result)
        if 3 in result:
            stats["contradictory"] += 1
        for x, pair in ((d[i], result[:2]), (d[j], result[2:])):
            override |= true_rail(pair, minterms)
            override |= any((x & (1 << b)) and (pair[b] & 1) for b in range(2))
    if high and old and not early:
        stats["forced"] += 1
        assert override
    upper = high and override
    target = old or upper
    assert low == (target or high)
    assert upper == (target and high)
    assert target == (upper or (low and not high))
    stats["raw"] += 1
    return target


def test_cube():
    rng = Random(307)
    stats = Counter()
    for mins, p in product(((1,), (2,), (1, 2), (3,)), (1, 2)):
        for i, x, msg in product(range(3), range(4), range(256)):
            blocks = [EMPTY]*3
            blocks[i] = project(x, msg)
            assert lifted(blocks, mins, p, stats) == bit(x, mins)
        # Give the active types honest messages with arbitrarily chosen
        # ports. These need not describe the data actually present.
        for i, j in PAIRS:
            port = PAIRS.index((i, j))
            for x, y, pair in product((1, 2, 3), (1, 2, 3), range(16)):
                blocks = [EMPTY]*3
                blocks[i] = project(x, 0)
                blocks[j] = project(y, pair << (4*port))
                lifted(blocks, mins, p, stats)
        for _ in range(120):
            def random_block():
                cells = set(rng.sample(range(2*K), rng.randrange(2*K+1)))
                return tuple(1 << rng.randrange(128) if i in cells else 0
                             for i in range(2*K))

            def single_position():
                part = tuple(1 << rng.randrange(128) for _ in range(K))
                return part + (0,)*K

            b, c = random_block(), random_block()
            lifted((b, c, random_block()), mins, p, stats)
            lifted((b, c, EMPTY), mins, p, stats)
            lifted((single_position(), single_position(), EMPTY), mins, p, stats)
            lifted(((3,) + b[1:], c, EMPTY), mins, p, stats)
    assert stats["forced"] and 0 < stats["contradictory"] < stats["enabled"]
    print("lift checks", dict(stats))


def test_joint():
    # Independent old rejections of AND. Endpoints share the middle vertex.
    stats = Counter()
    first, last, both = Counter(), Counter(), Counter()
    for x, y, z in product((1, 2), repeat=3):
        mixed = Counter()
        for r, s in product(range(16), repeat=2):
            u = r ^ (x | (y << 2))
            v = s ^ (y | (z << 2))
            a = project(x, r)
            b = project(y, u | (s << 4))
            c = project(z, v << 4)
            assert not lifted((a, b, EMPTY), (3,), 1, stats)
            assert not lifted((EMPTY, b, c), (3,), 1, stats)
            mixed[u, s] += 1
            first[a] += 1
            last[c] += 1
            both[a, c] += 1
        assert len(mixed) == 256 and max(mixed.values()) == 1
    draws = sum(both.values())
    for a, c in product(first, last):
        assert both[a, c]*draws == first[a]*last[c]
    assert stats["enabled"] == 2*draws and not stats["contradictory"]
    print("joint draws", draws, "checked joins", stats["enabled"],
          "independent endpoint pairs", len(both))


if __name__ == "__main__":
    check_parities()
    check_lists()
    test_cube()
    test_joint()
