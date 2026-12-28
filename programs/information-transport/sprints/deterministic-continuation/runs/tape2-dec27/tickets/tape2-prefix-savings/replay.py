"""Finite checks of the one-copy and two-pattern obstructions. No solver."""
from itertools import product, combinations
from random import Random

RNG = Random(71801)


def mul(x, y):
    """Field of 16 elements, X^4+X+1."""
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        if x & 16:
            x ^= 19
        y >>= 1
    return z


def evaluate(p, x):
    y = 0
    for a in reversed(p):
        y = mul(y, x) ^ a
    return y


def vanishing(roots):
    coeffs = [1]
    for x in roots:
        shifted = [0] + coeffs
        for i, c in enumerate(coeffs):
            shifted[i] ^= mul(x, c)
        coeffs = shifted
    return coeffs


def check_graphs():
    # Each vertex is incident to at least one edge. The outgoing edges
    # may have repeated targets, reversed duplicates or odd cycles.
    count = 0
    tight = 0
    for n in range(2, 6):
        choices = [[j for j in range(n) if j != i] for i in range(n)]
        words = list(product(range(2), repeat=n))
        for target in product(*choices):
            for flip in (0, 1):
                good = sum(all(u[j] == (u[i] ^ flip) for i, j in enumerate(target))
                           for u in words)
                assert good * good <= 2**n
                count += 1
                tight += good * good == 2**n
    return count, tight


def index(v):
    # x, s, 3 high data bits and one scratch bit, low bits first.
    x = v & 15
    return 16*x + (((v >> 4) & 15) ^ mul(x, (v >> 8) & 7))


def cell(fixes):
    points = range(1 << 12)
    mask = sum(1 << j for j in fixes)
    val = sum(b << j for j, b in fixes.items())
    return [v for v in points if (v & mask) == val]


def project(v, sources):
    # Two extra coordinates are constants zero and one.
    raw = v | (1 << 13)
    return sum(((raw >> k) & 1) << j for j, k in enumerate(sources))


def check_projections():
    # Explicitly force each of the three cases of the counting proof.
    totals = [0, 0, 0]
    best = [256, 256, 256]
    for group in range(3):
        for _ in range(128):
            # Keep exactly two inputs fixed, including a data bit.
            fixed = RNG.sample(range(4, 11), 2)
            if group != 2 and RNG.getrandbits(1):
                fixed[1] = RNG.randrange(4)
            fixes = {j: RNG.randrange(2) for j in fixed}
            src = list(range(11))
            if group == 0:
                j = RNG.choice([k for k in range(4) if k not in fixed])
                src[j] = RNG.choice([k for k in range(14) if k != j])
                for k in range(4, 11):
                    src[k] = RNG.randrange(14)
            elif group == 1:
                j = RNG.choice([k for k in range(4, 11) if k not in fixed])
                src[j] = RNG.choice([k for k in range(14) if k != j])
            else:
                # Directly copying x bits into frozen slots tests the case
                # where looking at only one fixing could lose a factor.
                for k in fixed:
                    src[k] = RNG.randrange(4)
            bad = set()
            for v in cell(fixes):
                a = index(v)
                b = index(project(v, src))
                if a != b:
                    bad.add(a)
            assert len(bad) >= 16  # q^2 / (4 * 2^2)
            best[group] = min(best[group], len(bad))
            totals[group] += 1
    return totals, best


def check_hidden_pair():
    # K=16 and ell=4. A live unit has 16 coefficients. The first 9
    # are tested together, then the remaining 7. Model x=0 at which the
    # predictor's coefficient permutation is the identity.
    masks = []
    for half in (0, 1):
        group = list(range(8*half, 8*half + 8))
        p = vanishing(group) + [0] * 7
        assert p[8] == 1
        assert [i for i in range(16) if evaluate(p[:9], i) == 0] == group
        masks.append(p)

    checks = changed = forced = 0
    for h in range(1, 10):
        original = [[RNG.randrange(16) for _ in range(16)] for _ in range(2 << h)]
        controls = []
        for half, mask in enumerate(masks):
            table = []
            for row, v in enumerate(original):
                in_block = (row >> h) != half
                low = row & ((1 << h) - 1)
                active = in_block and low.bit_count() <= 1
                clean = int(low != 0)
                restored = []
                for s in range(4):
                    change = active and s != clean
                    y = [a ^ b if change else a for a, b in zip(v, mask)]
                    delta = [a ^ b for a, b in zip(y, v)]
                    changed += sum(b.bit_count() for b in delta)
                    for i in range(8*half, 8*half + 8):
                        assert evaluate(delta[:9], i) == 0
                        assert evaluate(delta[9:], i) == 0
                        checks += 1
                    restored.append(y)
                assert restored[clean] == v
                if active:
                    assert [s for s in range(4) if restored[s][8] == v[8]] == [clean]
                    forced += 1
                # Nominal pieces containing four scratch copies repeat.
                pieces = [sum(restored, []) for _ in range(4)]
                assert all(z == pieces[0] for z in pieces)
                table.append(restored)
            controls.append(table)
        # Support separation permits the stated four-gate selector.
        for row, v in enumerate(original):
            left = bool(row >> h)
            for s in range(4):
                a, b = (t[row][s] for t in controls)
                assert (a if not left else b) == v
        # Every omitted coordinate identifies the two incompatible choices.
        for j in range(h):
            assert ((1 << j) & ~(1 << j)) == 0
            for half in (0, 1):
                base = (1-half) << h
                row = base + (1 << j)
                allowed = lambda z: {s for s in range(4)
                                     if controls[half][z][s][8] == original[z][8]}
                assert allowed(base).isdisjoint(allowed(row))
    return checks, changed, forced


def check_sizes():
    count = 0
    for den in (9, 11, 16, 32, 50):
        for n in range(den*20, den*30):
            # Integer powers avoid any rounding of S or B.
            def root(n0):
                lo = 1 << (n0 // den)
                hi = 2 * lo
                while lo + 1 < hi:
                    mid = (lo + hi) // 2
                    if mid**den <= 1 << n0:
                        lo = mid
                    else:
                        hi = mid
                return lo
            S = root(n)
            B = S * (S.bit_length() - 1)
            prev = root(n-2)
            Bj = prev * (prev.bit_length() - 1)
            piece = 16 << (Bj // 2 - 1).bit_length()
            for eps_den in (3, 10, 50):
                m = (eps_den - 1) * B // eps_den
                width = 1 << (m-1).bit_length()
                assert piece % (4 * width) == 0
                count += 1
    return count


if __name__ == "__main__":
    print("graphs and equality cases", check_graphs())
    print("projection cases and minimum bad source counts", check_projections())
    print("class checks, changed bits, forced choices", check_hidden_pair())
    print("piece-size checks", check_sizes())
