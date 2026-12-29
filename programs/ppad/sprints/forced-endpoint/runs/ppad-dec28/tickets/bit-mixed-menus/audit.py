"""Exact finite controls for the quadratic print and the affine-mask payment.

replay.sh supplies the pinned prefix layout and table builder. The readouts
below are fixed example menus on these prints. No graph search is performed.
"""
from collections import Counter
from itertools import product

from checks import apply, description, layout


D = 2
N = 1 << D
FULL = (1 << N) - 1
WORDS = tuple(range(FULL + 1))
POINTS = tuple(product(WORDS, repeat=2))
P, Z, T = layout(D, N)
M = 3 * len(P)
W = (M - 1).bit_length()
ROW = 2 * W + 4
LOC = [T[N+1+2*j] * ROW + 2 * W - D for j in range(N)]


def bit(x, i):
    return (x >> i) & 1


def parity(x):
    return x.bit_count() % 2


def colour(x, y):
    return parity(x & y)


def padded(row):
    names, table = row
    extra = tuple(i for i in range(2) if i not in names)[:2-len(names)]
    return names + extra, tuple(b for b in table for _ in range(1 << len(extra)))


def digits(x):
    return tuple(bit(x, i) for i in reversed(range(W)))


def printed(x, y):
    addresses = [2*bit(x, i)+bit(y, i) for i in range(N)]
    succ, pred = description(D, addresses)
    # Change just the array's fixed contents to the product of its two bits.
    for i in range(N):
        succ[Z[i]] = succ[P[i]] if i == 3 else ((), (0,))
    succ = list(map(padded, succ))
    pred = list(map(padded, pred))
    assert all(i != j and max(i, j) < M for (i, j), _ in succ + pred)
    raw = tuple(b for (i, j), table in succ + pred for b in digits(i)+digits(j)+table)
    assert len(raw) == 2*M*ROW
    prev = (0,)*M
    assert apply(pred, prev) == prev
    for i in range(len(P)):
        nxt = apply(succ, prev)
        assert apply(pred, nxt) == prev
        assert tuple(nxt[j] for j in P) == (1,)*(i+1)+(0,)*(len(P)-1-i)
        prev = nxt
    assert apply(pred, apply(succ, prev)) != prev
    assert prev[0] == colour(x, y)
    return raw


def check_prints():
    base = printed(0, 0)
    ans = {}
    for x, y in POINTS:
        raw = printed(x, y)
        expected = list(base)
        for i, pos in enumerate(LOC):
            expected[pos:pos+2] = bit(x, i), bit(y, i)
        assert raw == tuple(expected)
        ans[x, y] = sum(raw) % 2
    assert ans[0, 0] == ans[1, 1] and colour(0, 0) != colour(1, 1)
    print("width", M, "print", len(base), "points", len(ans),
          "colours", sorted(Counter(colour(*p) for p in POINTS).items()))
    return ans


def span(rows):
    masks = {0}
    for u in rows:
        masks |= {m ^ u for m in masks}
    return masks


def example(x, y, start, all_answer, singleton):
    # The ordinary tests are AND/OR gates. Once y is fixed at most one
    # x coordinate in total is needed by the ordinary list on any path.
    ans, affine, ordinary = [], [], []
    for kind in start:
        if kind == "A":
            u, v = (FULL, FULL) if not ans else (3 << (2*ans[-1]), 3)
            if singleton and affine:
                u = 1 << ans[-1]
            if len(affine) == 1 and start == "AAC":
                u, v = affine[0][:2]  # redundant equation
            b = parity((x & u) ^ (y & v))
            if not ans:
                assert b == all_answer[x, y] ^ all_answer[0, 0]
            affine.append((u, v, b))
        else:
            if not ordinary:
                i = ans[-1] if ans else 2
                b = bit(x, i) & bit(y, (i+1) % N)
                ordinary.append((i, b))
            else:
                b = bit(y, ans[-1]) | bit(y, 3)
                ordinary.append((None, b))
        ans.append(b)
    return tuple(ans), tuple(affine), tuple(ordinary)


def check_profile(start, all_answer, singleton=False):
    paths = {p: example(*p, start, all_answer, singleton) for p in POINTS}
    totals = Counter((paths[p][0], colour(*p)) for p in POINTS)
    errors = sum(min(totals[w, 0], totals[w, 1]) for w in {path[0] for path in paths.values()})
    # Joint probability space of uniform J, x, y. Here p=1/2, distance
    # threshold 1. We use the actual short lists directly, no tail estimate
    # for switching. Count with integer numerators in this space.
    radius = 1
    tail = sum(((y & live).bit_count() <= radius) for y, live in POINTS)
    coverage = Counter()
    multi = 0
    for path in set(paths.values()):
        _, affine, ordinary = path
        masks = span(u for u, _, _ in affine)
        queried = sum(1 << i for i, _ in ordinary if i is not None)
        assert queried.bit_count() <= radius
        rank = len(masks).bit_length()-1
        xs = {y: [x for x in WORDS if paths[x, y] == path] for y in WORDS}
        bill = 0
        for y, live in POINTS:
            allowed = [x for x in WORDS
                       if all(parity((x & u) ^ (y & v)) == b for u, v, b in affine)]
            assert len(allowed)*len(masks) in (0, len(WORDS))
            assert set(xs[y]) <= set(allowed)
            if min(((y ^ u) & live).bit_count() for u in masks) <= radius:
                bill += len(xs[y])
                continue
            # Verify one translation simultaneously for the entire path
            # with this y and J. Extra coordinates outside J stay fixed.
            free = live & ~queried
            shifts = [w for w in WORDS if w & ~free == 0 and parity(w & y)
                      and not any(parity(w & u) for u in masks)]
            w = min(shifts, key=int.bit_count)
            assert w.bit_count() <= rank+1
            for x in xs[y]:
                assert paths[x ^ w, y] == path
                assert colour(x ^ w, y) != colour(x, y)
                coverage[live] += 1
                multi += w.bit_count() > 1
        assert bill <= tail*len(WORDS)
    if singleton:
        # On just four pairs the span of all-ones and a singleton is
        # within one of every vector. The distance test becomes vacuous.
        assert not coverage and errors > 0
        print(start, "singleton mask, no certified pairs, best decoder errors", errors)
        return
    assert errors*2 >= max(coverage.values()) > 0
    assert multi
    print(start, "paths", len(set(paths.values())), "best decoder errors", errors,
          "max fixed-J coverage", max(coverage.values()), "long moves over all J", multi)


def check_depth_one():
    # On three pairs, audit the signed estimate over every affine bit and
    # every possible second AND of signed literals, chosen separately
    # on the two branches. Include the two query orders.
    pts = list(product(range(8), repeat=2))
    sign = [1-2*colour(*p) for p in pts]
    aff = [tuple(parity((x & a) ^ (y & b)) ^ c for x, y in pts)
           for a, b, c in product(range(8), range(8), range(2))]
    terms = [tuple(int(((x+8*y) & mask) == val) for x, y in pts)
             for mask, val in product(range(64), repeat=2) if val & ~mask == 0]
    def gain(query, region):
        return sum(abs(sum(sign[i] for i in region if query[i] == a)) for a in (0, 1))
    for first, second in [(aff, terms), (terms, aff)]:
        for query in first:
            for b in (0, 1):
                region = [i for i in range(len(pts)) if query[i] == b]
                # Factor two or three for the second reply and the first
                # branch's own charge, in units of the flat sign sum 8.
                cost = (1 if first is aff or b else 2) * (2 if second is aff else 3)
                assert all(gain(reply, region) <= 8*cost for reply in second)
    print("three-pair branch checks", 4*len(aff)*len(terms))


if __name__ == "__main__":
    values = check_prints()
    for sequence in ("AC", "ACAC", "CACA", "AAC"):
        check_profile(sequence, values)
    check_profile("ACAC", values, singleton=True)
    check_depth_one()
