"""Conditional mixture checks on four vertices. Run with Python 3.10+.

Exact integer masses, p=1/6 and mask probability 1/4. The small circuits
exercise the identities without assuming a success margin on this pool.
"""

from collections import Counter
from functools import cache
from itertools import combinations, permutations

EDGES = list(combinations(range(4), 2))
BITS = tuple(1 << i for i in range(6))
ALL = 63
WORDS = range(64)
PLANTS = tuple(sum(1 << EDGES.index(e) for e in combinations(s, 2))
               for s in combinations(range(4), 3))
stats = Counter()


@cache
def sub(m):
    return tuple(v for v in WORDS if not v & ~m)


def mass(x, m, odds):
    return odds**((~x) & m).bit_count()


def heavy(x):
    # Two separate designated atoms. The second reuses the first bit.
    return (bool(x & 1 and x & 2), bool(x & 1 and x & 12 == 12))


@cache
def good(revealed, live, plant):
    # Quantify over every setting of the other live bits.
    assert not revealed & live and not plant & ~live
    return all(heavy(revealed | a) == heavy(revealed | a | plant)
               for a in sub(live ^ plant))


def eligible(x, m, plant):
    return good(x & ~(m | plant), m | plant, plant)


@cache
def light(x, m):
    """Positive DNF, then CNF selected with the earlier NOT output."""
    q = 0

    def evaluate(terms, dual):
        nonlocal q
        wanted = ~x if dual else x
        for t in terms:
            if t & ~wanted & (~m | q):
                continue
            q |= t & m
            if not t & ~wanted:
                return not dual
        return dual

    a = evaluate([3, 20, 9], False)
    b = evaluate([40] + ([16] if a else []), True)
    return (a, b), q


def single(x):
    return bool(x & 2 or x & 40 == 40)


def response(cap, t, x):
    if cap == 0:
        return int(x.bit_count() >= 3)
    if cap == 1:
        return int(not t or x & 20 == 20)
    a, b = t
    return int(bool((not a and x & 32) or (not b and x & 8) or x & 17 == 17))


TRANS = [[() for x in WORDS], [single(x) for x in WORDS],
         [light(x, 0)[0] for x in WORDS]]
Y = [[response(cap, t, x) for x, t in enumerate(row)] for cap, row in enumerate(TRANS)]


def score(x, q):
    return 6*(x & q).bit_count() - q.bit_count()


def pairs():
    """Integrate over each live subcube first. The two plants share the path."""
    for m in WORDS:
        for outside in sub(ALL ^ m):
            keep = [s for s in PLANTS if eligible(outside, m, s)]
            stats["partial survival"] += 0 < len(keep) < 4
            cells = []
            for a in sub(m):
                x = outside | a
                t, q = light(x, m)
                assert t == TRANS[2][x]
                assert keep == [s for s in PLANTS if eligible(x, m, s)]
                cells.append((x, q, mass(x, m, 5)))
            left = right = 0
            for s in PLANTS:
                for t in PLANTS:
                    cross = sum(w*score(x, q & s)*score(x, q & t) for x, q, w in cells)
                    shared = sum(5*w*(q & s & t).bit_count() for x, q, w in cells)
                    assert cross == shared
                    left += cross * (s in keep and t in keep)
                    right += shared
                    stats["paired moments"] += 1
            direct = sum(w*sum(score(x, q & s) for s in keep)**2 for x, q, w in cells)
            assert direct == left <= right == 4*sum(5*w*q.bit_count() for _, q, w in cells)


def forced(x, m, s):
    # Evaluate with the chosen edge made live, without dividing by a
    # conditional probability. Each edge uses its own modified mask.
    return sum(i for i in BITS if s & i and light(x, m | i)[1] & i)


def marks():
    for s in PLANTS:
        lhs = rhs = 0
        for x in WORDS:
            first, second = Counter(), Counter()
            for m in WORDS:
                if not eligible(x, m, s):
                    continue
                w = mass(m, ALL, 3)
                r = forced(x, m, s)
                q = light(x, m)[1]
                for i in BITS:
                    if s & i:
                        assert eligible(x ^ i, m ^ i, s)
                        assert bool(r & i) == bool(forced(x ^ i, m, s) & i)
                        assert (TRANS[2][x] == TRANS[2][x ^ i]) or (r & i)
                        first[i] += w * bool(r & i)
                        second[i] += w * bool(q & i)
                delta = sum(Y[2][x | i] - Y[2][x & ~i] for i in BITS if r & i)
                lhs += mass(x, ALL, 5) * w * 5 * delta
                rhs += mass(x, ALL, 5) * w * 24 * Y[2][x] * score(x, q & s)
                stats["eligible triples"] += 1
            for i in BITS:
                if i & s:
                    assert first[i] == 4*second[i]
                    stats["forced live"] += 1
        assert lhs == rhs


def weak_event():
    # Only fixing the exterior at the actual input can bias cross terms.
    # Two distinct singleton plants on x0,x1, designated test x0 AND x1.
    # With both live, eligibility at the actual exterior is x1=0 or
    # x0=0 respectively. Joint conditioning introduces positive covariance.
    cross = sum(mass(x, 3, 5) * score(x, 1) * score(x, 2)
                for x in sub(3) if not x & 1 and not x & 2)
    assert cross == 25
    assert not any(eligible(0, 3, i) for i in (1, 2))


def correction(cap, s, x, r):
    t, y = TRANS[cap], Y[cap]
    edges = [i for i in BITS if s & i]
    face = [x & ~s | j for j in sub(s)]

    def support(f):
        return [i for i in edges if any(f[a] != f[a ^ i] for a in face)]

    u, v = support(t), support(y)
    bill = 0
    for i in edges:
        off = s ^ i
        varies = False
        for seed in (x | i, x & ~i):
            lo = response(cap, t[seed], seed & ~off)
            hi = response(cap, t[seed], seed | off)
            varies |= hi != lo
        bill += bool(r & i) and varies
    z, at = 0, 0
    if len(u) >= 2 or (len(u) == 1 and len(v) > 1):
        assert len(u) >= 2 or bill >= 1
        stats["drops"] += 1
        drop = True
    else:
        drop = False
        if len(v) == 1:
            at, = v
            if y[x | at]:
                z = int(bool(r & at))
                stats["charged rises"] += z
            else:
                assert r & at
                z = -1
                stats["falls"] += 1
    partial = sum(y[x | i] - y[x & ~i] for i in edges if r & i)
    assert abs(partial - z) <= 3*drop + bill
    new = {a: 0 if drop else y[a] - z*int(bool(a & at)) for a in face}
    assert all(new[a] <= new[a | i] for a in face for i in edges)
    return z, new, {a: y[a]*drop for a in face}


def mixtures():
    # One representative per graph, completion and actual forced mark set.
    cases = {(s, x, forced(x, m, s))
             for s in PLANTS for x in WORDS for m in WORDS if eligible(x, m, s)}
    for s, x, r in sorted(cases):
        stats["marked faces"] += 1
        edges = [i for i in BITS if s & i]
        pivot = sum(i for i in edges if single(x) != single(x ^ i))
        changes = [correction(cap, s, x, m) for cap, m in enumerate((0, pivot, r))]
        heavy_values = {a: heavy(a) for a in changes[0][1]}
        assert len(set(heavy_values.values())) == 1
        # Two designated votes, then the zero-, one- and two-NOT votes.
        # Use unnormalized integer masses to avoid loss of precision.
        for weights in ((1, 1, 2, 3, 5), (2**80, 7, 1, 1, 2), (5, 2, 7, 0, 0)):
            z = sum(w*row[0] for w, row in zip(weights[2:], changes))
            for j in range(4):
                before = after = loss = 0
                for order in permutations(edges):
                    a = (x & ~s) | sum(order[:j])
                    h = sum(w*int(not b and bool(a & i))
                            for w, b, i in zip(weights, heavy_values[a], (4, 32)))
                    before += h + sum(w*y[a] for w, y in zip(weights[2:], Y))
                    after += h + sum(w*row[1][a] for w, row in zip(weights[2:], changes))
                    loss += sum(w*row[2][a] for w, row in zip(weights[2:], changes))
                assert 0 <= loss <= 6*sum(weights[3:])
                assert before-after == loss + 2*j*z
                stats["affine identities"] += 1


if __name__ == "__main__":
    pairs()
    marks()
    weak_event()
    mixtures()
    assert all(stats[k] > 0 for k in ("partial survival", "drops", "falls", "charged rises"))
    for key, value in sorted(stats.items()):
        print(key, value)
