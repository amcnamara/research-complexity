"""Exact checks for signed cycles, capped pairing and reports. No external packages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def cycle():
    m = 129
    errors = [0] * m
    for removed in range(128):
        c = [0] * m
        for j in range(m):
            c[(removed + 1 + j) % m] = j % 2
        for edge in range(m):
            msg = c[edge]
            assert msg ^ c[edge] == 0
            if msg ^ c[(edge + 1) % m] != 1:
                assert edge == removed
                errors[edge] += 1
    assert errors == 128 * [1] + [0]
    for size in (128, 129):
        for initial in (0, 1):
            v = initial
            for _ in range(size):
                v ^= 1
            assert (v == initial) == (size == 128)
    print("odd cycle", sum(errors), "errors on", 128 * m * 2, "tape-triples")


def local_bit():
    # Zero denotes the positive sign. Test the union bound before averaging.
    for c, other, goal, code, pos, neg in product(range(2), repeat=6):
        dec = (c, other)
        bad = (goal ^ c) != code
        assert bad <= (dec[code] != goal) + (dec[pos] != 0) + (dec[neg] != 1)
    print("local decoding", 2**6)


def run_at_worst_rates():
    # This process can keep pairing even after all competition should be gone.
    counts = Counter({64: 1})
    for j in range(256):
        nxt = Counter()
        for h, mass in counts.items():
            if h <= 0:
                nxt[h] += mass * 100
            else:
                nxt[h + 1] += mass * 19
                nxt[h - 2] += mass * 6
                nxt[h] += mass * 75
        counts = nxt
        assert sum(counts.values()) == 100 ** (j + 1)
    lost = F(counts[0] + counts[-1], 100**256)
    assert 0 < lost < F(4, 5)**64 < F(1, 10**6)
    assert 1 - F(19, 500) + F(54, 1600) == F(3983, 4000)
    print("loss by round 256 under worst rates", float(lost))


def mask(lo, hi):
    return (1 << hi) - (1 << lo)


def distance(u, v):
    return (u ^ v).bit_count()


def matching(column, indices):
    # Counts distances out of 100 atoms. Use public lexicographic order.
    fresh = set(indices)
    chosen = []
    for i, j in combinations(sorted(indices), 2):
        if i in fresh and j in fresh and distance(column[i], column[j]) >= 25:
            chosen.append((i, j))
            fresh.difference_update((i, j))
    assert all(distance(column[i], column[j]) < 25 for i, j in combinations(fresh, 2))
    return chosen, sorted(fresh)


def evolution():
    # One atom is used by every pair. The first two pairs have correlated
    # disagreements. Changing the retained set changes the next column.
    columns = [
        (0, mask(0, 6), 0, mask(0, 25), mask(6, 25), 0, 0),
        (0, mask(0, 6), 0, 0, mask(6, 25), mask(0, 25), mask(0, 25)),
        (0, 0, mask(0, 6), mask(0, 25), 0, 0, mask(6, 25)),
    ]
    true = (0, 1, 2)
    for col in columns:
        assert all(distance(col[i], col[j]) <= 6 for i, j in combinations(true, 2))
    n, t, initial = 7, 2, 3
    counts = Counter({n * (initial,): 1})
    seen, used = set(), set()
    losses = 0
    for k in range(10):
        nxt = Counter()
        for state, mass in counts.items():
            seen.add(state)
            indices = [i for i, h in enumerate(state) if h > 0]
            for y, col in enumerate(columns):
                edges, _ = matching(col, indices)
                if len(edges) >= t:
                    edges = edges[:t]
                    used.add(y)
                    break
            else:
                nxt[state] += 100 * mass
                continue
            decrement = 0
            lose = Counter()
            win = Counter()
            # There are just three atoms up to equality of the entire column.
            for r, mult in [(0, 6), (6, 19), (25, 75)]:
                bits = [(x >> r) & 1 for x in col]
                msg = bits[true[0]]
                new = list(state)
                spent = 0
                for i, j in edges:
                    if bits[i] == bits[j]:
                        continue
                    if bits[i] != msg:
                        i, j = j, i
                    new[i] += 1
                    win[i] += mult
                    new[j] -= 2
                    lose[j] += mult
                    spent += 1
                assert min(new) >= -1 and sum(new) == sum(state) - spent
                decrement += spent * mult
                nxt[tuple(new)] += mass * mult
            assert decrement >= 25 * t
            for i in true:
                if any(i in edge for edge in edges):
                    assert lose[i] <= 6 and win[i] >= 19
        counts = nxt
        assert sum(counts.values()) == 100 ** (k + 1)
        for i in true:
            lost = sum(m for s, m in counts.items() if s[i] <= 0)
            losses += lost > 0
            assert F(lost, 100 ** (k + 1)) <= F(4, 5) ** initial
    assert losses and len(used) >= 2
    print("adaptive states", len(seen), "columns", sorted(used),
          "round/row marginals with actual loss", losses)


def reports():
    # Fix beta = 0. All legitimate signed questions are <=3 atoms from beta.
    # Vary the comparison witness separately from the actual question.
    # Every other vertex can be absent, present with no hit, or cover z.
    signed = [0, mask(0, 3), mask(3, 6)]
    options = signed + [mask(0, 9), mask(3, 30), mask(6, 30),
                        mask(0, 28), mask(0, 100)]
    tested = hits = prevented = worst = 0
    for col in product(options, repeat=4):
        pairs, regular = matching(col, range(4))
        exceptions = sorted(i for edge in pairs for i in edge)
        for k in range(4):
            if col[k] not in signed:
                continue
            others = [i for i in range(4) if i != k]
            for active in product(range(3), repeat=3):
                cover = [k] + [i for i, a in zip(others, active) if a == 2]
                keep = {k} | {i for i, a in zip(others, active) if a == 1}
                for votes in product(signed, repeat=len(cover)-1):
                    live = keep.copy()
                    for i, vote in zip(cover[1:], votes):
                        assert distance(col[k], vote) <= 6
                        if distance(col[i], vote) <= 6:
                            live.add(i)
                    # Before filtering no hit has been removed.
                    raw = next((i for i in exceptions if i in cover), None)
                    pick = next((i for i in exceptions if i in cover and i in live), None)
                    listed = pick is not None
                    if not listed:
                        assert k in regular
                        pick = next(i for i in regular if i in live)
                    for z in signed:
                        tested += 1
                        hits += listed
                        prevented += raw is not None and distance(col[raw], z) > 31
                        miss = distance(col[pick], z)
                        worst = max(worst, miss)
                        assert miss <= (18 if listed else 31)
    assert prevented > 0 and 0 < hits < tested
    print("reports", tested, "listed hits", hits, "worst errors per 100", worst,
          "bad raw hits prevented", prevented)


def bounds():
    sizes = set(range(1, 10001))
    sizes.update(2**k + j for k in range(1, 513) for j in (-1, 0, 1))
    for n in sizes:
        ell = n.bit_length()
        t = 1 + isqrt((n-1) // ell)
        assert 1 <= t <= n
        assert (t-1)**2 * ell < n <= t*t * ell
        cap = (26000000*n + t-1) // t
        assert F(260*n, cap*t) <= F(1, 10**5)
        assert (cap + 37*ell)**2 <= 26000038**2 * n * ell
        assert (2 + 2*t*(ell+1))**2 <= 100*n*ell
    assert F(19, 3600) - F(1, 10000) > F(1, 200)
    assert F(3, 100) * 2 + F(1, 4) == F(31, 100)
    print("length and cap checks", len(sizes))


if __name__ == "__main__":
    cycle()
    local_bit()
    run_at_worst_rates()
    evolution()
    reports()
    bounds()
