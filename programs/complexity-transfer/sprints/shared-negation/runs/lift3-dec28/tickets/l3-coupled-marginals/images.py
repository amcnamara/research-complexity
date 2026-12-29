"""Small structural checks for the banded dimension cuts and the cycle obstruction."""
from itertools import product


def span(vectors):
    rows = {0}
    for v in vectors:
        rows |= {x ^ v for x in rows}
    return frozenset(rows)


def dimension(s):
    r = len(s).bit_length() - 1
    assert len(s) == 1 << r
    return r


def spaces(n):
    seen = {frozenset({0})}
    for a in range(1, 1 << n):
        seen.update([s | frozenset(x ^ a for x in s) for s in seen if a not in s])
    return seen


def tables(n):
    all_spaces = spaces(n)
    rank_pairs = {}
    for s in all_spaces:
        d = dimension(s)
        profile = []
        for p in range(n + 1):
            mask = (1 << p) - 1
            r = dimension({x & mask for x in s})
            q = dimension({x for x in s if not x & mask})
            assert r + q == d
            for h in range(n + 2):
                assert (r < h) == (q >= d - h + 1)
            profile.append((r, q))
        pivots = [j for j in range(n) if profile[j][0] < profile[j + 1][0]]
        positions = sum(1 << j for j in pivots)
        assert len(pivots) == d
        recovered = []
        for j in pivots:
            v = 0
            for k in range(n):
                rails = {x >> k & 1 for x in s if x & positions == 1 << j}
                assert len(rails) == 1
                v += rails.pop() << k
            recovered.append(v)
        assert span(recovered) == s
        rank_pairs[s] = profile
    checks = 0
    for s, t in product(all_spaces, repeat=2):
        if s < t:
            checks += 1
            assert all(a <= c and b <= d for (a, b), (c, d) in
                       zip(rank_pairs[s], rank_pairs[t]))
    print("subspaces, strict inclusions", len(all_spaces), checks)


def cuts():
    checks = 0
    for width, h, lo, room, rank in product(range(2, 8), range(26), range(5),
                                            range(5), range(10)):
        raw = (room + 1) * (h // width) + min(room, max(0, rank - lo))
        for test in range((room + 1) * (h // width + 2) + 1):
            f, j = divmod(test, room + 1)
            band = h >= width * f and (not j or h >= width * (f + 1) or rank >= lo + j)
            assert band == (test <= raw)
            checks += 1
        if lo <= rank <= lo + room:
            quotient, remainder = divmod(raw, room + 1)
            assert (quotient, remainder + lo) == (h // width, rank)
    print("clipped cuts", checks)


def cycles():
    # Two cycles joined by a bridge. All offsets are allowed. All projected
    # star discrepancies are enumerated, so the cycle test is two-sided.
    links = ((0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3))
    stars = [sum(1 << j for j, e in enumerate(links) if i in e) for i in range(7)]
    shifts = span(stars)
    assert len(links) - dimension(shifts) == 2
    assert all((1 << j) not in shifts for j in range(len(links)) if j != 3)
    hidden = 0
    for b in range(1 << len(links)):
        consistent = not ((b & 7).bit_count() % 2 or (b >> 4).bit_count() % 2)
        assert (b in shifts) == consistent
        for owners in range(1 << 7):
            if owners & 7 == 7 or owners >> 3 == 15:
                continue
            visible = sum(1 << j for j, (a, c) in enumerate(links)
                          if owners >> a & 1 and owners >> c & 1)
            assert any((s ^ b) & visible == 0 for s in shifts)
            hidden += not consistent
    print("offsets, locally hidden failures", 1 << len(links), hidden)


if __name__ == "__main__":
    tables(5)
    cuts()
    cycles()
