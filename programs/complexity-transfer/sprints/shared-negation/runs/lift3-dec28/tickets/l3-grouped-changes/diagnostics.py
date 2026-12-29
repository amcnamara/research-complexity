"""Finite controls on fixed tables and permutations. Python 3, no packages."""
from itertools import permutations, product

ZERO, ONE, BOTH = frozenset([0]), frozenset([1]), frozenset([0, 1])
SIGNS = ZERO, ONE
MISSING = frozenset()


def bit(x, j):
    return (x >> j) & 1


def parity(x):
    return x.bit_count() % 2


def common_path():
    # All 3 by 3 bit patterns as nine tag choices, one per matrix entry.
    # x and Gx refer only to the three-bit factors of the small example.
    good = 0
    losses = {p: 0 for p in permutations(range(3))}
    moments = 0
    for rows in product(range(8), repeat=3):
        output = [sum(parity(row & x) << i for i, row in enumerate(rows))
                  for x in range(8)]
        for x in range(8):
            tags = sum(bit(x, j) << (3*i+j) for i, j in product(range(3), repeat=2))
            selected = sum(row << (3*i) for i, row in enumerate(rows))
            assert output[x] == sum(parity(tags & selected & (7 << (3*i))) << i
                                    for i in range(3))
        z = output.count(0)
        trunc = 21 - 21*(z-1) + 7*(z-1)*(z-2) - (z-1)*(z-2)*(z-4)
        assert trunc == -(z-2)*(z-4)*(z-8) <= 21*int(z == 1)
        moments += trunc
        if z != 1:
            continue
        good += 1
        for order in losses:
            mask = 0
            first_loss = None
            for i in order:
                mask |= 1 << i
                seen = {((x & ~mask) | (y & mask)) for x, y in enumerate(output)}
                if len(seen) < 8 and first_loss is None:
                    first_loss = mask
            assert mask == 7 and len(seen) == 8
            losses[order] += first_loss is not None
    assert 4*moments >= 21*512 and good == 168 and len(set(losses.values())) == 1
    print("tag graphs", 512, "invertible", good, "losses per path", sorted(losses.values()))


# A toy 15-position linear code. For nonzero t, each pair i,j with i xor j=t
# and i,j nonzero predicts the bit of t by summing the bits at i and j.
indices = range(1, 16)
symbols = range(16)
pairs = {t: [(i, i ^ t) for i in indices if i < (i ^ t)] for t in indices}
assert all(len(pairs[t]) == 7 for t in indices)


def read(flags):
    return {t: frozenset(v for v in (0, 1)
                         if sum(any((w ^ v) in flags[j] for w in flags[i])
                                for i, j in pairs[t]) >= 4)
            for t in (1, 2, 4, 8)}


def entry(row, x, i):
    return parity(i & sum(parity(x & ((row >> (4*h)) & 15)) << h for h in range(4)))


def array():
    samples = exact = suppressed = 0
    for seed in range(64):
        row = (0x8599 * seed + 0xF09A) & 65535
        for mode in ("exact", "holes"):
            flags = {}
            # Three entire centers can be bad. Among the rest the identities of
            # the three damaged fine positions vary from center to center.
            for x in indices:
                line = {}
                for i in indices:
                    v = entry(row, x, i)
                    if (x-seed) % 15 < 3 or (i-2*x-seed) % 15 < 3:
                        z = (SIGNS[1-v], BOTH, MISSING)[(i+x+seed) % 3]
                    elif mode == "holes" and (i+3*x+seed) % 6 == 1:
                        z = MISSING
                    else:
                        z = SIGNS[v]
                    line[i] = z
                flags[x] = read(line)
            for h in range(4):
                rec = read({x: flags[x][1 << h] for x in indices})
                for j in range(4):
                    z, right = rec[1 << j], SIGNS[bit(row, 4*h+j)]
                    assert z <= right
                    samples += 1
                    if mode == "exact":
                        assert z == right
                        exact += 1
                    suppressed += not z
    # Three whole lost centers together with three errors per other line can
    # hit a *single* fine position in every center. Flipping just that fine
    # position across all centers gives the opposite center-axis message for
    # it if the center axis is read first and trusted without fine correction.
    false_message = {x: SIGNS[parity(x & 1)] for x in indices}
    assert read(false_message)[1] == ONE
    assert all(read({i: false_message[x] if i == 1 else ZERO for i in indices})[1] == ZERO
               for x in indices)
    print("two-axis flags", samples, "exact required", exact, "silent", suppressed)


def rejoin():
    # Each lane permutes the same small set of pairs differently, and the
    # permutation changes again at each link. Test the need to transport
    # positions to the receiver's pair before decoding the next literal.
    def label(link, lane, y):
        return (y + lane + link*(2*lane+1)) % 16

    def frame(link, y):
        return sum(parity(y & ((link+2*j+1) % 16)) << j for j in range(4))

    entries = {(i, label(0, i, y), t): parity(i & frame(t, y))
               for i in indices for y in symbols for t in range(6)}
    checked = wrong = erasures = 0
    for t in range(6):
        later = {}
        for dest in indices:
            for y in symbols:
                l = label(t, dest, y)
                flags = {}
                naive = {}
                for src in indices:
                    actual = label(t, src, y)
                    flags[src] = SIGNS[entries[src, actual, t]]
                    naive[src] = SIGNS[entries[src, l, t]]
                    if (src+dest+t) % 15 < 3:
                        flags[src] = (BOTH, MISSING, SIGNS[1-entries[src, actual, t]])[
                            (src+dest+t) % 15]
                        erasures += 1
                target = {1 << j: SIGNS[bit(frame(t, y), j)] for j in range(4)}
                assert read(flags) == target
                wrong += read(naive) != target
                checked += 1
                for u in range(t+1, 6):
                    later[dest, label(t+1, dest, y), u] = entries[dest, l, u]
        entries = later
    assert wrong > 0
    print("frame rows", checked, "damaged positions", erasures, "naive mismatches", wrong)


if __name__ == "__main__":
    common_path()
    array()
    rejoin()
