"""Independent finite checks of the ten-pair reduction. No packages."""

from functools import reduce
from operator import or_

YES = ((0, 1), (2, 3), (4, 0), (5, 6), (7, 8))
NO = ((1, 2), (3, 4), (0, 5), (6, 7), (8, 0))
EDGES = YES + NO
WORDS = range(1 << 14)


def bits(field):
    return sum(1 << i for i in field)


def subset(x, y):
    return x & y == x


def pattern():
    negative = {frozenset(e) for e in NO}
    adj = {i: {j for j in range(9) if {i, j} in negative} for i in range(9)}
    low = {e: bits({k + 9} | adj[e[0]] | adj[e[1]]) for k, e in enumerate(YES)}
    q = [reduce(or_, (low[e] for e in YES if i in e)) for i in range(9)]
    high = {e: q[e[0]] | q[e[1]] | bits(e) for e in NO}
    # Match Guard.lean with bit zero least significant.
    assert tuple(low.values()) == (804, 1042, 2344, 4225, 8257)
    assert q == [2860, 804, 1042, 1042, 2344, 4225, 4225, 8257, 8257]
    assert tuple(high.values()) == (1846, 3386, 7085, 12481, 11117)
    for e, t in low.items():
        assert not t & bits(e)
        assert all(subset(t, q[i]) for i in e)
        for d, u in high.items():
            assert not subset(t | bits(e), u)
            assert not subset(t, u & ~bits(d))
            assert all(subset(q[j], u) for j in d)
    print("25 cross comparisons and all Lean masks matched")
    return low | high


def signals(t, sites):
    terms = {e: subset(sites[e], t) for e in YES}
    return any(terms.values()), any(terms[e] and subset(bits(e), t) for e in YES)


def put(t, e, z):
    return (t & ~bits(e)) | (z & bits(e))


def controls(sites, lk):
    for e, t in sites.items():
        assert lk[t] == (True, False)
        i, j = e
        for z in (0, 1 << i, 1 << j, bits(e)):
            l, k = lk[put(t, e, z)]
            if e in YES:
                assert l and k == (z == bits(e))
            else:
                assert not k and l == bool(z)
    works = {e: 0 for e in EDGES}
    for b in range(1 << 9):
        failures = [e for e in YES if not b & bits(e)]
        failures.extend(e for e in NO if subset(bits(e), b))
        assert failures
        if len(failures) != 1:
            continue
        omitted = failures[0]
        works[omitted] += 1
        for e, t in sites.items():
            if e != omitted:
                # Applying the same constant signals from any starting corner.
                assert lk[put(t, e, ~b)] == (True, False)
    assert all(works.values())
    print("512 assignments, none pass all signed clauses, omission counts:", list(works.values()))


def whole_cube(sites, lk):
    assert sum(sites[e].bit_count()-1 for e in YES) + 4 == 16
    assert 16 + 2*len(YES) + 4 + 2 + 4 == 36
    assert all(not k or l for l, k in lk)
    for a, d in ((False, False), (False, True), (True, True)):
        for g in (False, True):
            f = a or (d and not g)
            for l, k in lk:
                guard = k or (l and g)
                h0 = a or k
                h1 = h0 or (d and l)
                assert (h1 and not h0) == (not a and d and l and not k)
                assert (h0 if guard else h1) == (a or k or (f and l))
    print("36 extra binary gates, all", 6*len(lk), "ordered cofactor, guard and tag cases passed")
    # Original continuation (x0 AND x1) OR ((x0 OR x1) AND z), G=x0.
    # Both pivotal colors occur. The replacement is the second raw wire.
    out = {}
    tests = 0
    for data in range(4):
        for t, (l, k) in enumerate(lk):
            a, d, g = data == 3, data != 0, bool(data & 1)
            guard = k or (l and g)
            out[data, t] = a or k or (d and l and not guard)
            if not a and d and l and not k:
                for edge in EDGES:
                    ll, kk = lk[put(t, edge, 0 if data & 2 else -1)]
                    assert guard == (kk or (ll and g))
                    tests += 1
    for (data, t), value in out.items():
        if value:
            assert all(out[data, t | (1 << i)] for i in range(14))
            assert out[data | 1, t] and out[data | 2, t]
    print("Lifted source:", len(out), "inputs,", tests, "pivotal comparisons across all pins")


if __name__ == "__main__":
    sites = pattern()
    lk = [signals(t, sites) for t in WORDS]
    controls(sites, lk)
    whole_cube(sites, lk)
