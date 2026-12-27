"""Finite adverse controls for the common-negative quantifier.

At n=5 and gate bound 3 we use all YES words with first half zero.
Finite control can count to 32 and decide on this one length. The state
bound and asymptotic input law of the theorem are NOT being simulated.
"""
from itertools import combinations
from collections import Counter

B = 16
MASK = (1 << B) - 1
CAP = 2 * B
BILL = 22


def catalogue():
    """Track all simultaneously available wires, including shared gates."""
    full = (1 << (2 * B)) - 1
    inputs = frozenset(sum(((i >> j) & 1) << i for i in range(2 * B))
                       for j in range(5))
    # Propagate constants. Both constants are available within the budget.
    all_yes = {0, full, *inputs}
    states = {inputs}
    for depth in range(1, 4):
        more = set()
        for wires in states:
            new = {full ^ x for x in wires}
            for a, b in combinations(wires, 2):
                new.update((a & b, a | b))
            all_yes.update(new)
            if depth < 3:
                more.update(wires | {x} for x in new - wires - {0, full})
        states = more
    return len(all_yes), {w >> B for w in all_yes if not w & MASK}


def trace(w, read_mask, later_mask):
    """Copy forward. Take a right-left detour on a selected one with the
    input held, then advance both heads. During the reverse scan, enter
    each cell from the right. On a mismatch with the later mask, take a
    left-right detour. A verdict is possible using the reverse scan alone.
    """
    head = moves = 0
    stop = None
    for i in range(B):
        detour = (w & read_mask) >> i & 1
        for direction, advance in (((1, 0), (-1, 0)) * detour + ((1, 1),)):
            head += direction
            moves += 1
            if moves == CAP:
                stop = (i + advance, bool(advance))
    assert head == B and moves == B + 2 * (w & read_mask).bit_count()
    later = 0
    for i in reversed(range(B)):
        head -= 1
        later += 1
        if ((w ^ later_mask) >> i) & 1:
            head -= 1
            head += 1
            later += 2
    assert head == 0 and later == B + 2 * (w ^ later_mask).bit_count()
    return moves, later, stop


def pays(a, b):
    p, t, _ = a
    q, u, _ = b
    return min(p, q) >= CAP or (p == q < CAP and min(t, u) >= BILL)


def main():
    total, yes = catalogue()
    assert (total, len(yes)) == (872, 90)
    no = set(range(1 << B)) - yes
    # The two individual feasible sets can both be large yet disjoint.
    zero = 0
    left, right = (0x5555, 0xFFFF), (0xAAAA, 0xFFFF)
    separate = []
    for m in (left, right):
        a = trace(zero, *m)
        separate.append({v for v in no if pays(a, trace(v, *m))})
    assert list(map(len, separate)) == [242, 248] and separate[0].isdisjoint(separate[1])
    print("YES full and prefix", total, len(yes))
    print("Two masks on zero, feasible sizes and intersection",
          *map(len, separate), len(set.intersection(*separate)))

    # Now test three overlapping masks. Compare true traces with the
    # cost formula, keeping one witness across all machines if it exists.
    machines = [(0x5555, 0xAAAA), (0x3333, 0x9669), (0xFF0F, 0xC3C3)]
    rows = [[trace(w, *m) for w in range(1 << B)] for m in machines]
    classes = Counter()
    for row in rows:
        for p, t, stop in row:
            if p < CAP:
                assert stop is None
                classes["low"] += 1
            elif stop[0] == B:
                assert p == CAP
                classes["arrival"] += 1
            else:
                classes["early advance" if stop[1] else "hold"] += 1
    assert all(classes[k] for k in ("arrival", "early advance", "hold", "low"))
    print("Read stops", dict(classes))
    counts = Counter()
    pool_sizes = []
    for y in sorted(yes):
        a = [row[y] for row in rows]
        if any(p < CAP and t < BILL for p, t, _ in a):
            counts["early halt"] += 1
            continue
        matches = [v for v in no if all(pays(x, row[v]) for x, row in zip(a, rows))]
        pool_sizes.append(len(matches))
        if matches:
            z = min(matches, key=lambda v: ((y ^ v).bit_count(), v))
            assert z in no and all(pays(x, row[z]) for x, row in zip(a, rows))
            counts["one common NO"] += 1
            counts["mixed alternatives"] += 0 < sum(p >= CAP for p, _, _ in a) < len(a)
        else:
            counts["no intersection"] += 1
    assert counts == {"one common NO": 83, "mixed alternatives": 36, "early halt": 7}
    assert (min(pool_sizes), max(pool_sizes)) == (1, 1643)
    print("Reference counts", dict(counts))
    print("Common NO counts, min and max", min(pool_sizes), max(pool_sizes))


if __name__ == "__main__":
    main()
