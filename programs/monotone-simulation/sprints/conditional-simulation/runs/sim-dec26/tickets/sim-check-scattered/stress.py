"""Exact finite checks of the scattered forward implication. No HC oracle."""
from itertools import combinations, permutations, product
from math import comb


def movement(y, z, c, outer, indices):
    """Apply one selector with all shifts. Scores have a common denominator."""
    chosen = [w - c for w in indices if y[w] > z[w]]
    mass = sum(max(y[w] - z[w], 0) for w in indices)
    assert all(4 <= j < outer for j in chosen)
    costs, totals = [], []
    for values in (y, z):
        side, error = [], []
        for i in range(4):
            g = values[c + i:c + i + outer + 1]
            # Count how many intervals [j-i, j) cross each cut.
            events = [0] * (outer + 1)
            for j in chosen:
                events[j - i] += 1
                events[j] -= 1
            load = change = budget = 0
            for k in range(outer):
                load += events[k]
                assert 0 <= load <= i
                step = g[k + 1] - g[k]
                change += load * step
                budget += load * abs(step)
            actual = sum(g[j] for j in chosen)
            assert actual - change == sum(g[j - i] for j in chosen)
            side.append(actual)
            error.append(budget)
        totals.append(side)
        costs.append(error)

    reversals = 0
    for i, a in product(range(4), repeat=2):
        gap = totals[0][i] - totals[1][a]
        assert mass - gap <= costs[0][i] + costs[1][a]
        reversals += gap <= 0 < mass
    return mass, reversals


def holes():
    # N = 36, central weights 12 through 24. Signs and centers can vary.
    unit = 2**24
    flips = count = 0
    for pattern in range(2**13):
        y, z = [], []
        width = pattern.bit_count()
        remaining = width
        for w in range(37):
            if 12 <= w <= 24 and pattern & (1 << (w - 12)):
                # A large gap then tiny gaps. With two or more, M = 1 + 2^-24.
                diff = (unit - max(width - 2, 0)) if remaining == width else 1
                remaining -= 1
            else:
                diff = -(unit // 2) if w % 3 else 0
            low = (w * 9817349 + pattern * 3457) % (unit + 1 - abs(diff))
            y.append(low + max(diff, 0))
            z.append(low + max(-diff, 0))
        for c in (3, 4, 5):
            mass, reversed_pairs = movement(y, z, c, 27, range(12, 25))
            assert mass == (0 if width == 0 else unit + (width >= 2))
            flips += reversed_pairs
            count += 16
    assert flips
    print("pairs", count, "reversals before charging movement", flips)

    # At illustrative c=1/4 and R=64 these straddle the width-two cutoff.
    size = 2**16
    middle = range((size + 2) // 3, 2 * size // 3 + 1)
    for side, step, off in product((1, -1), (1, 2), (-1, 0, 1)):
        y, z = [0] * (size + 1), [unit // 4] * (size + 1)
        base = middle[0 if side == 1 else -1]
        for k in range(512):
            y[base + side * k * step] = 3 * unit // 4
        y[base] += off
        mass, _ = movement(y, z, size // 6, 2 * size // 3, middle)
        assert mass == 256 * unit + off
        assert (4 * 64 * unit <= mass) == (off >= 0)
    print("cutoff profiles", 12)


def exchange():
    # Joint numerators for the total count with and without the extra bit.
    tested = 0
    for a in (*range(25), 63, 256):
        for top, den in ((1, 8), (7, 32), (1, 2), (7, 8)):
            bot = den - top
            weights = [comb(a, j) * top**j * bot**(a - j) for j in range(a + 1)]
            for threshold in range(a + 2):
                # Scale the response on one side of the threshold by 1/3.
                u = [1 if j < threshold else 3 for j in range(a + 1)]
                signed = [0] * (a + 2)
                for j, w in enumerate(weights):
                    signed[j] += top * bot * w * u[j]
                    signed[j + 1] -= top * bot * w * u[j]
                assert sum(signed) == 0
                # Absolute sum optimizes over all [-1,1] multipliers.
                assert sum(map(abs, signed))**2 * (a + 1) <= (
                    9 * top * bot * den**(2*a + 2))
                tested += 1
    print("extra-bit laws", tested)


def placement():
    # Use trial sizes for the nested joins. No claim about the asymptotic
    # threshold of validity of the small power of V relies on this loop.
    def join(a, b):
        k, low = (a + 1) // 2, (b + 1) // 2
        fixed = comb(k - low, 2) + (k - low) * b
        free = (a - k + low - b) * (k - 2)
        return fixed, free

    trials = 0
    for s, extra, rem in product(range(2, 35), (0, 1, 3, 4, 31), (0, 1, 126, 127)):
        v = 128*s
        V = 16*v + extra
        t = 128*V + rem
        n, m, N = comb(s, 2), comb(v, 2), comb(t, 2)
        inner, inner_free = join(v, s)
        outer, F = join(t, V)
        pool_size = V // 4
        k = (V + 1) // 2 - v // 2
        middle = comb(k, 2) + k*pool_size
        U = (m + 3) // 4
        assert F + 1 <= N
        for H, low in product(((m + 7) // 8, m // 4), (0, 1, n)):
            pins = H + U - inner - low
            assert 0 <= pins <= inner_free
            for i in (0, n - low):
                assert inner + pins + low + i == H + U + i
                for outside in (0, comb(pool_size, 2) - m):
                    c = outer + middle + outside + H + U
                    for w in ((N + 2) // 3, 2*N // 3):
                        j = w - c
                        assert F <= 32*(j - i) <= 32*j <= 31*F
                        assert outer + middle + outside + j + inner + pins + low + i == w + i
                        trials += 1
    print("nested endpoints", trials)


def pool():
    # All six-edge words on a four-vertex set. Include both permutations of
    # the endpoints, arbitrary placement of highs, and asymmetric addresses.
    pairs = list(combinations(range(4), 2))
    maps = [[pairs.index(tuple(sorted((p[i], p[j])))) for i, j in pairs]
            for p in permutations(range(4))]
    orbits = {}
    for word in product((0, 1), repeat=6):
        for e in range(6):
            count = sum(word[perm[e]] for perm in maps)
            assert count == 4 * sum(word)
            orbits[e, sum(word)] = count

    # One test x[0], arbitrary positive branches and surplus reads.
    # All read probabilities and literal coefficients are doubled.
    edges = list(combinations(range(5), 2))
    subsets = [tuple(edges.index(e) for e in combinations(s, 2))
               for s in combinations(range(5), 4)]
    branches = (lambda x: 1 - x[0], lambda x: x[1],
                lambda x: (1 - x[0]) * x[1],
                lambda x: max(1 - x[0], x[5] * x[8]),
                lambda x: max(x[1], x[4]), lambda x: x[0])
    total = dict(discard=0, fall=0, rise=0, keep=0)
    trials = biased = cancel = 0
    for y in branches:
        for x in product((0, 1), repeat=10):
            def fill(live, bit):
                return tuple(bit if j in live else t for j, t in enumerate(x))

            reads = [2, 1, 0, 0, x[1], 2*x[0], 0, 0, 2*x[0]*x[5], 0]
            terms = [r * (y(fill([j], 1)) - y(fill([j], 0)))
                     for j, r in enumerate(reads)]
            all_sum = gated = gates = 0
            for live in subsets:
                score = sum(terms[j] for j in live)
                all_sum += score
                h = sum(x[j] for j in live)
                if 1 <= h <= 2:
                    gated += score
                    gates += 1
                # Identify the restricted function from its whole truth table.
                vals = {}
                for bits in product((0, 1), repeat=6):
                    word = list(x)
                    for j, t in zip(live, bits):
                        word[j] = t
                    vals[bits] = y(word)
                support = [e for e in range(6)
                           if any(v != vals[b[:e] + (1-b[e],) + b[e+1:]]
                                  for b, v in vals.items())]
                discard = len(support) > 1 and 0 in live
                u = 0
                kind = "discard" if discard else "keep"
                if len(support) == 1:
                    e = support[0]
                    rise = vals[(1,) * 6] == 1
                    kind = "rise" if rise else "fall"
                    u = reads[live[e]] if rise else -2
                    if 1 <= h <= 2 and sum(x) % 2:
                        for i, a in product(range(3), repeat=2):
                            diff = orbits[e, h + 2 + i] - orbits[e, h + 2 + a]
                            assert 6*u*diff == 24*u*(i-a)
                            cancel += 1
                total[kind] += 1

                # A frozen transcript replaces x[0] by its value in the
                # completion before changing all other live coordinates.
                joint = 0
                for j in live:
                    others = set(live) - {0, j}
                    def side(bit, extreme):
                        word = list(fill(others, extreme))
                        word[j] = bit
                        return y(word)

                    if any(side(bit, 1) != side(bit, 0) for bit in (0, 1)):
                        joint += reads[j]
                assert 2*discard <= joint
                assert abs(score - u) <= 12*discard + joint
                trials += 1

            # This works pointwise for selectors depending on the full word.
            assert 10*all_sum == 5*6*sum(terms)
            biased += 10*gated != gates*6*sum(terms)
    assert biased and cancel and min(total.values())
    print("restrictions", trials, total, "selected cancellations", cancel)
    print("failures of shortcut retaining the internal weight gate", biased)


if __name__ == "__main__":
    holes()
    exchange()
    placement()
    pool()
