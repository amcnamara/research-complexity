"""Small exact checks for splice.md and control.md, standard library only."""
from functools import cache
from itertools import combinations, product
from random import Random

# GF(32), polynomial basis modulo z^5 + z^2 + 1.
Q = 32
FIELD = range(Q)


@cache
def mul(x, y):
    v = 0
    while y:
        if y & 1:
            v ^= x
        x <<= 1
        if x >= Q:
            x ^= 0b100101
        y >>= 1
    return v


INV = [0] + [next(y for y in FIELD if mul(x, y) == 1) for x in range(1, Q)]


@cache
def matrix_row(points, z):
    weights = []
    for x in points:
        v = 1
        for y in points:
            if x != y:
                v = mul(v, mul(z ^ y, INV[x ^ y]))
        weights.append(v)
    return tuple(weights)


def linear(row, values):
    answer = 0
    for a, b in zip(row, values, strict=True):
        answer ^= mul(a, b)
    return answer


@cache
def word(u):
    d = len(u)
    points = tuple(range(d))
    assert 10*d <= Q
    return tuple(linear(matrix_row(points, z), u) for z in range(d, 10*d))


def message(labels, subset, d):
    points = tuple(i+d for i in subset)
    values = tuple(next(iter(labels[i])) for i in subset)
    return tuple(linear(matrix_row(points, j), values) for j in range(d))


def eligible(u, w, holes):
    return all(x in row and h <= {x} for x, row, h in zip(u, w, holes, strict=True))


def matches(u, labels, area):
    c = word(u)
    return all(len(labels[i]) > 1 or c[i] in labels[i] for i in area)


def local(w, holes, labels, area, extra=()):
    """The all-subsets test, skipping any choice with a multiple label."""
    d = len(w)
    if any(not labels[i] for i in area):
        return False
    singles = [i for i in area if len(labels[i]) == 1]
    for subset in combinations(singles, d):
        u = message(labels, subset, d)
        if not eligible(u, w, holes) or not matches(u, labels, area):
            return False
        if word(u)[8*d:8*d+len(extra)] != extra:
            return False
    return True


def trials():
    """Enumerate eligibility directly as an independent reference for two rows."""
    d = 2
    a, b = set(range(4*d)), set(range(4*d, 8*d))
    both = a | b
    shared = set(range(2*d))
    rng = Random(9643)
    stats = [0, 0, 0]
    for trial in range(900):
        u = tuple(rng.choices(FIELD, k=d))
        v = tuple(rng.choices(FIELD, k=d))
        w = [{x} for x in u]
        holes = [{x} for x in u]
        labels = [{x} for x in word(u)[:8*d]]
        if trial % 3:
            holes[rng.randrange(d)] = set()
            for i in range(d):
                w[i].add(v[i])
        if trial % 5 == 2:
            holes[0] = {u[0], u[0] ^ 1}
        if trial % 5 == 3:
            w[1].discard(u[1])
        if trial % 7 == 4:
            w[0] = {0, 1, 2}
        if trial % 4 == 1:
            for j in b:
                labels[j] = {word(v)[j]}
        if trial % 17 == 0:
            labels[0] = set()
        for j in rng.sample(range(8*d), trial % (d+2)):
            labels[j] = {0, 1}
        ready = all(labels)
        bypass = (any(len(row) >= 3 for row in w) or
                  sum(len(row) > 1 for row in labels) > d)
        direct = ready and (bypass or any(
            eligible(z, w, holes) and matches(z, labels, both) for z in product(*w)))
        full = any(not h for h in holes)
        signed_main = False
        if all(len(h) == 1 for h in holes):
            z = tuple(next(iter(h)) for h in holes)
            signed_main = eligible(z, w, holes) and matches(z, labels, a) and matches(z, labels, b)
        signed = ready and (bypass or signed_main or (full and local(w, holes, labels, both)))
        join = ready and (bypass or (local(w, holes, labels, a) and
                                    local(w, holes, labels, b | shared)))
        assert signed == direct == join
        stats[0 if not direct else 1 if bypass else 2] += 1
    assert all(stats)
    print("Two rows, rejections / bypasses / main positives", stats)


def sharp():
    """Nonzero differences suffice by linearity. Check every d <= 3."""
    for d in range(1, 4):
        profiles = set()
        for u in product(FIELD, repeat=d):
            if any(u):
                c = word(u)
                assert c.count(0) + u.count(0) < d
                a = d - u.count(0)
                first = next((j for j, x in enumerate(c[8*d:]) if x), d)
                for k in range(2*d+1):
                    b = k - c[:k].count(0)
                    if b <= d:
                        profiles.add((k, a + b, first))
        pairs = 0
        for k in range(2*d+1):
            for h in range(3*d+1):
                e = max(0, min(d - max(0, k-d), h-k))
                # A collision must be affordable and zero at each extra point.
                needed = max((i+1 for j, cost, i in profiles
                              if k == j and cost <= h), default=0)
                assert e == needed, (d, k, h, e, needed)
                pairs += 1
        print(f"d={d}: {Q**d-1} word differences, {pairs} interval/overlap pairs")


def varying_cuts():
    """All ordered pairs up to orientation for two different constant words."""
    full = (1 << 8) - 1
    cuts = []
    for p in range(full+1):
        if 3 <= p.bit_count() <= 6:
            for b in [0] + [1 << i for i in range(8) if p & (1 << i)]:
                cuts.append((p, (full ^ p) | b))
    covered = missing = 0
    for p, _ in cuts:
        for s, q in cuts:
            if p.bit_count() > s.bit_count():
                continue
            # Labels of two distinct constant words differ everywhere.
            assert p.bit_count() + q.bit_count() <= 9
            if p | q == full:
                assert (p & q).bit_count() <= 1
                assert p & ~q and q & ~p
                covered += 1
            else:
                missing += 1
    print("Varying cuts, missing / covered", missing, covered)


def positive_and_negative_controls():
    d = 2
    a, b = set(range(4*d)), set(range(4*d, 8*d))
    # Agree on one shared point, differ on two more, so three shared
    # positions can leave two local matches without a global one.
    u, v = (0, 0), (d, d ^ 1)
    assert word(v)[0] == 0 and word(v)[1] and word(v)[2]
    w = [{x, y} for x, y in zip(u, v, strict=True)]
    holes = [set(), set()]
    labels = [{word(u if i in a else v)[i]} for i in range(8*d)]
    for i in (1, 2):
        labels[i].add(word(v)[i])
    assert local(w, holes, labels, a) and local(w, holes, labels, b | {0, 1, 2})
    assert not local(w, holes, labels, b | {0, 1, 2, 3})
    assert not local(w, holes, labels, a | b)
    assert not any(matches(z, labels, a | b) for z in product(*w))

    # Each occurrence of a negative literal can be individually essential.
    # The two halves have separate witnesses from their row rails T.
    count = 0
    for i, j in product(range(d), FIELD):
        u = tuple(j if t == i else 0 for t in range(d))
        v = tuple(j ^ 1 if t == i else 0 for t in range(d))
        w = [{x, y} for x, y in zip(u, v, strict=True)]
        holes = [set() if t == i else {0} for t in range(d)]
        labels = [{word(u if t in a else v)[t]} for t in range(8*d)]
        assert not all(row & h for row, h in zip(w, holes, strict=True))
        assert all((row & h) or (t == i and j in row)
                   for t, (row, h) in enumerate(zip(w, holes, strict=True)))
        assert eligible(u, w, holes) and eligible(v, w, holes)
        assert matches(u, labels, a) and matches(v, labels, b)
        assert not any(matches(z, labels, a | b) for z in product(*w))
        count += 1
    print("One fewer shared check fails, individual literal deletions", count)


def ranks():
    checks = 0
    for n in range(1, 8):
        for s in (1, 2):
            for j in range(1, s+1):
                candidates = [x for x in range(n) if x >= j-1 and n-x-1 >= s-j]
                assert len(candidates) == max(0, n-s+1)
                checks += 1
    print("Rank tests on ordered lists", checks)


if __name__ == "__main__":
    trials()
    varying_cuts()
    positive_and_negative_controls()
    ranks()
    sharp()
