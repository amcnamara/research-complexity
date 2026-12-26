"""Scaled check of (15) with two dense scores and two sparse lists."""
from itertools import combinations
from math import comb
from random import Random

from plants import add, clique, outsider_bound, weight


def run(v, *, ignore_dense=False):
    rng = Random(v + 521)
    H = v // 10
    B = v // 2 - 2 * H
    s = (v + 1) // 2 - H
    m, b, t = 16, 2, 12
    a = B // 16
    J = (B // 8 - a) // m
    L = 2 * m + b * (2 * m - 1)
    w = (comb(B, 2) + 1) // 8
    pad = comb(s, 2) + s * (v - s)
    assert s + 3 * H + B == v and comb(v, 2) <= 64 * H * H
    rows = clique(v - s, H)
    core = range(H)
    bank = range(3 * H, len(rows))
    chosen = set(rng.sample(range(comb(B, 2)), w))
    for k, (i, j) in enumerate(combinations(bank, 2)):
        if k in chosen:
            add(rows, i, j)
    order = [rng.sample(bank, len(bank)) for _ in range(3 * H)]
    for i, perm in enumerate(order):
        for z in perm[:a if i < H else H - 1 + a]:
            add(rows, i, z)
    minimum = min(rows[z].bit_count() for z in bank)
    assert minimum >= H
    labels = rng.sample(range(v), v)
    # Hub 0 is reused. For each other center pick a separate bank partner.
    pairs = [(i, z) for i in range(1, H) for z in (0, bank[i])]

    def sparse():
        return [(rows[i] & rows[z]).bit_count() + s for i, z in pairs]

    def gap(pair, test):
        # Direct difference at equal D for a positive map paying w
        # on a present edge and saturating once both degrees reach high.
        i, j = sorted(labels[q] for q in pair)
        high = s + H + a + ((i + 23 * j + test) % (2 * J)) * m
        w = 1 + (37 * i + 59 * j + i * j * (1 + test)) % 251
        return w if D < high else 0

    def advance(pair):
        i, j = pair
        if i >= H:
            add(rows, i, j)
        for z in pair:
            for x in batches[z]:
                add(rows, z, x)

    hits = 0
    local_checks = 0
    for r in range(J):
        ar = a + r * m
        pr = H - 1 + a + r * (m - 1)
        D = s + H - 1 + ar
        W = pad + comb(H, 2) + w + H * (ar + 2 * pr + r)
        assert weight(rows) + pad == W
        assert all(row.bit_count() + s == D for row in rows[:3 * H])
        batches = [perm[ar:ar + m] if i < H else perm[pr:pr + m - 1]
                   for i, perm in enumerate(order)]
        masks = [sum(1 << j for j in batch) for batch in batches[:H]]
        fresh = set(core)
        matching = [(H + i, 2 * H + (i + r) % H) for i in core]
        for step in range(t):
            old = sparse()
            degrees = [row.bit_count() for row in rows]
            # Hitting the hub row pays for one lost common neighbor.
            # The partner in the bank may itself be receiving new edges.
            eligible = [i for i in sorted(fresh) if i != 0 and
                        masks[i] & rows[0] and masks[i] & rows[bank[i]]]
            assert len(eligible) >= 2
            # Skip the high direct gaps for each dense score separately.
            e = next(q for q in combinations(eligible, 2)
                     if ignore_dense or all(gap(q, test) <= 200 for test in range(b)))
            fresh.difference_update(e)
            advance(e)
            for test in range(b):
                z = max(matching, key=lambda q: gap(q, test))
                if gap(z, test) < gap(e, test):
                    assert ignore_dense
                    print("insufficient direct payment with sparse choices alone",
                          v, r, step, test, gap(z, test), "<", gap(e, test))
                    return False
                hits += gap(e, test) > 0
                matching.remove(z)
                advance(z)
            i, j = e
            rows[i] ^= 1 << j
            rows[j] ^= 1 << i
            assert weight(rows) + pad == W + (step + 1) * L - 1
            assert all(row.bit_count() >= x for row, x in zip(rows, degrees))
            assert all(x <= y for x, y in zip(old, sparse()))
            local_checks += len(old)
            add(rows, i, j)
        left = sorted(fresh)
        for i, j in zip(left[::2], left[1::2], strict=True):
            advance((i, j))
        for z in matching:
            advance(z)
        assert weight(rows) + pad == W + H * (3 * m - 1)
        assert all(row.bit_count() + s == D + m for row in rows[:3 * H])
    upper = outsider_bound(rows, H)
    assert upper < H - 2
    assert pad + comb(H, 2) == comb(s + H, 2) + s * (v // 2)
    assert hits > 0
    print(v, J, "blocks,", t * J, "hits,", hits, "nonzero losses,",
          local_checks, "sparse values, bank minimum", minimum,
          "maximum residual outsider codegree", upper, "below", H - 2)
    return True


if __name__ == "__main__":
    assert __debug__
    assert not run(5120, ignore_dense=True)
    assert run(5120)
    assert run(5121)
