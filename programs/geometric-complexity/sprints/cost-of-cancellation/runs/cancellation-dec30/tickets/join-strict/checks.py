"""Exact checks for the two-mode lower-bound notes. Standard library only."""
from itertools import combinations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def winners(rows):
    scores = dict(rows)
    best = max(scores.values())
    return best, {k for k, v in scores.items() if v == best}


def ray_tests():
    # A positive and a negative entry cannot cancel on all triples if
    # their incidence sets are distinct. Properness rules out nonzero constants.
    pairs = 0
    for d in range(4, 33):
        triples = [{i, (i + 1) % d, i + d} for i in range(d)]
        incidence = [{i for i, row in enumerate(triples) if j in row}
                     for j in range(2*d)]
        assert all(0 < len(a) < d for a in incidence)
        for a, b in combinations(incidence, 2):
            assert a != b
            pairs += 1
    # A nontrapezoid whose facet rays fail the sign test.
    polygon = [(0, 0), (2, 0), (3, 2), (0, 1)]
    normals = [(-1, 0), (0, -1), (2, -1), (-1, 3)]
    rays = []
    for n in normals:
        h, face = winners((x, dot(x, n)) for x in polygon)
        assert len(face) == 2
        rays.append((*n, -h))
    assert all(a*d != b*c for (a, b), (c, d) in combinations(normals, 2))
    assert [dot(r, (0, -4, 1)) for r in rays] == [0, 4, 0, -15]
    return pairs


SQUARE = tuple(x for x in product((0, 1), repeat=4)
               if all(x[i]+x[i-1] <= 1 for i in range(4)))


def square(w):
    pairs = (0, 1)
    sums = [sum(max(0, w[i]) for i in range(j, 4, 2)) for j in pairs]
    labels = set()
    for j in pairs:
        if sums[j] != max(sums):
            continue
        choices = [((0, 1) if a == 0 else (int(a > 0),)) if i % 2 == j else (0,)
                   for i, a in enumerate(w)]
        labels.update(product(*choices))
    strict = sum(a != 0 for a in w) + (sums[0] != sums[1])
    return max(sums), labels, strict


def mode(prices):
    results = [square(w) for w in prices]
    values = sum(z[0] for z in results)
    labels = set(product(*(z[1] for z in results)))
    direct = winners((word, sum(dot(a, w) for a, w in zip(word, prices, strict=True)))
                     for word in product(SQUARE, repeat=len(prices)))
    assert (values, labels) == direct
    return values, labels, sum(z[2] for z in results)


def check_squares():
    assert len(SQUARE) == 7
    grid = tuple(product((-1, 0, 1), repeat=4))
    count = tied = saturated = 0
    maxlabels = 0
    for k, l in ((1, 1), (2, 3), (0, 2)):
        tests = product(grid, repeat=2) if (k, l) == (1, 1) else (
            (grid[i], grid[(17*i+9) % len(grid)]) for i in range(81))
        for a, b in tests:
            left = tuple(a[i:]+a[:i] for i in range(k))
            right = tuple(b[i:]+b[:i] for i in range(l))
            x, xs, c = mode(left)
            y, ys, d = mode(right)
            # Three additional vertices may couple the two modes and the offset.
            u = left[0][0] if k else 0
            v = right[0][0] if l else 0
            for t in (x-y-1, x-y, x-y+1):
                value = max(x, t+y)
                labels = ({(0, w) for w in xs if value == x}
                          | {(1, w) for w in ys if value == t+y})
                scores = (0, u - 2*v + t, 3*v - u - t)
                best, adds = winners(enumerate(scores))
                actual = {(mode_id, word, j) for mode_id, word in labels for j in adds}
                probe = winners(((i, word, j), val + scores[j])
                                for i, val, words in ((0, x, xs), (1, t+y, ys))
                                for word in words for j in range(3))
                assert (value+best, actual) == probe
                assert {z[0] for z in labels} == ({0, 1} if t == x-y
                                                  else {int(t > x-y)})
                maxlabels = max(maxlabels, len(labels))
                tied += t == x-y
                count += 1
                saturated += c + d + (t != x-y) == 5*(k+l)+1
    assert saturated > 0
    x, xs, _ = mode(((0,)*4,)*2)
    y, ys, _ = mode(((0,)*4,)*3)
    assert x == y == 0 and len(xs)+len(ys) == 7**2+7**3
    return count, tied, saturated, max(maxlabels, len(xs)+len(ys))


def fold(m, prices, track=True):
    a, b = prices
    history, offset = [], 0
    while m > 1:
        c = m-1
        gain = a + c*b
        history.append((c, gain))
        z = max(0, gain)
        a -= 2*z
        offset += c*z
        m = (m+1)//2
    if not track:
        return offset, set(), tuple(g for _, g in history)
    labels = {0}
    for c, gain in reversed(history):
        labels = ({i for i in labels if gain <= 0}
                  | {c-i for i in labels if gain >= 0})
    return offset, labels, tuple(g for _, g in history)


def check_stars():
    cases = ties = 0
    for m in range(2, 66):
        for a, b in product(range(-4, 5), repeat=2):
            score, labels, tests = fold(m, (a, b))
            assert (score, labels) == winners((i, i*a+i*i*b) for i in range(m))
            assert len(tests) == (m-1).bit_length()
            cases += 1
            ties += len(labels) > 1
        assert all(fold(m, (2*i, -1))[1] == {i} for i in range(m))
    return cases, ties


def perturbed_stars():
    count = ties = 0
    for k in range(3, 11):
        m = 2**k
        points = [(i, i*i+(i == m-1)) for i in range(m)]
        slopes = [b[1]-a[1] for a, b in zip(points, points[1:])]
        assert all(a < b for a, b in zip(slopes, slopes[1:]))
        assert points[-1][1] % (m-1)
        prices = list(product(range(-3, 4), repeat=2))
        prices += [(s, -1) for s in slopes] + [(-points[-1][1], m-1)]
        for v in prices:
            h, labels, tests = fold(m-1, v)
            extra = dot(v, points[-1])
            actual = (labels if h >= extra else set()) | ({m-1} if h <= extra else set())
            assert len(tests) == k
            assert (max(h, extra), actual) == winners((i, dot(v, p))
                                                      for i, p in enumerate(points))
            count += 1
            ties += len(actual) > 1
    return count, ties


def histories():
    # At each prefix either one or both signs of the last test survive.
    # With overlapping neighbors every such set of strict words is connected.
    ok = skipped = 0
    for r in range(4):
        words = range(1 << r)
        for allowed in product((1, 2, 3), repeat=len(words)):
            if any(not allowed[x] & allowed[x ^ (1 << i)]
                   for x in words for i in range(r)):
                skipped += 1
                continue
            full = {2*x+b for x in words for b in range(2) if allowed[x] & (1 << b)}
            seen = {min(full)}
            while True:
                more = full & {x ^ (1 << i) for x in seen for i in range(r+1)}
                if more <= seen:
                    break
                seen |= more
            assert seen == full
            if 3 not in allowed:
                assert len(set(allowed)) == 1
            ok += 1
    # The two versions of a segment attain exactly one strict test on ties
    # apart from the homogeneous origin. The last maximum in the second
    # version ties everywhere on the surface but matters elsewhere.
    for t, v in product(range(-5, 6), repeat=2):
        u, w = max(0, t), max(0, t+v)
        h = t+max(0, v)
        assert max(u, w) == max(0, h)
        if not h:
            assert (v != 0) == sum(x != 0 for x in (t, t+v, u-w))
            assert u == w
    return ok, skipped


def switched(k, u, v, t):
    # The shared fold really receives different variables at opposite rays.
    a = max(t, 0)
    x, y = (u[i]-v[i]+t for i in range(2))
    w = (u[0]+a-max(x, 0), u[1]+a-max(y, 0))
    p, q = max(0, -max(x, y)), max(0, min(x, y))
    h, _, hw = fold(2**k, w, track=(k <= 5))
    f, fs, hu = fold(2**k, u, track=(k <= 5))
    g, gs, hv = fold(2**k, v, track=(k <= 5))
    left, right = f-p, t+g-q
    tests = (t, x, y, x-y, -max(x, y), min(x, y), left-right,
             a+h-max(left, right)) + hw + hu + hv
    assert len(tests) == 3*k+8
    assert max(a+h, left, right) == max(f, t+g)
    labels = {(0, j) for j in fs if f >= t+g} | {(1, j) for j in gs if f <= t+g}
    return labels, tests


def check_switched():
    trials = ties = 0
    for k in range(1, 6):
        m = 2**k
        for u, v in product(product(range(-2, 3), repeat=2), repeat=2):
            a = [(0, j) for j in range(m)]
            b = [(1, j) for j in range(m)]
            left = {key: key[1]*u[0]+key[1]**2*u[1] for key in a}
            right = {key: key[1]*v[0]+key[1]**2*v[1] for key in b}
            seam = max(left.values())-max(right.values())
            for t in (seam-1, seam, seam+1, -m*m*9, 0, m*m*9):
                labels, _ = switched(k, u, v, t)
                _, ref = winners(left | {key: val+t for key, val in right.items()})
                assert labels == ref
                trials += 1
                ties += len(labels) > 1
    for k in range(1, 41):
        y = (0, 0)
        _, neg = switched(k, y, y, -1)
        _, pos = switched(k, y, y, 1)
        assert sum(a != 0 and b != 0 for a, b in zip(neg, pos, strict=True)) == 6
        e = (1, 0)
        for u, v in ((e, y), (y, e), (e, e)):
            m = 2**k
            _, lo = switched(k, u, v, -4*m*m)
            _, hi = switched(k, u, v, 4*m*m)
            assert lo[8:8+k] == fold(m, u, track=False)[2]
            assert hi[8:8+k] == fold(m, v, track=False)[2]
    return trials, ties


if __name__ == "__main__":
    print("Distinct ray incidence pairs:", ray_tests())
    print("Square probes, mode ties, full strict charges, largest tie:", check_squares())
    print("Star probes, label ties:", check_stars())
    print("Perturbed star probes, label ties:", perturbed_stars())
    print("History families, excluded by opposite contacts:", histories())
    print("Switched probes, label ties:", check_switched())
