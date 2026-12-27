"""Small exact tests of (17), (19), (20), (23) and the signed character lists.

Run with python3 -B check.py. No lower bound or asymptotic claim is tested.
"""
from itertools import product

if not __debug__:
    raise RuntimeError("Use Python without -O")


def tie_sets(points, marked):
    """Both signs of each returned set receive weight 1/(2D-1)."""
    sets = [{y, z} for y, z in marked]
    degrees = {u: sum(u in s for s in sets) for u in points}
    D = max(1, max(degrees.values()))
    for u in points:
        sets.extend([{u}] * (D - degrees[u]))
    return D, sets


def exhaustive_ties():
    pairs = list(product(range(3), range(3, 6)))
    for mask in range(1 << len(pairs)):
        marked = {e for i, e in enumerate(pairs) if mask >> i & 1}
        D, sets = tie_sets(range(6), marked)
        for y, z in pairs:
            # Include the exact test, then both signs with integer weights.
            gap, reverse = 2 * D - 1, 0
            for s in sets:
                for sign in (0, 1):
                    a, b = (y in s) ^ sign, (z in s) ^ sign
                    gap += a - b
                    reverse += (1 - a) * b
            assert gap == 2 * D - 1
            assert reverse - gap == (-1 if (y, z) in marked else 1)
    print("All 512 graphs on three by three points pass the tie test")


def guard(j, x):
    return x >> (j & 1) & 1


def g(j, x):
    a, b = x & 1, x >> 1
    return (a & b, a | b, a, b)[j]


def opened(j, x, u):
    return g(j, x) | (guard(j, x) & u)


def f(j, w):
    x, p, q = w & 3, w >> 2 & 1, w >> 3 & 1
    return (p & q) | (p & g(j, x)) | (q & (1 - g(j, 3 ^ x)))


def address(j):
    return (1 << (j & 1)) | (4 << (j >> 1))


def selected(s):
    return [j for j in range(4) if address(j) & s == address(j)]


def double(s):
    return int((s & 3) == 3 or (s & 12) == 12)


def base(i):
    w, s = i & 15, i >> 4
    return double(s) | max((f(j, w) for j in selected(s)), default=0)


def one_not(i):
    w, s = i & 15, i >> 4
    x, p, q = w & 3, w >> 2 & 1, w >> 3 & 1
    choices = selected(s)
    signal = max(((p & guard(j, x)) | (q & (1 - guard(j, 3 ^ x)))
                  for j in choices), default=0)
    u = 1 - signal
    answer = double(s)
    for j in choices:
        answer |= ((p & q) | (p & opened(j, x, u)) |
                   (q & (1 - opened(j, 3 ^ x, 1 - u))))
    return answer


def subaddress(i):
    s = i >> 4
    return next((j for j in range(4) if address(j) == s), None)


def switch(i, choices, outside):
    w, s = i & 15, i >> 4
    return ((int(w != 0) & max((choices[j] for j in selected(s)), default=0)) |
            ((double(s) | int(w == 15)) & outside))


def check_base():
    for j, w in product(range(4), range(16)):
        assert f(j, w) + f(j, 15 ^ w) == 1
    winners, losers = [], []
    for i in range(256):
        assert base(i) == one_not(i)
        for bit in range(8):
            assert base(i) <= base(i | (1 << bit))
        if base(i):
            if all(not base(i ^ (1 << b)) for b in range(8) if i >> b & 1):
                winners.append(i)
        elif all(base(i | (1 << b)) for b in range(8) if not i >> b & 1):
            losers.append(i)
    for i in winners + losers:
        j = subaddress(i)
        if j is not None:
            assert i ^ 15 in (losers if base(i) else winners)
        for params in product(range(2), repeat=5):
            assert switch(i, params[:4], params[4]) == params[4 if j is None else j]
    assert all(any(subaddress(i) is None for i in side) for side in (winners, losers))
    print("Base words 256, extremal counts", len(winners), len(losers))
    return winners, losers


# One row, 64 columns. Each unit of weight is 256 bits in an atom mask.
UNIT = 256
TAGS = range(64)
PLUS = sorted(TAGS, key=lambda u: (13 * u + 3) % 64)[:32]
MINUS = sorted(set(TAGS) - set(PLUS))


def chi(mask, u):
    return 1 - 2 * ((mask & u).bit_count() % 2)


def atoms():
    # Each record gives weight in integer units, type, character and sign.
    draws = []
    for mask in TAGS:
        coeff = sum(chi(mask, u) * (1 if u in PLUS else -1) for u in TAGS)
        if coeff:
            draws.append((abs(coeff) * UNIT // 64, "outer", mask, 1 if coeff > 0 else -1))
    fill = 8 * UNIT - sum(q for q, *_ in draws)
    assert fill >= 0 and fill % 2 == 0
    for sign in (-1, 1):
        draws.append((fill // 2, "outer", 0, sign))
        for mask in TAGS:
            draws.append((8 * UNIT // 128, "outer", mask, sign))
            draws.append((4 * UNIT // 128, "inner", mask, sign))
    draws.append((UNIT, "exact", 0, 1))
    return draws


def tabulate():
    # True atom positions, with each draw split across two fair constants.
    table = {}
    for u, kind in product(TAGS, ("outside", "winner", "loser")):
        word = total = 0
        for mass, action, mask, sign in atoms():
            assert mass % 2 == 0
            for coin in (0, 1):
                bit = int(sign * chi(mask, u) == 1)
                if action == "exact":
                    bit = int(kind == "winner")
                if (action == "outer") != (kind == "outside"):
                    bit = coin
                if bit:
                    word |= ((1 << (mass // 2)) - 1) << total
                total += mass // 2
        assert total == 21 * UNIT
        table[kind, u] = word
    return table


def check_lists(winners, losers):
    table = tabulate()
    ys, zs = list(product(winners, PLUS)), list(product(losers, MINUS))
    mates = dict(zip(PLUS, MINUS))
    for j in range(4):
        marked = {((y, u), (y ^ 15, mates[u])) for y, u in ys if subaddress(y) == j}
        assert all(z in zs for _, z in marked)
        D, sets = tie_sets(ys + zs, marked)
        incidence = {w: 0 for w in ys + zs}
        for pos, s in enumerate(sets):
            for w in s:
                incidence[w] |= 1 << pos
        assert all(a.bit_count() == D for a in incidence.values())
        votes = {}
        for w, u in ys + zs:
            side = "winner" if base(w) else "loser"
            votes[w, u] = table[side if subaddress(w) == j else "outside", u]
        count = ties = 0
        for y, z in product(ys, zs):
            inside = subaddress(y[0]) == subaddress(z[0]) == j
            a, b = votes[y], votes[z]
            gap = a.bit_count() - b.bit_count()
            rev = (b & ~a).bit_count()
            assert gap == UNIT
            assert rev == UNIT if inside else rev >= 2 * UNIT
            ties += int(inside)
            # Add 1/UNIT of the list (17), including the exact separator.
            new_gap = gap * (2 * D - 1) + (2 * D - 1)
            new_rev = rev * (2 * D - 1) + (incidence[y] ^ incidence[z]).bit_count()
            assert new_rev != new_gap
            assert (new_rev < new_gap) == ((y, z) in marked)
            count += int(new_rev < new_gap)
        assert count == len(marked)
        # Two outside endpoints at the same valid tag would receive identical
        # ordinary and masked votes before the perturbation.
        assert any(subaddress(y) != j for y in winners)
        assert any(subaddress(z) != j for z in losers)
        print("Address", j, "pairs", len(ys) * len(zs), "ties", ties, "edges", count)


if __name__ == "__main__":
    exhaustive_ties()
    check_lists(*check_base())
