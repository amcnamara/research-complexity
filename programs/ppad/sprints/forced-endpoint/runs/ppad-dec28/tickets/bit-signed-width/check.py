"""Fixed finite tests for the capped rank and signed endpoint estimates.

All distribution computations use units of one target atom, then normalize.
No input files or third-party packages.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def bits(n):
    return product((0, 1), repeat=n)


def cap(x):
    return min(1, x * x)


def matrices():
    # Include both signs, zero diagonal entries, partial credits and large ratios.
    count = 0
    alphabet = [F(i, 3) for i in (-9, -3, -1, 0, 1, 3, 9)]
    for a, b, c, d in product(alphabet, repeat=4):
        rank = 2 if a * d != b * c else int(any((a, b, c, d)))
        x, y = min(abs(a), F(1)), min(abs(d), F(1))
        for s, t in [(x, y), (x / 2, y / 3), (F(0), y)]:
            fee = s * s + t * t + min(2 * s * t, b * b + c * c)
            assert (s + t) ** 2 <= rank * fee
            assert fee <= s + t + 2 * (cap(b) + cap(c))
            count += 1
    m = 2**60
    # Rank one. A coefficient of 2 - 1/m fails for sufficiently large
    # m with the squared charge, and 2 - 2/m fails for the linear one.
    assert 2 + (2 - F(1, m)) * (1 + F(1, m * m)) < 4
    assert 2 + (2 - F(2, m)) * (1 + F(1, m)) < 4
    print("two-by-two tests", count, "sharpness ratio", m)


# Three centres, two edges, red image. Labels use c,t,h,a,d,z,f,g in this order.
edges = ((0, 1), (1, 2))
data = (5, 6, 7)
z = (10, 11)
aux = (12, 13, 14, 15)
pins = tuple(product((0, 1), bits(2)))
all_pos = frozenset(range(16))


def groups(t, d):
    out = [{i} for i in data]
    for e, choice in enumerate(d):
        i = edges[e][choice]
        out[i].add(z[e])
        if t:
            out[i].add(aux[e + 2 * choice])
    return out


def enabled(y, a):
    t, d = y
    copies = tuple(a[ends[bit]] for ends, bit in zip(edges, d))
    f = tuple(t * (1 - bit) * a[i] for (i, _), bit in zip(edges, d))
    g = tuple(t * bit * a[j] for (_, j), bit in zip(edges, d))
    return (1, t, 1, 1, 1, *a, *d, *copies, *f, *g)


legal = {y: {enabled(y, a) for a in bits(3)} for y in pins}
active = set.union(*legal.values())
support = active | {(1, 1) + (0,) * 14}  # Source excluded.
unit = F(1, len(support))
alpha = unit * len(active)


def marks(left):
    out = []
    for i, pos in enumerate(data):
        for e, ends in enumerate(edges):
            if i in ends and ((pos in left) != (z[e] in left)):
                out.append((i, e))
                break
    return out


def split_blocks(left, y):
    shared = [i for i, g in enumerate(groups(*y)) if g & left and g - left]
    blocks = defaultdict(set)
    for w in legal[y]:
        blocks[tuple(w[data[i]] for i in shared)].add(w)
    assert len(blocks) == 2 ** len(shared)
    rects = []
    rows, cols = set(), set()
    for block in blocks.values():
        # Full-length tuples with zeros outside each side allow a direct join.
        r = {tuple(x if i in left else 0 for i, x in enumerate(w)) for w in block}
        c = {tuple(x if i not in left else 0 for i, x in enumerate(w)) for w in block}
        assert not (r & rows or c & cols)
        rows.update(r)
        cols.update(c)
        assert len(r) * len(c) == len(block)
        rects.append((r, c))
    assert len({(len(r), len(c)) for r, c in rects}) == 1
    bad = set()
    for i, (r, _) in enumerate(rects):
        for j, (_, c) in enumerate(rects):
            cells = {tuple(a | b for a, b in zip(v, w)) for v in r for w in c}
            assert len(cells) * len(blocks) == len(legal[y])
            if i == j:
                assert cells <= legal[y]
            else:
                assert not cells & (support | bad)
                bad.update(cells)
    return set(shared), bad


def geometry():
    count = local = double = 0
    for sides in bits(2):
        if sum(sides) == 0:
            continue
        fixed = {data[i + 1] for i, side in enumerate(sides) if side}
        for other in bits(6):
            left = fixed | {p for p, side in zip(z + aux, other) if side}
            marked = marks(left)
            assert marked
            double += len(marked) > len({e for i, e in marked})
            moment = F(0)
            for y in pins:
                shared, bad = split_blocks(left, y)
                moment += F(1, 2 ** len(shared))
                count += 1
                assert len(bad) == 8 * (2 ** len(shared) - 1)
            assert moment / len(pins) <= F(3, 4) ** len(marked)
            for q in range(1, len(marked) + 1):
                for chosen in combinations(marked, q):
                    avg = F(0)
                    for y in pins:
                        free = {i for i, e in chosen if edges[e][y[1][e]] == i}
                        avg += F(1, 2 ** len(free))
                        for v, w in product(legal[y], repeat=2):
                            if v == w or any(v[data[i]] != w[data[i]]
                                             for i in range(3) if i not in free):
                                continue
                            mixed = tuple(v[p] if p in left else w[p] for p in range(16))
                            assert mixed not in support
                            # Both original legal words agree outside the free groups.
                            distance = min(sum(a != b for a, b in zip(mixed, x))
                                           for x in legal[y])
                            assert distance <= 2 * q
                            local += 1
                    assert avg / len(pins) <= F(3, 4) ** q
    assert double
    print("cut/pin cases", count, "double-mark cuts", double, "local joins", local)


def two_row_rank(table, left):
    # The examples below put only one free bit on the left.
    rows = defaultdict(dict)
    for w, value in table.items():
        if value:
            r = tuple(w[i] for i in sorted(left))
            c = tuple(w[i] for i in sorted(all_pos - left))
            rows[r][c] = value
    assert len(rows) <= 2
    if len(rows) < 2:
        return len(rows)
    a, b = rows.values()
    c = next(iter(a))
    return 1 + int(any(a[c] * b.get(i, 0) != b.get(c, 0) * a.get(i, 0)
                       for i in a.keys() | b.keys()))


def signed(q, pair, left, amount):
    # Q = amount * 1_pair + (Q - amount * 1_pair). First split isolates a0.
    # Second split moves either a pinned bit or an entirely different centre.
    assert sum(q.values()) == len(support) and min(q.values()) >= 0
    cuts = [{data[0]}, left]
    words = set(q) | pair | support
    parts = [{w: amount * (w in pair) for w in words}]
    parts.append({w: q.get(w, F(0)) - parts[0][w] for w in words})
    assert two_row_rank(parts[0], cuts[0]) == 1
    debt = {x: min(F(1), q.get(x, F(0))) for x in active}
    T = sum(debt.values()) * unit
    tv = unit * sum(abs(q.get(w, 0) - int(w in support)) for w in words) / 2
    assert alpha - tv <= T <= alpha
    B = C = gamma = weighted_rank = useful = F(0)
    R = 0
    for split, matrix in zip(cuts, parts):
        r = two_row_rank(matrix, split)
        R += r
        gamma += unit * sum(map(abs, matrix.values()))
        assert marks(split)
        seen = set()
        for y in pins:
            shared, bad = split_blocks(split, y)
            assert not seen & bad
            seen.update(bad)
            mass = unit * len(legal[y]) / 2 ** len(shared)
            weighted_rank += r * mass
            s = F(0)
            credited = set()
            for x in legal[y]:
                taken = min(debt[x], max(F(0), matrix[x]))
                debt[x] -= taken
                s += unit * taken
                if taken:
                    credited.add(x)
            b = unit * sum(cap(matrix.get(w, 0)) for w in bad)

            def fraction(w, side):
                completions = {x for x in legal[y] if all(x[i] == w[i] for i in side)}
                return F(len(completions & credited), len(completions))

            kept = unit * sum(cap(matrix.get(w, 0)) * fraction(w, split)
                              * fraction(w, all_pos - split) for w in bad)
            assert 0 <= kept <= b
            assert s**2 <= r * mass * (s + 2 * kept)
            useful += kept
            B += b
            C += unit * sum(min(1, abs(matrix.get(w, 0))) for w in bad)
            assert s**2 <= r * mass * (s + 2 * b)
    assert not any(debt.values())
    assert T**2 <= weighted_rank * (T + 2 * useful) <= weighted_rank * (T + 2 * B)
    assert weighted_rank <= alpha * F(3, 4) * R
    negative = [w for w in words - support if any(part[w] < 0 for part in parts)]
    neg_mass = unit * sum(max(0, -part[w]) for w in negative for part in parts)
    assert B <= C <= tv + 2 * neg_mass <= tv + gamma - 1
    assert C <= tv + 2 * len(negative) * unit
    return B, C, gamma, tv, T, len(negative), useful


def examples():
    y = (0, (0, 0))
    good = enabled(y, (0, 0, 0))
    bad = tuple(int(i == z[0]) | b for i, b in enumerate(good))
    assert bad not in support
    exact = {x: F(1) for x in support}
    noisy = {x: F(9, 10) for x in support}
    noisy[bad] = F(len(support), 10)
    spike = {good: F(len(support))}
    first_mixes = split_blocks({data[0]}, y)[1]
    box = legal[y] | first_mixes
    assert bad in first_mixes and len(box) == 16
    count = 0
    for q in (exact, noisy, spike):
        for left in ({data[0], 0}, {data[1]}):
            for pair in ({bad}, box):
                for amount in (F(-2**60), F(-1, 3), F(1, 3), F(1), F(2**60)):
                    B, C, gamma, tv, T, negative, useful = signed(q, pair, left, amount)
                    count += 1
                    if q is spike:
                        assert tv == 1 - unit and T == unit
                    elif q is noisy:
                        assert tv == F(1, 10) and T == alpha * F(9, 10)
                    else:
                        assert tv == 0 and T == alpha
                        if pair == {bad} and data[0] in left:
                            assert negative == 1 and gamma == 1 + 2 * unit * abs(amount)
                            # Only the second term helps on legal entries.
                            assert useful == B / 2
                            assert B == 2 * unit * cap(amount)
                            assert C == 2 * unit * min(1, abs(amount))
    print("signed decompositions", count, "one-spike cap", 2 * unit,
          "single-label TV", 1 - unit)


if __name__ == "__main__":
    matrices()
    geometry()
    examples()
