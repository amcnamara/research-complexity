"""Finite controls for the source arithmetic and the fixed-wire counterexample."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def small_counts():
    """Check the easy initial segments in descending row order, using only AND/OR."""
    for n in range(1, 10):
        N = 1 << n
        # P_i is exactly the test address >= N-i.
        for threshold in range(1, N):
            last = (threshold & -threshold).bit_length() - 1
            for address in range(N):
                value = (address >> last) & 1
                for bit in range(last + 1, n):
                    x = (address >> bit) & 1
                    value = value & x if (threshold >> bit) & 1 else value | x
                assert value == (address >= threshold)
    n, s = 32, 1024
    B = (s + 1) * (2 * (n + s).bit_length() + 3)
    W = 1 + s + n + s + s * (3 + 2 * (n + s))
    bound = (422 * (1 << n) - 437 * B + 209) // 210 - 1
    assert (B, W, bound) == (25625, 2167841, 8630785718)
    assert (1 << (14 * 72 - 26 * 35)) < 7**35
    for k in (2, 3, 6):
        for n in (128, 256, 512, 1024):
            s = n**k
            w = (n ** (k - 1)).bit_length() - 1
            h = (n + w - 1) // w
            t = (s - 4 * h * (1 << w)) // h
            assert n**5 <= s**3 and s <= (1 << ((n + 1) // 2))
            assert 4 <= t < (1 << n)
            assert 4 * h * (1 << w) + t * h <= s
            assert 1 + n + 5*s + 2*n*s + 2*s*s == 1 + s + n + s + s * (3 + 2*(n+s))
    print(f"n=32, s=1024: B={B}, W={W}, finite Artsemyeu bound={bound}")


def pairwise_or(indices, gate):
    level = list(indices)
    while len(level) > 1:
        level = [gate("|", level[i], level[i + 1]) for i in range(0, len(level) - 1, 2)] + (
            level[-1:] if len(level) % 2 else []
        )
    return level[0]


def front(N, t, r):
    """Generate gate indices for the block mask, with outside inputs bypassing it."""
    M = r * t
    assert r >= 2 and t >= 1 and M < N
    gates = []

    def gate(op, a, b):
        j = N + len(gates)
        assert a < j and b < j
        gates.append((op, a, b))
        return j

    active = [pairwise_or(range(i, i + t), gate) for i in range(0, M, t)]
    outside = pairwise_or(range(M, N), gate)
    collisions = []
    while len(active) > 1:
        next_level = []
        for i in range(0, len(active) - 1, 2):
            a, b = active[i:i + 2]
            collisions.append(gate("&", a, b))
            if len(active) > 2:  # No OR for the root.
                next_level.append(gate("|", a, b))
        if len(active) % 2:
            next_level.append(active[-1])
        active = next_level
    flag = gate("|", outside, pairwise_or(collisions, gate))
    outputs = [gate("&", i, flag) for i in range(M)] + list(range(M, N))
    assert len(gates) == N + M + 2*r - 5
    return gates, outputs


def traces(N, t, r):
    """All raw and gate wires. Each bit position is a different input."""
    M = r * t
    gates, outputs = front(N, t, r)
    inputs = range(1 << N)
    wires = [sum(((x >> i) & 1) << x for x in inputs) for i in range(N)]
    for op, a, b in gates:
        wires.append((wires[a] & wires[b]) if op == "&" else (wires[a] | wires[b]))
    for x in inputs:
        y = sum(((wires[j] >> x) & 1) << i for i, j in enumerate(outputs))
        active_count = sum(bool((x >> i) & ((1 << t) - 1)) for i in range(0, M, t))
        assert y == (x if (x >> M or active_count >= 2) else 0)
        # Exact preservation for arbitrary tails accepting the ball.
        assert x == y or (x.bit_count() <= t and y == 0)
    return wires


def all_taps(N, t, r, D):
    """Independently enumerate a certificate cube for every subset of D taps."""
    wires = traces(N, t, r)
    pins = 1 + D // r
    assert pins < t
    stable_sets = []
    for block in range(r):
        for fixed in combinations(range(t), pins):
            ones = sum(1 << i for i in fixed)
            cube = sum(1 << (x << (block*t)) for x in range(1 << t) if x & ones == ones)
            assert cube.bit_count() == 1 << (t - pins)
            stable_sets.append(sum(1 << j for j, w in enumerate(wires) if w & cube in (0, cube)))
    count = 0
    for subset in combinations(range(len(wires)), D):
        mask = sum(1 << i for i in subset)
        assert any(s & mask == mask for s in stable_sets), subset
        count += 1
    assert count == comb(len(wires), D)
    print(f"N={N}, t={t}, r={r}, D={D}: {len(wires)-N} gates, {count} tap sets, dimension >= {t-pins}")


def laminar(N, t, D):
    """One active bit per bucket. Count all joint patterns on this sphere subset."""
    starts = [i*N//t for i in range(t + 1)]
    groups = [range(a, b) for a, b in zip(starts, starts[1:])]
    words = [sum(1 << i for i in p) for p in product(*groups)]
    # Include raw, all possible left prefixes of the OR chains, and a constant.
    # All sibling collision wires, masks and tail wires are constant on these words.
    checks = [1 << i for i in range(N)] + [0]
    for group in groups:
        checks += [sum(1 << i for i in group[:j]) for j in range(2, len(group))]
    for probes in combinations(checks, D):
        patterns = {tuple(bool(w & p) for p in probes) for w in words}
        assert len(patterns) * t**t <= (D+t)**t
    print(f"{len(words)} one-per-bucket words: {comb(len(checks), D)} laminar tap sets")


def parity_tests():
    """Pad the last block with ignored bits. Count the offsets with multiplicity."""
    counts = [0, 0, 0]
    for n in range(1, 9):
        N = 1 << n
        for s in range(1, 4*n+1):
            w = (s+3)//4
            h = (n+w-1)//w
            q = 1 << (w-1)
            base = [(i << b) & (N-1) for b in range(0, n, w) for i in range(2*q)]
            assert len(base) == 2*h*q
            assert max(1+4*max(0, a.bit_count()-1) for a in base) <= s
            # A pair of distinct rows is indexed by its nonzero XOR difference.
            for z in range(1, N):
                separated = sum((a & z).bit_count() % 2 for a in base)
                assert separated >= q
                counts[1] += 1
            if n <= 4:
                all_rows = (1 << N)-1
                tables = [sum((((a & x).bit_count()+b) % 2) << x for x in range(N))
                          for a in base for b in (0, 1)]
                assert 0 in tables and all_rows in tables
                for group in range(1 << N):
                    if group.bit_count() < 2:
                        continue
                    assert sum(row & group == 0 for row in tables) <= 2*h*q-q
                    assert sum(row & group == group for row in tables) <= 2*h*q-q
                    counts[2] += 1
            if n == s:
                assert h <= 4
            counts[0] += 1
    print(f"{counts[0]} cutoff cases, {counts[1]} pair differences, {counts[2]} groups in each polarity")


def two_flips():
    """Direct bit-vector edge test on every center and nonadjacent pair."""
    total = 0
    for n in range(4, 8):
        N = 1 << n
        universe = (1 << N)-1
        lows = [sum(1 << x for x in range(N) if not x & (1 << i)) for i in range(n)]
        pairs = [(1 << x) | (1 << y) for x, y in combinations(range(N), 2)
                 if (x ^ y).bit_count() > 1]
        assert len(pairs) == comb(N, 2) - n*N//2
        for coeff in range(N):
            if coeff.bit_count() == 1:
                continue
            base = sum(((coeff & x).bit_count() % 2) << x for x in range(N))
            for center in [base, base ^ universe]:
                for changed in pairs:
                    table = center ^ changed
                    signs = []
                    for i, low in enumerate(lows):
                        # Align each edge's 1-end with its 0-end.
                        end = table >> (1 << i)
                        rises = low & ~table & end
                        falls = low & table & ~end
                        assert rises or falls  # essential
                        signs.append(bool(rises and falls))
                    assert any(signs)  # nonunate
                    total += 1
    print(f"{total} nonadjacent two-flip tests through address dimension 7")


def error_constants():
    """Exact rational checks, including the first claimed address dimension."""
    p, e = Fraction(1, 128), Fraction(1, 2**36)
    upper, rare = Fraction(5, 512), Fraction(13, 4096)
    assert p + e * 2 * 8192**2 == upper
    assert (upper+rare)/(1-2*upper) == Fraction(53, 4016) < Fraction(1, 64)
    gain = Fraction(1, 672) - Fraction(25, 12*8192) - Fraction(1, 64*84)
    assert gain == Fraction(103, 98304) and gain - Fraction(1, 2**48) > Fraction(1, 1000)
    for n in range(48, 257):
        N, d = 1 << n, n//4
        m = N//8192
        w = (n+3)//4
        assert (n+w-1)//w == 4
        assert N >= 2*8192+2*8192**2*n
        assert Fraction(d+1, 1 << d) <= rare
        sphere = comb(m, 2)-n*N//2
        assert 4*8192**2*sphere >= N*N
        assert p + e * Fraction(comb(N, 2), sphere) <= upper
    print("error constants exact for 48 through 256, asymptotic margin", gain - Fraction(1, 1000))


if __name__ == "__main__":
    small_counts()
    parity_tests()
    two_flips()
    error_constants()
    for settings in ((8, 3, 2, 2), (10, 3, 3, 3), (12, 5, 2, 4)):
        all_taps(*settings)
    laminar(13, 3, 4)
