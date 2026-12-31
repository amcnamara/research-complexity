"""Independent exact checks of segment contributions and two supplied payers."""

from fractions import Fraction as F
from itertools import combinations, permutations

N, D, M, R, T = 24, 8, 8, 4, 2
BITS = tuple(range(N))
# Index display coordinates by a singleton or sorted pair.
G = tuple(permutations(BITS, 2))


def add(*terms):
    out = {}
    for scale, v in terms:
        for key, value in v.items():
            out[key] = out.get(key, 0) + scale * value
    return {key: a for key, a in out.items() if a}


def dot(w, v):
    return sum(w.get(key, 0) * x for key, x in v.items())


def word(bits):
    return {key: 1 for d in (1, 2) for key in combinations(sorted(bits), d)}


def reading(mask, reg, y):
    """Evaluate on words of weight one and two, then recover the coefficients."""
    def value(bits):
        z = sum(i in bits for i in mask) - sum(1 << j for j, i in enumerate(reg) if i in bits)
        return z * z if y is None else z * (z + 1) // 2 - z * (y in bits)

    active = sorted((*mask, *reg, *((y,) if y is not None else ())))
    w = {(i,): value((i,)) for i in active}
    for i, j in combinations(active, 2):
        w[i, j] = value((i, j)) - w[i,] - w[j,]
    return w


def path(layout, masks, reverse):
    payload = layout[D:D + M]
    if reverse:
        payload = payload[::-1]
    for h, mask in enumerate(masks):
        start = D + M + R * h
        for y in (*payload, None):
            yield reading(mask, layout[start:start + R], y)


def coef(w, l, i):
    return w.get((l,), 0) + w.get(tuple(sorted((l, i))), 0)


def pooled():
    # Old Q has a zero vertex, two nonzero vertices on different data
    # pairs and an asymmetric vertex. At the default prefix (6,7), the
    # first vertex ties for minimum but can lose at the next start.
    old = [{(0, 1): 11}, {(6, 7): 17}, {(0,): -6, (4,): 4}, {}]
    bound = 2 ** (2 * R + 1)  # absolute coordinate bound for any raw reading
    width = 2 * bound * max(sum(map(abs, v.values())) for v in old)
    # All vertices are integral. This upper bound on every raw spread
    # also includes the target and both coordinates of every segment.
    spread = width + 2 * width * len(G) * bound + 2 * N * N * bound
    rows, cols = [], []
    for lid, layout in enumerate((BITS, BITS[::-1], BITS[3:] + BITS[:3])):
        before = layout[6:8]
        X = layout[:2]
        for h in range(T):
            for j, Y in zip((0, 2, M - 1), ((), layout[1:2], layout[2:4])):
                scale = (spread + 1) * 10 ** (lid + 3 * h + j)
                masks = [before] * h + [X] + [()] * (T - h - 1)
                start = list(path(layout, masks, lid == 1))
                masks[h] = Y
                end = list(path(layout, masks, lid == 1))
                # End probe {X[0]} gives a single hit even when Y is empty.
                upto = h * (M + 1) + j + 1
                w = {}
                for raw in start[:upto]:
                    w = add((scale, w), (1, raw))
                c = sum(scale ** t for t in range(j + 1))
                l, i = layout[D + M + R * h + 1], X[0]
                assert coef(w, l, i) == -c
                assert coef(end[h * (M + 1)], l, i) == 1
                q = min(old, key=lambda v: tuple(dot(raw, v) for raw in end))
                prefix = {}
                for raw in start[:h * (M + 1)]:
                    prefix = add((scale, prefix), (1, raw))
                assert dot(prefix, q) == min(dot(prefix, v) for v in old)
                # Segment settings in thirds, including fractional ties.
                setting = {}
                column = add((3, q))
                for g in G:
                    sign = next((coef(raw, *g) for raw in end if coef(raw, *g)), 0)
                    s = (3 if sign < 0 else 0) if sign else 1 + (len(cols) % 2)
                    setting[g] = s
                    if s:
                        for key in ((g[0],), tuple(sorted(g))):
                            column[key] = column.get(key, 0) + width * s
                assert setting[l, i] == 0
                cols.append((q, setting, column))
                rows.append((w, c, h))

    positive_old = 0
    for e, (w, c, h) in enumerate(rows):
        base = min(dot(w, v) for v in old)
        coeffs = {g: coef(w, *g) for g in G}
        total_min = base + width * sum(min(0, b) for b in coeffs.values())
        for f, (q, s, column) in enumerate(cols):
            A = dot(w, column) - 3 * total_min
            residual = 3 * (dot(w, q) - base)
            parts = [width * term for g, b in coeffs.items()
                     for term in (max(0, b) * s[g], max(0, -b) * (3 - s[g]))]
            assert A == residual + sum(parts)
            assert residual >= 0 and 0 <= min(parts) <= max(parts) <= A
            if e == f:
                assert residual <= 3 * width * c <= max(parts)
                assert 0 < A <= 2 * sum(parts)
                positive_old += int(h > 0 and residual > 0)
    assert positive_old
    return len(rows), len(rows)**2, positive_old


def products(k):
    e = F(1, k)
    table = [[e if i < j else (k if i > j else 1) for j in range(k)] for i in range(k)]
    assert all(table[i][j] * table[j][i] == 1 for i in range(k) for j in range(k))
    for a, b in combinations(range(k), 2):
        u = [e**2 if i < a else (e if i < b else 1) for i in range(k)]
        v = [k if j <= a else (1 if j <= b else e) for j in range(k)]
        assert all(u[i] * v[j] <= table[i][j] for i in range(k) for j in range(k))
        assert sum(x * y for x, y in zip(u, v)) == 2 + (k - 2) * e
    return table


def supplied(k, point):
    X = list(combinations(range(4), 2))[:k]
    Y = list(combinations(range(4, 8), 2))[:k]
    paths = [list(path(BITS, [mask, ()], False)) for mask in X + Y]
    W = [seq[0] for seq in paths]
    # On the old simplex the end winner for Y[j] is forced by a negative
    # Y[j] coordinate. The other coordinates create unequal start losses.
    old = [{}] if point else [
        {Y[j]: -3, X[j]: 2 * j + 7, X[(j + 1) % k]: 2} for j in range(k)]
    q = [min(old, key=lambda v: tuple(dot(w, v) for w in seq)) for seq in paths]
    base = [min(dot(w, v) for v in old) for w in W]
    delta = [[dot(w, v) - base[i] for v in q[k:]] for i, w in enumerate(W[:k])]
    target = products(k)
    scale = k * (max(map(max, delta)) + 1)
    if not point:
        assert any(delta[i][j] != delta[j][i] for i, j in permutations(range(k), 2))
        # Skipping the correction really can destroy unit pair scores.
        raw = [[scale * target[i][j] + delta[i][j] for j in range(k)] for i in range(k)]
        assert raw[0][1] * raw[1][0] < raw[0][0] * raw[1][1]
    v = [{X[i]: scale * target[i][j] - delta[i][j] for i in range(k)} for j in range(k)]
    assert min(min(z.values()) for z in v) >= 1
    # The first register starts at bit D+M. The first payload is bit D.
    c0 = word([D, D + M])
    probe = [c0] * k + [word([X[j][0], D, D + M]) for j in range(k)]
    moved = [add((1, v[j]), (1, probe[k + j]), (-1, c0)) for j in range(k)]
    assert all(dot(w, z) == min(dot(w, p) for p in old)
               for seq, z in zip(paths, q) for w in seq)
    # Compare the pinned addition with an independent simplex using
    # one private end-mask component and a shared scalar on the R lift.
    hull = [{}] + v + moved
    alt = [{}] + [add((1, v[j]), (-1, {Y[j]: 1})) for j in range(k)]
    cols = []
    for variant, labels in enumerate((hull, alt)):
        selected = [{}] * k + labels[1:k + 1]
        assert all(dot(w, z) == min(dot(w, p) for p in labels)
                   for seq, z in zip(paths, selected) for w in seq)
        # All labels on Q and Z are fixed before inspecting any cross.
        negative = [add((1, oldq), (1, z)) for oldq, z in zip(q, selected)]
        translated = [add((1, qn), (1, c)) for qn, c in zip(negative, probe)]
        if variant == 0:
            # Lower interval bound pays one. Check output and optimal
            # hull coordinate on each own positive test.
            assert all(dot(w, c0) >= 0 for seq in paths for w in seq)
            for oldq, h, w, p in zip(q, [{}] * k + moved, W, translated):
                assert add((1, oldq), (1, h), (1, c0)) == p
                assert dot(w, h) == 0 and dot(w, c0) == 1
        loss = []
        for i, w in enumerate(W):
            minimum = base[i] + min(dot(w, z) for z in labels)
            negative_gaps = [dot(w, z) - minimum for z in negative]
            positive_gaps = [dot(w, p) - minimum for p in translated]
            assert negative_gaps[i] == 0 and positive_gaps[i] == 1
            assert min(positive_gaps) >= 1  # scalar one works at all chosen probes
            if i < k:
                assert dot(w, probe[k + i]) == 0
                assert negative_gaps[k + i] == positive_gaps[k + i]
                assert dot(w, selected[k + i]) >= 1  # simplex cap covers demand
                loss.append(negative_gaps[k:])
        assert loss == [[scale * x for x in row] for row in target]
        cols.append(loss)
    assert cols[0] == cols[1]
    return len(cols) * k**2


if __name__ == "__main__":
    print("pooled rows, crosses, later positive old losses", pooled())
    for k in (3, 4, 5, 6):
        print("order", k, "crosses on two additions and two bases",
              sum(supplied(k, point) for point in (False, True)))
