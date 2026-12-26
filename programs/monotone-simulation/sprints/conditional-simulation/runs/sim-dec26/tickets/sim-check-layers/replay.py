"""Finite independent controls for the selected-layer implication. Standard library only."""

from itertools import combinations, product
from math import comb, isqrt


def gates(n):
    for i in range(n):
        yield ("!", i, i)
        for j in range(n):
            yield ("&", i, j)
            yield ("|", i, j)


def truth(r, ops, out, x):
    values = [0, 1] + [(x >> j) & 1 for j in range(r)]
    for op, i, j in ops:
        a, b = values[i], values[j]
        values.append({"!": 1 - a, "&": a & b, "|": a | b}[op])
    return values[out]


def records(op, i, j):
    if op == "!":
        return [(1, [(i, 0)]), (0, [(i, 1)])]
    # Either input alone can justify the absorbing output.
    c = int(op == "|")
    return [(c, [(i, c)]), (c, [(j, c)]), (1 - c, [(i, 1 - c), (j, 1 - c)])]


def core(r, ops, out):
    """Use the last vertex as the anchor. Each edge belongs to one of three
    classes: fixed high, a single permission, or (by omission) fixed low.
    """
    rows = [[(0, [])], [(1, [])]] + [[(0, []), (1, [])] for _ in range(r)]
    rows.extend(records(*gate) for gate in ops)
    cards = [(i, bit, asks) for i, row in enumerate(rows) for bit, asks in row]
    anchor = len(cards)
    parts = [[k for k, (owner, _, _) in enumerate(cards) if owner == i]
             for i in range(len(rows))] + [[anchor]]
    high, data = set(), {}
    for u, (i, value, asks) in enumerate(cards):
        if 2 <= i < r + 2 and value:
            assert i - 2 not in data
            data[i - 2] = (u, anchor)
        elif i != out or value:
            high.add((u, anchor))
        for v, (j, bit, _) in enumerate(cards[:u]):
            # Only later wires request a value from an earlier wire.
            if i != j and (j, 1 - bit) not in asks:
                high.add((v, u))
    assert set(data) == set(range(r))
    assert len(set(data.values()) - high) == r
    assert anchor + 1 <= 3 * len(ops) + 2 * r + 3
    return parts, high, data


def graph_answers(parts, high, data):
    # Check every choice of one vertex per part on all words simultaneously.
    r = len(data)
    words = (1 << (1 << r)) - 1
    edges = dict.fromkeys(high, words)
    for j, edge in data.items():
        edges[edge] = sum(1 << x for x in range(1 << r) if (x >> j) & 1)
    supported = 0
    for choice in product(*parts):
        valid = words
        for edge in combinations(choice, 2):
            valid &= edges.get(edge, 0)
            if not valid:
                break
        supported |= valid
    return supported


def sources(r):
    n = r + 2
    for out in range(n):
        yield (), out
    for g in gates(n):
        yield (g,), n
        for h in gates(n + 1):
            yield (g, h), n + 1
    if r == 2:
        # (x and y) or (x and not y) and a fan-out control with shared gates.
        yield (("!", 3, 3), ("&", 2, 3), ("&", 2, 4), ("|", 5, 6)), 7
        yield (("&", 2, 3), ("!", 4, 4), ("|", 4, 5), ("&", 4, 6)), 7


def check_records():
    total = increasing = 0
    for r in (1, 2):
        for ops, out in sources(r):
            truth_set = [truth(r, ops, out, x) for x in range(1 << r)]
            answer = graph_answers(*core(r, ops, out))
            up = [int(any(bit and y & x == y for y, bit in enumerate(truth_set)))
                  for x in range(1 << r)]
            assert up == [(answer >> x) & 1 for x in range(1 << r)]
            increasing += up == truth_set
            total += 1
    # The nonincreasing literal not x disagrees at x=1.
    assert graph_answers(*core(1, (("!", 2, 2),), 3)) == 0b11
    assert truth(1, (("!", 2, 2),), 3, 1) == 0
    return total, increasing


def sort_word(r, x):
    row = []
    gates_used = 0
    for j in range(r):
        carry = (x >> j) & 1
        for k, wire in enumerate(row):
            row[k], carry = wire | carry, wire & carry
            gates_used += 2
        row.append(carry)
    assert gates_used == r * (r - 1)
    assert row == [int(i < x.bit_count()) for i in range(r)]
    return row


def cutoffs(r, start, targets, base, free):
    """Each free position is a zero, a one, or the first threshold using it.
    Codes r+1 and 0 denote the two constants.
    """
    offsets = [target - (base + start + i) for i, target in enumerate(targets)]
    assert 0 <= min(offsets) <= max(offsets) <= free
    wires = [0] * offsets[0]
    for i in range(1, len(offsets)):
        assert offsets[i] >= offsets[i - 1]
        wires.extend([start + i] * (offsets[i] - offsets[i - 1]))
    wires.extend([r + 1] * (free - len(wires)))
    if targets[-1] - targets[0] == len(targets) - 1:
        assert all(j in (0, r + 1) for j in wires)
    return wires


def check_gaps():
    words = placements = 0
    for r in range(1, 13):
        rows = {}
        for x in range(1 << r):
            rows[x.bit_count()] = [1, *sort_word(r, x), 0]
            words += 1
        if r > 7:
            continue
        # Tight offset inequalities, all subsets of 11 whole layers.
        base, free = 10 - r, 10 + r
        for d in range(1, r + 2):
            for targets in combinations(range(10, 21), d):
                for start in range(r + 2 - d):
                    taps = cutoffs(r, start, targets, base, free)
                    for i, target in enumerate(targets):
                        w = start + i
                        assert base + w + sum(rows[w][j] for j in taps) == target
                    placements += 1
    # Giving the first bit a second raw edge destroys weight preservation.
    assert [(x.bit_count() + (x & 1)) for x in (1, 2)] == [2, 1]
    return words, placements


def materialized():
    """Write actual triangular edge strings at both smallest admissible orders.
    Decode the induced old graph and check all high and low padding positions.
    """
    count = 0
    for r, ops, out in (
        (1, (), 2),
        (2, (("&", 2, 3),), 4),
        (2, (("!", 2, 2), ("!", 4, 4)), 5),
        (3, (("|", 2, 3), ("&", 4, 5)), 6),
    ):
        parts, high, data = core(r, ops, out)
        U = sum(map(len, parts))
        for odd in (0, 1):
            v = 64 * (4 * len(ops) + 2 * r + 4) + odd
            k, N = (v + 1) // 2, comb(v, 2)
            a = k - len(parts)
            base = comb(a, 2) + a * U + len(high)
            free = a * (v - a - U)
            assert a + 1 < k
            low, top = (N + 2) // 3, 2 * N // 3
            # A large gap next to the zero word and another near the top.
            targets = [low, *range(N // 2, N // 2 + r - 1), top]
            taps = cutoffs(r, 0, targets, base, free)
            for x in range(1 << r):
                row = [1, *sort_word(r, x), 0]
                spares = bytes(row[j] for j in taps)
                present = high | {edge for j, edge in data.items() if x & (1 << j)}
                image = bytearray(b"\1" * comb(a, 2))
                for i in range(U):
                    image.extend(b"\1" * a)
                    image.extend(int((j, i) in present) for j in range(i))
                for j, i in enumerate(range(a + U, v)):
                    image.extend(spares[j * a:(j + 1) * a])
                    image.extend(b"\0" * (i - a))
                assert len(image) == N
                assert image.count(1) == targets[x.bit_count()]
                assert all(image[:comb(a, 2)])
                for i in range(a, v):
                    pos = comb(i, 2)
                    if i < a + U:
                        assert all(image[pos:pos + a])
                    else:
                        assert not any(image[pos + a:pos + i])
                old = {(i, j) for i, j in combinations(range(U), 2)
                       if image[comb(a + j, 2) + a + i]}
                assert old == present
                clique = any(all(edge in old for edge in combinations(choice, 2))
                             for choice in product(*parts))
                assert clique == truth(r, ops, out, x)
                count += 1
    return count


def capacities():
    count = 0
    for v in range(256, 65_537):
        k = (v + 1) // 2
        Q, cap = comb(v, 2), v // 64
        # Worst upper and lower extreme over all cores of at most cap vertices.
        assert 3 * comb(k + cap, 2) <= Q
        assert 3 * (Q - comb(v - k + cap, 2)) >= 2 * Q
        for N in (8 * v * v, 8 * (v + 1) ** 2 - 1):
            assert isqrt(N // 8) == v and 16 * Q <= N
            # Synthetic extremes for the length of one K3 child.
            for h in (1, Q):
                assert 3 * (h + Q) <= N
                assert 3 * (N - 2 * h - Q) >= 2 * N
        count += 1
    return count


def schedules():
    forward = backward = 0
    for M in range(4, 8193, 4):
        v = 512 * M
        assert 64 * (4 * M + 2 * M + 4) <= v
        for N in (comb(v, 2), 8 * v * v):
            assert M <= N <= (1 << 21) * M * M
            for d in (1, N.bit_length() - 1, 2 * N // 3 - (N + 2) // 3 + 1):
                d0 = min(d, M // 4)
                assert 1 <= d0 and M // 2 + d0 - 1 <= M
                forward += 1
    for v in range(256, 2049):
        for N in (comb(v, 2), 8 * v * v, 8 * (v + 1) ** 2 - 1):
            lo, hi = (N + 2) // 3, 2 * N // 3
            for power in (1, 2, 5):
                M = 4 * N ** power
                ones = M // 2 - lo
                assert M % 4 == 0 and 0 <= ones <= M - N
                for w in (1, M.bit_length() - 1, M // 2 + 1):
                    d = min(w, hi - lo + 1)
                    assert lo + d - 1 <= hi
                    assert M // 2 == ones + lo
                    assert ones + lo + d - 1 < M // 2 + w
                    backward += 1
    return forward, backward


if __name__ == "__main__":
    print("sources, increasing", check_records())
    print("sort inputs, gap placements", check_gaps())
    print("native words", materialized())
    print("graph orders", capacities())
    print("forward, reverse placements", schedules())
