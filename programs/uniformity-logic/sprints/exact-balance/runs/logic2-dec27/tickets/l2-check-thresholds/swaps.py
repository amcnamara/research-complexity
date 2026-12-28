"""Independent slot and cancellation tests. Only finite Boolean populations."""
from collections import Counter
from fractions import Fraction
from itertools import product


def field(s):
    # Nonzero powers of X check both small polynomial bases directly.
    modulus = {5: 0b100101, 7: 0b10000011}[s]
    size = 1 << s
    powers = []
    x = 1
    for _ in range(size - 1):
        powers.append(x)
        x <<= 1
        if x >= size:
            x ^= modulus
    assert x == 1 and sorted(powers) == list(range(1, size))
    log = {x: i for i, x in enumerate(powers)}
    return [[powers[(log[a] + log[b]) % (size - 1)] if a and b else 0
             for b in range(size)] for a in range(size)]


def sampler(m):
    s = 2 + (m - 1).bit_length()
    size = 1 << s
    mul = field(s)
    shifts = []
    for a in range(size):
        pw = [1]
        for _ in range(1, m):
            pw.append(mul[a][pw[-1]])
        shifts.append([sum(((x & c).bit_count() & 1) << i
                           for i, x in enumerate(pw)) for c in range(size)])

    def offsets(seed):
        a, b, c, e = [(seed >> (s * j)) % size for j in range(4)]
        return tuple(shifts[a ^ mul[u][b]][c ^ mul[u][e]] for u in range(4))
    return offsets


def opposite(inner):
    # Quotient by a common translation, then restore all 32 base positions.
    # A tuple retains repeated occurrences throughout.
    shapes = Counter()
    for seed in range(1 << 20):
        a, b, c, d = inner(seed)
        shapes[tuple(sorted((a ^ b, a ^ c, a ^ d)))] += 1
    hist = Counter()
    for (b, c, d), k in shapes.items():
        for z in range(32):
            hist[tuple(sorted((z, z ^ b, z ^ c, z ^ d)))] += k
    total = 1 << 25
    assert sum(hist.values()) == total
    repeat = sum(k for row, k in hist.items() if len(set(row)) < 4)
    assert 0 < repeat < total
    least, pairs, cancelled = total, 0, []
    for d in range(1, 32):
        singles = factorial = equal = 0
        changes = []
        for row, k in hist.items():
            a, b = row.count(0), row.count(d)
            j = a + b
            singles += k * (j == 1)
            equal += k * (a == b > 0)
            factorial += k * j * (j - 1)
            if a != b:
                changes.append((row, b - a, k))
        assert 0 < equal and 16 * singles >= total and 8 * factorial <= total
        cancelled.append(equal)
        for mask in range(1, 32):
            if (mask & d).bit_count() % 2 == 0:
                continue
            x = [int((mask & v).bit_count() % 2 == 0) for v in range(32)]
            assert sum(x) == 16 and x[0] == 1 and x[d] == 0
            hits = [0] * 4
            for (r, s, t, u), delta, k in changes:
                p = x[r] + x[s] + x[t] + x[u]
                q = p + delta
                for i in range(min(p, q), max(p, q)):
                    hits[i] += k
            assert 640 * max(hits) >= total
            least = min(least, max(hits))
            pairs += 1
    assert pairs == 31 * 16
    print("rows, repeats, pairs, cancellations range, least best distance",
          total, repeat, pairs, min(cancelled), max(cancelled), Fraction(least, total))


def slots(inner):
    outer = sampler(25)
    # Inner suffix at bits 5..24, outer at 25..52. Test single bits,
    # complements, and every pair of repeated four-bit patterns.
    seeds = {1 << i for i in range(48)}
    seeds |= {((1 << 48) - 1) ^ j for j in seeds}
    seeds |= {a * 0x11111 + ((b * 0x1111111) << 20) for a, b in product(range(16), repeat=2)}
    repeated = 0
    for seed in sorted(seeds):
        outputs = []
        for z in range(32):
            intermediate = [((seed << 5) | z) % (1 << 25) ^ h for h in outer(seed >> 20)]
            row = [(y % 32) ^ g for y in intermediate for g in inner(y >> 5)]
            outputs.append(row)
            repeated += len(set(row)) < 16
        assert all(sorted(column) == list(range(32)) for column in zip(*outputs))
    assert repeated > 0
    print("suffixes, slot permutations, repeated rows", len(seeds), len(seeds) * 16, repeated)


def ties():
    # For each received octet, try both truth bits, clean or tainted.
    cases = 0
    for raw in range(256):
        vote = int(raw.bit_count() > 4)
        for x, y, a, b in product(range(2), repeat=4):
            cost = [0 if dirty else sum(((raw >> i) & 1) != bit for i in range(8))
                    for bit, dirty in [(x, a), (y, b)]]
            assert 4 * (vote != x) <= 4 * a + cost[0]
            assert 8 * (x != y) <= 8 * (a + b) + sum(cost)
            cases += 1
    print("two-truth row cases", cases)


if __name__ == "__main__":
    base = sampler(5)
    opposite(base)
    slots(base)
    ties()
