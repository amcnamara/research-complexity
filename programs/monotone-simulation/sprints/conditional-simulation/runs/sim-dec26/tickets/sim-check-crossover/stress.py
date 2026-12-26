"""Exact checks on four bits. Python 3.10+ with assertions enabled.

Group all possible sources of a complete suffix record directly. No decoder
or prefix offset is used to form the groups. Also integrate over the whole
density interval, keeping the pivot marks separate from the suffix score.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from math import comb

BITS = (1, 2, 4, 8)
WORDS = range(16)
LO, HI = F(5, 32), F(7, 32)
counts = Counter()


def sub(m):
    return (v for v in WORDS if v & ~m == 0)


def prefix(case, x):
    if case == "and":
        return int(x & 3 == 3)
    if case == "copy":
        return 2 * int(bool(x & 1)) + int(bool(x & 2))
    # Repeating a guard leaves indices 2 through 5 unreachable.
    a = int(x & 3 == 3)
    c = int(x & 12 == 12 or (not a and bool(x & 2)))
    return 6 * a + c


def guard(t, history):
    # Each integer specifies the set of bits of one term (or clause).
    a, b = t & 2, t & 1
    if not history:
        if not (a or b):
            return False, [0]
        return False, ([] if a else [1]) + ([] if b else [2])
    if len(history) == 1:
        return True, [5, 10] + ([9] if history[0] else [])
    return False, [3, 12] + ([] if history[1] else [6, 9])


def run(t, r, free, fixed, x):
    """Query live bits in complete blocks and retain all observed answers."""
    image = fixed
    known = fixed
    history, record = [], []
    for _ in range(r):
        dual, terms = guard(t, history)
        blocks = []
        while True:
            wanted = ~known if dual else known
            if any(not u & (free | ~wanted) for u in terms):
                answer = 1
                break
            term = next((u for u in terms if not u & ~free & ~wanted), None)
            if term is None:
                answer = 0
                break
            block = term & free
            assert block and block.bit_count() <= 2
            positions = [i for i in BITS if term & i]
            blocks.append(tuple((j, int(bool(x & i))) for j, i in enumerate(positions)
                                if i & block))
            if not dual:
                image |= block
            known |= block & x
            free ^= block
        history.append(answer ^ dual)
        record.append(tuple(blocks))
    return (free, image), (tuple(history), tuple(record))


@cache
def integral(i, j):
    """Uniform average of p^i (1-p)^j on [LO,HI]."""
    def power(n):
        return (HI**(n+1) - LO**(n+1)) / ((HI-LO)*(n+1))
    return sum((-1)**s * comb(j, s) * power(i+s) for s in range(j+1))


def mass(x, mask):
    k = (x & mask).bit_count()
    return integral(k, mask.bit_count()-k)


def signed(t, ans, x):
    # Each frozen continuation is positive. Its inputs can be unread.
    return int(bool((x & 4 and not (t & 1)) or x & 9 == 9 or
                    (ans and not ans[-1] and x & 2)))


def updates(transcript):
    # Check the per-step charge even on paths that simultaneous marks miss.
    for x in WORDS:
        pivots = sum(i for i in BITS if transcript[x] != transcript[x ^ i])
        for attempt in WORDS:
            k = attempt.bit_count()
            bound = (attempt & pivots).bit_count() + k * (k-1)
            for y in (x | attempt, x & ~attempt):
                assert int(transcript[y] != transcript[x]) <= bound
                counts["update charges"] += 1


def endpoint_law():
    # Exact law of the union of 16 independent sparse attempt sets.
    s, den = len(BITS)**2, 1024
    weights = [(den-1)**(4-i.bit_count()) for i in WORDS]
    state = {0: 1}
    for _ in range(s):
        after = Counter()
        for m, weight in state.items():
            for i in WORDS:
                after[m | i] += weight * weights[i]
        state = after
    off = (den-1)**s
    on = den**s - off
    for m in WORDS:
        k = m.bit_count()
        assert state[m] == on**k * off**(4-k)
    assert F(s, den) <= F(on, off)


def audit(case, r):
    rank = {x: prefix(case, x) for x in WORDS}
    full = {x: (rank[x], run(rank[x], r, 0, x, x)[1][0]) for x in WORDS}
    updates(full)
    out = {x: signed(*full[x], x) for x in WORDS}
    fibers = defaultdict(dict)
    # The first retention stresses selection. The second tests the code bound.
    for theta in (F(1, 2), F(1, 8192)):
        abs_score = length = size = pivots = budget = 0
        for live in WORDS:
            pr = theta**live.bit_count() * (1-theta)**(4-live.bit_count())
            for fixed in sub(15 ^ live):
                cube = [fixed | a for a in sub(live)]
                lo, hi = rank[fixed], rank[fixed | live]
                choices = range(lo, hi+1)
                K = len(choices)
                assert all(rank[x] in choices for x in cube)
                heights = []
                reads = {}
                for t in choices:
                    paths = {}
                    for x in cube:
                        image, record = run(t, r, live, fixed, x)
                        left, ones = image
                        assert left & ~live == 0 and ones & ~live == fixed
                        assert record[0] == run(t, r, 0, x, x)[1][0]
                        assert lo <= rank[ones] <= hi
                        assert record[0] == full[x][1] or t != rank[x]
                        reads[t, x] = live ^ left
                        paths[image, record] = reads[t, x].bit_count()
                    key = max(paths, key=paths.get)
                    heights.append(paths[key])
                    if paths[key]:
                        source = (live, fixed, K)
                        assert fibers[key].setdefault(t, source) == source
                        if theta == F(1, 2) and t not in {rank[x] for x in cube}:
                            counts["unattained with queries"] += 1
                H = max(heights)
                w = pr * mass(fixed, 15 ^ live)
                size += w * K
                length += w * H
                budget += w * sum(8**h for h in heights if h) / (4**r * K*(K+1))
                selected = {x: reads[rank[x], x] for x in cube}
                u = {x: sum(i for i in BITS if i & live and rank[x] != rank[x ^ i])
                     for x in cube}
                q = {x: u[x] | selected[x] for x in cube}
                centered = gradient = 0
                for x in cube:
                    for i in BITS:
                        if i & live:
                            if theta == F(1, 2) and (selected[x] ^ selected[x ^ i]) & i:
                                counts["unstable before merge"] += 1
                            assert not (q[x] ^ q[x ^ i]) & i
                            assert full[x] == full[x ^ i] or q[x] & i
                    if theta == F(1, 2) and any(full[y] != full[x] and not (x ^ y) & q[x]
                                                 for y in cube):
                        counts["no path certificate"] += 1
                    a = x.bit_count()
                    m0, m1, m2 = (integral(a+j, 4-a) for j in range(3))
                    k, b = selected[x].bit_count(), (selected[x] & x).bit_count()
                    # With at most four reads, b-kp has constant sign on I.
                    abs_score += pr * abs(b * m0 - k * m1)
                    pivots += pr * m0 * u[x].bit_count()
                    centered += out[x] * ((x & q[x]).bit_count()*m0 - q[x].bit_count()*m1)
                    gradient += (m1-m2)*sum(out[x | i] - out[x & ~i] for i in BITS if q[x] & i)
                assert centered == gradient
                counts["integrated subcubes"] += 1
        assert 4*abs_score**2 <= length*size
        assert size-1 <= theta * max(rank.values()) / ((HI-LO)*(1-theta))
        assert pivots <= theta * max(rank.values()) / (HI-LO)
        if theta == F(1, 8192):
            assert budget <= F(2, 3)
            assert length <= r + size + budget
        if r == 0:
            assert abs_score == length == budget == 0
    for ((_, image), _), group in fibers.items():
        counts["fibers"] += 1
        counts["multi-source fibers"] += len(group) > 1
        assert all(abs(t-rank[image]) < K for t, (_, _, K) in group.items())
        for B in range(max(rank.values())+1):
            assert sum(K <= B+1 for _, _, K in group.values()) <= 2*B+1
        assert sum(F(1, K*(K+1)) for _, _, K in group.values()) <= 2


if __name__ == "__main__":
    endpoint_law()
    audit("and", 0)
    for name in ("copy", "gaps"):
        for remaining in (1, 2, 3):
            audit(name, remaining)
    assert counts["unstable before merge"] and counts["multi-source fibers"]
    assert counts["unattained with queries"] and counts["no path certificate"]
    for label, count in sorted(counts.items()):
        print(label, count)
