"""Finite stress tests for the adaptive-width return argument. Python 3.12+."""
from collections import Counter
from itertools import pairwise, product
from math import isqrt


def ceildiv(x, y):
    return (x + y - 1) // y


def subset_width(ambient, count):
    # binom(m,b) <= (e m/b)^b, rounded upwards with e < 3
    return (ceildiv(3 * ambient, count) - 1).bit_length()


def budgets():
    """Use a different worst sampled price at every machine index."""
    C = 256
    schedules = entries = samples = slow = wide = 0
    for inv, L in ((9, 384), (16, 384), (9, 512), (9, 640)):
        n, d = inv * L, 4 * inv
        B, Z = 1 << (n - 1), L << L
        Q = 1 << ((Z.bit_length() - 1) // 2 - 8)
        limit = isqrt(Q * Q // n)
        for t in ((2*C)**13 - 1, (4*C)**13, limit):
            assert t <= limit
            H = Q * (Q // t)
            assert Q*Q <= 2*t*H and n*t <= 2*H and t*H <= Q*Q
            m = ceildiv(32*Z, H)
            assert 32*Z <= m*H <= 33*Z
            lost, price = (n+1)*H, 256*n*n*ceildiv(B, H)
            fresh, conflicts = H - d*(H//Q)**2, 1
            for i in range(1, n+1):
                j = C*i
                if j**13 > t:
                    break
                entries += 1
                R, D = B*t//j**12, B*H//j**10
                assert B < R <= D
                worst_bits = worst_lost = max_v = 0
                for p in sorted({0, B-1, B, 3*B, R//3, R-1, R}):
                    assert p <= R
                    samples += 1
                    a = 1 + p//B
                    ell = (2*a - 1).bit_length()
                    W = j**4 * a * H
                    V = j**3 * W
                    copies = V//H
                    r = ceildiv(B, j**14 * a * ell)
                    u = ceildiv(H, j**4)
                    s = H//(j**4 * ell)
                    assert s > 1 and u > 2 and r*j**14*a*ell <= 2*B
                    assert copies == j**7*a and copies*j**5 <= 2*t
                    assert V*j**5 <= 2*Q*Q and p*H*j**4 <= B*W
                    assert copies*n*p*j**9 <= 2*B*W
                    assert copies*D*j**7 <= B*W
                    assert 2*i*W + 256*n*(1+V//Q) <= V//16
                    assert 7*V//8 - d*(V//Q)**2//2 >= 3*V//4
                    assert m*(W+2) <= r and m*(W+1)*W <= D
                    assert W <= 2*j**8*a*ell*s
                    max_v = max(max_v, V)
                    visits = 1 + 2*p//W
                    discard = 2*p*H//W + 256*(Z + Q*(visits+ceildiv(B,V)))
                    worst_lost = max(worst_lost, discard)
                    read_bits = 256*n*visits
                    span_bits = 64*i*(W + visits + 4*D//W)
                    outside = (2*r+1)*(i + subset_width(p+1+2*W, 2*r+1))
                    inside = 256*n + 32*i*(1+2*u) + s*(i + subset_width(W, s))
                    bits = copies*(read_bits + span_bits + outside) + (B//H)*inside
                    worst_bits = max(worst_bits, bits)
                    if t == limit and i == 1:
                        # Two wasteful estimates, illustrating where bounds
                        # fail. These are not lower bounds on actual prices.
                        if p == 0:
                            fixed_copies = (Q*Q//j**8)*j**3//H
                            assert fixed_copies * r > B
                            wide += 1
                        if p == R-1:
                            assert copies * (p//W) * u > B
                            slow += 1
                fresh -= 3*d*(H//Q)*(max_v//Q)
                conflicts += max_v//H
                price += worst_bits
                lost += worst_lost
            assert 4*fresh >= 3*H and B//(2*H) >= m*conflicts
            assert 128*price < B and 4*lost < B
            schedules += 1
    print("schedules, indices, reads, fixed-width and overcount controls",
          schedules, entries, samples, wide, slow)

def head_path(w):
    # The least used read shift has the most early clipped crossings.
    read = list(range(2*w)) + list(range(2*w-2, w-1, -1))
    post = [w] + [w-1, w] * w + list(range(w+1, 2*w+2))
    for _ in range(3):
        post += list(range(2*w, -3, -1)) + list(range(-1, 2*w+2))
    # Allow stationary edits in the return and excursions out of the span.
    return read, [x for x in post for _ in range(2)]


def grid(read, steps, w, goal, totals):
    inside = range(min(read)+1, max(read)+1)
    counts = Counter()
    for stop, (x, y) in enumerate(steps, 1):
        e = max(x, y)
        if x != y and e in inside and counts[e] < w:
            counts[e] += 1
        if counts.total() == goal:
            break
    a = Counter(max(x, y) % w for x, y in pairwise(read) if x != y)
    b = Counter()
    for e, value in counts.items():
        b[e % w] += value
    cheap = min(range(w), key=lambda i: (a[i], i))
    totals["bad cheapest shift"] += w*b[cheap] > 2*b.total()
    good = [i for i in range(w)
            if w*a[i] <= 2*a.total() and w*b[i] <= 2*b.total()]
    assert good
    return good[0], stop


def audit(read, steps, w, shift, provisional, goal, marked, mode, u, need, totals):
    """Recompute both targets. Differences are relative to a prior tape."""
    def tile(x):
        return (x-shift)//w

    def cells(t):
        return range(shift + w*t, shift + w*(t+1))

    tiles = set(map(tile, read))
    dense = {t for t in tiles if len(marked.intersection(cells(t))) > 1}
    diff = set(marked)
    frozen = {t: 0 for t in tiles - dense}
    edges, local = Counter(), Counter()
    paid = set()
    first = second = None
    for end, (x, y) in enumerate(steps, 1):
        region = tile(x)
        e = max(x, y)
        moving = x != y
        if moving and min(read) < e <= max(read) and edges[e] < w:
            edges[e] += 1
        if moving and region in dense and tile(y) == region:
            local[e] += 1
            for z in (e-1, e):
                if z in marked and tile(z-1) == tile(z+1) and min(local[z], local[z+1]) >= u:
                    paid.add(z)
        if region in tiles:
            if mode == "hold" and not moving and end > 4*w:
                diff.discard(x)
            elif mode == "move" and moving and end > 12*w:
                diff.discard(x)
            elif mode == "flip" and moving:
                diff.symmetric_difference_update([x])
            if region in dense and len(diff.intersection(cells(region))) <= 1:
                dense.remove(region)
                frozen[region] = end
                totals["clear on move" if moving else "clear on hold"] += 1
        if first is None and edges.total() == goal:
            first = end
        if second is None and len(paid) >= need:
            second = end
        if first and second:
            break

    totals["observations"] += 1
    totals["halt short"] += not (first and second)
    totals["tie"] += bool(first and first == second)
    span_case = first is None or (second and second <= first)
    if span_case:
        assert end == provisional and edges.total() <= goal
        assert w * sum(v for e, v in edges.items() if e % w == shift) <= 2*edges.total()
        totals["span records"] += 1
    else:
        assert len(paid) <= need + 1
        totals["site records"] += 1

    # Independently truncate each edge history at its tile's own stop.
    actual, events = set(), []
    for t in tiles:
        xs = cells(t)
        cut = frozen.get(t, end)
        c = Counter(max(x, y) for x, y in steps[:cut] if x != y and x in xs and y in xs)
        eligible = {z for z in marked.intersection(xs) if min(c[z], c[z+1]) >= u}
        actual.update(eligible)
        low = [e for e in xs[1:] if c[e] < u]
        interior = range(low[0], low[-1]) if len(low) >= 2 else range(0)
        fringe = {xs.start, xs.stop-1}
        if low:
            fringe.update((low[0]-1, low[-1]))
        exterior = marked.intersection(xs).difference(interior)
        assert exterior - fringe <= eligible
        entries = int(steps[0][0] in interior)
        entries += sum(x not in interior and y in interior for x, y in steps[:cut])
        assert entries <= 1 + 2*u
        for z in eligible:
            times = [k for k, (x, y) in enumerate(steps[:cut], 1) if x == z != y]
            assert len(times) >= u and times[u-2] < cut
            events.extend((k, z) for k in times[:u-1])
    assert actual == paid
    if first and second:
        q = u-1
        ordered = sorted(events)
        assert len(set(k for k, _ in ordered)) == len(ordered) == len(paid)*q
        k = len(ordered)//4
        used = Counter(z for _, z in ordered[:k])
        left = {z for z in paid if 2*used[z] < q}
        assert 2*len(left) >= len(paid)
        # At least k actual moves, including arbitrarily placed pauses.
        before = sum(x != y for x, y in steps[:end])
        assert before >= len(ordered)
        for z in left:
            if tile(z) in frozen:
                stop = frozen[tile(z)]
                assert sum(x != y for x, y in steps[:stop]) > k
        totals["paid after quarter"] += len(left)


def observers():
    totals = Counter()
    for w in (3, 4, 5):
        read, path = head_path(w)
        assert read[-1] == path[0]
        steps = list(pairwise(path))
        for goal in (2, 2*w, 4*w, 2*len(steps)):
            shift, provisional = grid(read, steps, w, goal, totals)
            for mask, mode, u, need in product(
                    range(16), ("stable", "hold", "move", "flip"), (2, 3), (2, 4)):
                # A fixed nonblank preparation, sampled periodic marker words.
                old = {x for x in set(read) if x % 5 in (1, 4)}
                marker = {x for x in set(read) if mask >> (x % 4) & 1}
                audit(read, steps, w, shift, provisional, goal, marker ^ old,
                      mode, u, need, totals)
    print("observations", dict(totals))
    assert min(totals.values()) > 0


if __name__ == "__main__":
    observers()
    budgets()
