"""Finite structural checks. Only prescribed slope sets and fixed incidences."""
from itertools import combinations, product


def plus(p, q):
    return {tuple(a + b for a, b in zip(x, y)) for x in p for y in q}


def slot_test():
    # A shared, reconvergent example. Entries name earlier wires.
    gates = [("+", 0, 1), ("m", 4, 2), ("+", 5, 5), ("m", 3, 6),
             ("m", 5, 0), ("+", 7, 8), ("m", 9, 5), ("m", 10, 7)]
    checks = 0
    for keep in product((0, 1), repeat=3):
        for bypass in product((0, 1, 2), repeat=5):
            dispatch = iter(bypass)
            zero = {(0, 0, 0, 0)}
            source = [{tuple(v * int(i == j) for j in range(4))}
                      for i, v in enumerate((1,) + keep)]
            shift = {(17, 0, 0, 0)}
            raw = source[:]
            pos = [plus(source[0], shift), *source[1:]]
            neg = [shift, zero, zero, zero]
            for op, i, j in gates:
                w = plus(neg[i], neg[j])
                if op == "+":
                    z, t = plus(raw[i], raw[j]), plus(pos[i], pos[j])
                else:
                    left, right = plus(pos[i], neg[j]), plus(pos[j], neg[i])
                    assert left == plus(raw[i], w)
                    assert right == plus(raw[j], w)
                    c = next(dispatch)
                    z = (raw[i] | raw[j], raw[i], raw[j])[c]
                    t = (left | right, left, right)[c]
                assert len(w) == 1 and t == plus(z, w)
                raw.append(z)
                pos.append(t)
                neg.append(w)
                checks += 1
    return checks


def centers():
    # k=5, n=2, b=2, m=1. A word is a tuple of bits. The payload has
    # positions 0 and 1. The last two bits carry u, least significant first.
    for fixed in product((0, 1), repeat=3):
        yield [x + fixed for x in product((0, 1), repeat=2)]
    for first in (0, 1):
        tight = [x + (0, 0, 0) for x in product((0, 1), repeat=2)]
        for length in range(3):
            x = tuple(int(i in (first, 1 - first)[:length]) for i in range(2))
            tight.append(x + (1, length % 2, length // 2))
        yield tight


def segments():
    # Distinct physical terminal segments. Their directions survive precisely
    # when kept. For this fixture both bypass directions and discarding have
    # the same effect. No terminal has descendants.
    labels = ((),) + tuple((i,) for i in range(5)) + tuple(combinations(range(5), 2))
    little = {(), (0,), (1,), (0, 1)}
    depth = 9
    required = {(1, -i, -j, -i*j) for i, j in product((0, 1), repeat=2)}
    counts = [0, 0, 0, 0]
    for tight in centers():
        dirs = {}
        for x in tight:
            support = {p for p in labels if all(x[i] for i in p)}
            row = tuple(int(p in support) * (-1 if p else 1) for p in labels if p in little)
            dirs[x] = row, {(p, d) for p in support for d in range(depth)}
        for mask in product((0, 1), repeat=len(tight)):
            counts[0] += 1
            live = [dirs[x] for x, bit in zip(tight, mask) if bit]
            if {v for v, _ in live} != required:
                continue
            counts[1] += 1
            counts[2] += len(live) < len(tight)
            counts[3] += len(live) == 4
            physical = set().union(*(anc for _, anc in live))
            assert {(p, d) for p in little for d in range(depth)} <= physical
    return counts


if __name__ == "__main__":
    assert slot_test() == 15552
    # Each selector center duplicates exactly three of four directions.
    assert segments() == [384, 62, 52, 24]
    print("15552 slot checks, 384 masks, 62 covers, 52 proper, 24 with four terminals")
