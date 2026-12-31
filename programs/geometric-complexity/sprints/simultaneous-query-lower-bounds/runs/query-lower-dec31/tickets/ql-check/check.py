"""Exact finite tests of the four statements in TRANSFER.md, sections A-C."""

from fractions import Fraction as Q
from itertools import product


def signs(m):
    return list(product((-1, 1), repeat=m))


def rank(columns):
    """Dimension by elimination over the rationals, treating columns as vectors."""
    pivots = {}
    for column in columns:
        v = list(map(Q, column))
        for i, row in pivots.items():
            if v[i]:
                v = [a - v[i] * b for a, b in zip(v, row, strict=True)]
        if any(v):
            k = next(i for i, a in enumerate(v) if a)
            pivots[k] = [a / v[k] for a in v]
    return len(pivots)


def audit(table):
    """For two signs and two outputs, compare two independent dimensions."""
    words = signs(2)
    # Rebuild in value order, keeping both coordinates of each vector together.
    columns = [tuple(a for v in col for a in v)
               for col in zip(*(table[x] for x in words), strict=True)]
    linear = [tuple(x[r] * (b == k) for x in words for b in range(2))
              for r, k in product(range(2), repeat=2)]
    projection, residual = [], []
    for col in columns:
        coeff = [Q(sum(a * b for a, b in zip(col, w, strict=True)), 4) for w in linear]
        proj = [sum(c * w[i] for c, w in zip(coeff, linear, strict=True))
                for i in range(len(col))]
        projection.append(proj)
        residual.append([a - b for a, b in zip(col, proj, strict=True)])
    a, r = rank(columns), rank(residual)
    assert a - r == a + rank(linear) - rank(columns + linear)
    cost = Q(sum(any(v) for x in words for v in table[x]), len(words))
    return a, r, rank(projection), cost


def representations():
    forward, reverse = {}, {}
    used = 0
    for x, y in signs(2):
        g = -(1 + x * y) // 2
        v, w = (x + g, 0), (g, y)
        forward[x, y] = [v, w, (x + 2 * g, y), (0, 0)]
        # On diag(q,-q) the fixed readings are (q,-q,0,0). Test q=1.
        assert tuple(a - b for a, b in zip(v, w, strict=True)) == (x, -y)
        used += int(any(v)) + int(any(w))

        # Three indexed readings q, q, 2q. Two uses of the last label cancel.
        terms = [(0, (2 * x, y)), (1, (-x, -2 * y)), (2, (x, y)), (2, (-x, -y))]
        assert len({i for i, _ in terms}) == 3
        merged = [tuple(sum(v[k] for i, v in terms if i == h) for k in range(2))
                  for h in range(3)]
        reverse[x, y] = merged
        assert tuple(sum(c * v[k] for c, v in zip((1, 1, 2), merged, strict=True))
                     for k in range(2)) == (x, -y)
    assert audit(forward) == (2, 1, 2, Q(11, 4))
    assert Q(used, 4) == Q(7, 4)
    assert audit(reverse) == (2, 0, 2, 2)
    print("A  forward ranks 2,1, projected rank 2, cost 7/4 <= 11/4")
    print("A  reverse dimension 2 >= 1, cost 2 <= 3")


def grid():
    # Two fixed schemes, each with four measurements in row-major data order.
    identity = [tuple(int(i == k) for k in range(4)) for i in range(4)]
    mixed = [(1, 1, 0, 0), (0, 0, 1, 1), (1, -1, 1, -1), (1, -1, -1, 1)]

    def direct(a, b):
        return [(a, 0), (0, a), (b, 0), (0, b)]

    def paired(a, b):
        c, d = Q(a + b, 4), Q(a - b, 4)
        return [(Q(a, 2), Q(a, 2)), (Q(b, 2), Q(b, 2)), (c, -c), (d, -d)]

    def support(vs):
        return {i for i, v in enumerate(vs) if any(v)}

    def verify(bank, vs, a, b):
        # Check the response on all four matrix units.
        for k in range(4):
            out = tuple(sum(row[k] * v[h] for row, v in zip(bank, vs, strict=True))
                        for h in range(2))
            assert out == tuple((a, b)[k // 2] if k % 2 == h else 0 for h in range(2))

    for bank, decoder in [(identity, direct), (mixed, paired)]:
        worst = 0
        for a, b in product(range(16), repeat=2):
            vs = decoder(a, b)
            verify(bank, vs, a, b)
            worst = max(worst, len(support(vs)))
        table = {}
        for x in signs(2):
            pos = decoder(*[(1 + z) // 2 for z in x])
            neg = decoder(*[(1 - z) // 2 for z in x])
            union = support(pos) | support(neg)
            diff = [(p - r, q - s) for (p, q), (r, s) in zip(pos, neg, strict=True)]
            verify(bank, diff, *x)
            assert support(diff) <= union and len(union) <= 2 * worst
            if x == (1, -1):
                assert support(pos) and support(neg)
                if decoder is direct:
                    assert support(pos).isdisjoint(support(neg))
                else:
                    assert support(pos) & support(neg) == {2, 3}
                    assert union - support(diff) == {2}
            table[x] = diff
        a, r, _, s = audit(table)
        assert a - r == 4 and s <= 2 * worst
        print(f"B  {decoder.__name__}: 256 grid requests, 4 signs, rank drop 4, "
              f"mean {s}, grid worst {worst}")


def blocks():
    for u in (2, 4, 5, 8):
        h = u.bit_length() - 1
        parts = [range(i, min(i + h, u)) for i in range(0, u, h)]
        bank = [(part, pattern, k) for part in parts
                for pattern in signs(len(part)) for k in range(u)]
        count = u * ((u + h - 1) // h)
        assert len(bank) <= count * 2**h <= u**3
        for x in signs(u):
            active = [(part, pat, k) for part, pat, k in bank
                      if tuple(x[r] for r in part) == pat]
            assert len(active) == count
            # Coefficient of each matrix unit in every output of the reconstruction.
            observed = {}
            for part, pat, k in active:
                for r, z in zip(part, pat, strict=True):
                    key = (r, k, k)
                    observed[key] = observed.get(key, 0) + z
            assert observed == {(r, k, k): x[r] for r in range(u) for k in range(u)}
        print(f"C  order {u}: {2**u} signs, {len(bank)} columns, {count} active")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    representations()
    grid()
    blocks()
