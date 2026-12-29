"""Exhaust the replacement criterion using all small upward/downward promises."""
from itertools import product
from collections import Counter


def sub(a, b):
    return a & b == a


def decoded(q, k, fixes):
    out = 0
    for bit in reversed(range(k)):
        h = 1 << bit
        digit = q + out >= (1 << k) - h
        out += h * fixes.get(h, int(not digit))
    return ((1 << k) - 1) ^ out


def sides(n):
    points = range(1 << n)
    for f in product((-1, 0, 1), repeat=len(points)):
        if not all(f[x] <= f[x | 1 << j] for x in points for j in range(n)):
            continue
        pos = [x for x in points if f[x] == 1]
        neg = [x for x in points if f[x] == -1]
        if pos and neg:
            yield pos, neg


def choices(q, k, pos, neg):
    high, low, possible = {}, {}, set()
    for bit in range(k):
        h = 1 << bit
        if any(q[x] & h for x in neg):
            possible.add((h, 1))
        else:
            for x in pos:
                if not (q[x] & h):
                    continue
                t = (q[x] // (2 * h)) * 2 * h + h - 1
                if q[x] < t + h and not any(sub(y, x) and q[y] == t for y in pos):
                    high[h] = t, x
                    possible.add((h, 1))
                    break
        if any(not (q[x] & h) for x in pos):
            possible.add((h, 0))
        else:
            for x in neg:
                if q[x] & h:
                    continue
                s = (q[x] // (2 * h)) * 2 * h + h
                if q[x] > s - h and not any(sub(x, y) and q[y] == s for y in neg):
                    low[h] = s, x
                    possible.add((h, 0))
                    break
    return high, low, possible


def answer(q, x, a, sign, high, low):
    accept = a < q or (a == q and sign)
    veto = any(sub(x, witness) and sub(t, a) for t, witness in high.values())
    add = any(sub(witness, x) and sub(a, s) for s, witness in low.values())
    return (accept and not veto) or add


def relaxed(q, h, v, pos, neg):
    # Completely free later NOT outputs. Test only order against the
    # original cut points. This does not assume the producer formulas.
    for x in pos + neg:
        if bool(q[x] & h) != v:
            continue
        start = (q[x] // (2 * h)) * 2 * h + (1 - v) * h
        for a in range(start, start + h):
            if x in pos:
                if not any(sub(y, x) and sub(a, q[y]) for y in pos):
                    return True
            elif not any(sub(x, y) and sub(q[y], a) for y in neg):
                return True
    return False


def monotone_labels(n, k):
    values = []

    def extend(i):
        if i == 1 << n:
            yield tuple(values)
            return
        least = max((values[i ^ (1 << j)] for j in range(n) if (i >> j) & 1), default=0)
        for label in range(least, 1 << k):
            values.append(label)
            yield from extend(i + 1)
            values.pop()

    yield from extend(0)


def exhaustive(n, k):
    stats = Counter()
    promises = list(sides(n))
    for q in monotone_labels(n, k):
        for pos, neg in promises:
            high, low, possible = choices(q, k, pos, neg)
            stats["designs"] += 1
            stats["reverse"] += len(high) + len(low)
            for x in pos + neg:
                assert decoded(q[x], k, {}) == q[x]
                assert answer(q[x], x, q[x], x in pos, high, low) == (x in pos)
            good = []
            for j in range(k):
                h = 1 << j
                for v in (0, 1):
                    wrong = False
                    for x in pos + neg:
                        a = decoded(q[x], k, {h: v})
                        if bool(q[x] & h) == v:
                            assert a == q[x] // (2 * h) * 2 * h + h - v
                        else:
                            assert a == q[x]
                        wrong |= answer(q[x], x, a, x in pos, high, low) != (x in pos)
                    assert wrong == ((h, v) in possible) == relaxed(q, h, v, pos, neg)
                    stats["faults"] += 1
                    stats["impossible"] += int(not wrong)
                if h not in high and h not in low and all((h, v) in possible for v in (0, 1)):
                    good.append(h)
            # Any first replacement at a direct bit has a forced sign error
            # for the unmodified score comparator, even with later fixes.
            for setting in product((-1, 0, 1), repeat=len(good)):
                fixes = {h: v for h, v in zip(good, setting) if v >= 0}
                if fixes:
                    assert any(answer(q[x], x, decoded(q[x], k, fixes), x in pos, {}, {})
                               != (x in pos) for x in pos + neg)
                    stats["sets"] += 1
    print(n, k, dict(stats))


if __name__ == "__main__":
    for dims in ((1, 4), (2, 3), (3, 2)):
        exhaustive(*dims)
