"""Finite controls for the reviewed implications, with no hardness oracle."""
from functools import cache
from itertools import product


# Two local lists sharing both boundary bits. A common listed point is positive,
# disjoint hulls are negative, and the remaining inputs are unrestricted.
def points(mask):
    return frozenset(i for i in range(4) if mask >> i & 1)


def hull(mask):
    return points(15 if mask.bit_count() >= 3 else mask)


def local_table():
    table = {}
    for x, y in product(range(16), repeat=2):
        a, b = hull(x), hull(y)
        rank = sum(max(0, len(space).bit_length()-1) for space in (a, b))
        table[x, y] = (bool(x & y), rank, a & b)
    return table


@cache
def directions(top, systems, d):
    base = min(top)
    space = {x ^ base for x in top}
    # Supports distinguish restrictions of forms to the top direction space.
    dual = {frozenset(v for v in space if (v & a).bit_count() % 2)
            for a in range(4)} - {frozenset()}
    assert all(2*len(f) == len(space) for f in dual)
    remaining = {}
    for system in systems:
        kernel = {x ^ min(system) for x in system}
        remaining[system] = {f for f in dual if not (f & kernel)}
        assert len(remaining[system]) < 2**d
    hits = set()
    rounds = 0
    while remaining:
        active = [(s, f) for s, forms in remaining.items() for f in forms]
        span = {0}
        for _ in range(d+1):
            v = max(sorted(space), key=lambda w: sum(w in f for _, f in active))
            span |= {w ^ v for w in span}
            old = len(active)
            active = [(s, f) for s, f in active if v not in f]
            assert 2*len(active) <= old
        unresolved = {s for s, _ in active}
        assert 2*len(unresolved) <= len(remaining)
        batch = {v ^ base for v in span}
        assert all(s & batch for s in remaining if s not in unresolved)
        hits |= batch
        remaining = {s: remaining[s] for s in unresolved}
        rounds += 1
    assert rounds <= len(systems).bit_length()
    assert hits <= top and len(hits) <= 2**(d+1)*rounds
    return frozenset(hits)


def substitutions():
    table = local_table()
    # 0, 1 and two independent wires. Other blocks can have left arbitrary holes.
    outputs = [(0, 1, x, y) for x, y in product(range(2), repeat=2)]
    images = {f: tuple(sum(row[i] << j for j, i in enumerate(f)) for row in outputs)
              for f in product(range(4), repeat=4)}
    valid = holes = repeated = constrained = checks = 0
    for left, right in product(images, repeat=2):
        states = [table[x, y] for x, y in zip(images[left], images[right])]
        live, r, top = states[-1]
        if not live:
            continue
        valid += 1
        holes += 0 in left+right
        repeated += any((left+right).count(i) > 1 for i in (2, 3))
        constrained += len(top) < 4
        for pos, rank, sub in states:
            assert sub <= top and rank <= r
            if pos:
                assert sub and len(sub) * 2**(r-rank) >= len(top)
        for d in range(5):
            family = frozenset(sub for pos, rank, sub in states if pos and r-rank <= d)
            hits = directions(top, family, d)
            decision = [bool(hits & sub) for _, _, sub in states]
            for ans, (pos, rank, sub) in zip(decision, states):
                if pos and r-rank <= d:
                    assert ans
                if not sub:
                    assert not ans
            assert decision[0] <= min(decision[1:3]) <= max(decision[1:3]) <= decision[3]
            checks += 1
    print("maps with positive top, holes, repeats, proper affine top, covers:",
          valid, holes, repeated, constrained, checks)


def transcript(rank, k):
    # Actual active flags, including padded leaves to the right.
    flags = [True]
    bits = 0
    for depth in range(k):
        half = 1 << (k-depth-1)
        right = any(flag and rank >= 4*(2*i+1)*half for i, flag in enumerate(flags))
        left = not right
        flags = [flag and side for flag in flags for side in (left, right)]
        bits = bits*2 + right
        assert sum(flags) == 1 and flags[bits]
    return bits


def capacities():
    # Relax the block promise to any next rank whose word is at most that
    # of a possible witness. Allow a tied choice up to three ranks higher.
    selectors = cases = tight = 0
    for D in sorted({(1 << t) + e for t in range(3, 10) for e in range(-2, 3)}):
        k = (D//4).bit_length()
        words = [transcript(r, k) for r in range(D+1)]
        selectors += len(words)
        assert words == [r//4 for r in range(D+1)]
        for d in range(3, min(48, D)):
            h = (d+1)//4
            for j in range(k+1):
                size = 1 << (k-j)
                limit = 1+(size-1)//h
                # Longest path starting at r and staying in its bin.
                dp = []
                lo = 0
                for r, word in enumerate(words):
                    if r and word//size != words[r-1]//size:
                        lo = r
                    end = 4*(1+words[r-d-1]) if r > d else 0
                    assert end <= r
                    dp.append(1+max(dp[lo:end], default=0))
                assert max(dp) <= limit
                tight += max(dp) == limit
                cases += 1
    assert 7//4 - 3//4 == (6+1)//4 and 7-3 < 6+1
    print("selector inputs, capacity checks, tight:", selectors, cases, tight)


if __name__ == "__main__":
    substitutions()
    capacities()
