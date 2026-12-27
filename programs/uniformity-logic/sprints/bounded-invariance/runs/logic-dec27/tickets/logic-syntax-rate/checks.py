"""Finite adverse cases for rate.md and weights.md. Run with Python 3."""
from collections import defaultdict
from functools import cache
from itertools import product


def words(n):
    return map("".join, product("01", repeat=n))


def relation_checks():
    # Bit masks encode rows. Exhaust both letters of every two-state graph.
    def apply(r, x):
        return (r[0] if x & 1 else 0) | (r[1] if x & 2 else 0)

    def mul(r, s):
        return tuple(apply(s, x) for x in r)

    def rank(r):
        return len({apply(r, x) for x in range(4)})

    complete = forbidden = markers = 0
    for a, b in product(list(product(range(4), repeat=2)), repeat=2):
        if not ((a[0] | b[0]) & 2 and (a[1] | b[1]) & 1):
            continue
        monoid, todo = {(1, 2)}, [(1, 2)]
        while todo:
            s = todo.pop()
            for letter in a, b:
                t = mul(s, letter)
                if t not in monoid:
                    monoid.add(t)
                    todo.append(t)
        if (0, 0) in monoid:
            forbidden += 1
            continue
        complete += 1
        least = min(map(rank, monoid))
        candidates = [e for e in monoid if rank(e) == least and mul(e, e) == e]
        assert candidates
        for e in candidates:
            markers += 1
            rows = set(e) - {0}
            assert rows
            for x in rows:
                assert apply(e, x) == x
                assert all(x == y or not (x & y) for y in rows)
                assert all(not (x & (1 << j)) or e[j] in (0, x) for j in range(2))
            orbit = defaultdict(set)
            for u in monoid:
                g = mul(mul(e, u), e)
                perm = {x: apply(g, x) for x in rows}
                assert set(perm.values()) == rows
                assert g == tuple(perm.get(x, 0) for x in e)
                for x in rows:
                    orbit[x].add(perm[x])
            assert all(orbit[x] == rows for x in rows)
    print(f"Strongly connected pairs: {complete} complete, {forbidden} with a forbidden word")
    print(f"Minimum-image idempotents checked: {markers}")


def weight_checks():
    # Two classes, two states per class, all choices of next copy.
    # A 1 interchanges the classes. A 0 gives opposite gains in them.
    # Endpoint potentials also distinguish states in the same class.
    @cache
    def best(s, t, w):
        if not w:
            return 0 if s == t else None
        lane = s // 2
        reward = (1 - 2 * lane) if w[0] == "0" else 0
        dest = lane ^ int(w[0])
        values = []
        for b in (0, 1):
            rest = best(2 * dest + b, t, w[1:])
            if rest is not None:
                values.append(reward + b - s % 2 + rest)
        return max(values, default=None)

    # "00" improves class 0, "11" improves class 1. If both choices
    # move together, their effects may cancel. Flip only the active one.
    trials = 0
    for s, t in product(range(4), repeat=2):
        for gap in ("", "0", "1", "101", "010"):
            for bits in product(("00", "11"), repeat=4):
                word = "".join(bits[:2]) + gap + "".join(bits[2:])
                value = best(s, t, word)
                expected = s // 2 ^ (gap.count("1") % 2)
                assert (value is not None) == (expected == t // 2)
                if value is None:
                    continue
                for slot in (s // 2, 2 + expected):
                    high = "11" if slot % 2 else "00"
                    if bits[slot] == high:
                        continue
                    other = list(bits)
                    other[slot] = high
                    changed = "".join(other[:2]) + gap + "".join(other[2:])
                    assert best(s, t, changed) == value + 2
                    trials += 1
    print(f"Endpoint-preserving positive changes: {trials}")


# A fixed two-head automaton. After initialization it consumes two bits
# with no leader moves, then consumes two with four leader moves.
# A final bit decides between a stationary loop and growth into a halt.
def history(w):
    tape = "<" + w + ">"
    q = t = l = 0
    seen = set()
    trace = []
    while True:
        point = (q, t, l)
        trace.append(point)
        if q in ("reject", "accept") or point in seen:
            return trace
        seen.add(point)
        if tape[l] == ">":
            q = "reject"
        elif q == 13:
            if tape[l] == "1":
                q = "accept" if tape[t] == "0" else "reject"
                l += 1
        else:
            t += int(q in (0, 7, 8, 10, 12))
            l += int(q not in (7, 8))
            q += 1


def check_tapes():
    truncated = marker = 0
    for n in range(13):
        for w in words(n):
            path = history(w)
            for j, (_, t, l) in enumerate(path[1:], 1):
                _, old_t, old_l = path[j - 1]
                if l - t <= old_l - old_t:
                    continue
                # Expose a right marker, or either bit, on this very move.
                # Only compare instructions and positions through arrival.
                for last in ("", "0", "1"):
                    trial = w[:l-1] + last
                    assert history(trial)[:j+1] == path[:j+1]
                    truncated += 1
                marker += int(l == n + 1)
    print(f"Growth prefix comparisons: {truncated}, including {marker} original marker landings")

    groups = defaultdict(list)
    for w in words(12):
        tape = "<" + w
        trace = history(w)
        boundaries = tuple((q, tape[t], tape[l]) for q, t, l in
                           (trace[7], trace[9], trace[13]))
        # Initial heads at 1 and 7. Blocks consume positions 2,3 and 4,5.
        # Z consists of 6,7. Final leader position is 11.
        assert trace[7] == (7, 1, 7) and trace[13] == (13, 5, 11)
        record = (boundaries, (0, 4), tape[6:8], "", tape[4:6])
        groups[record].append(w)
    collisions = changed_both = 0
    for group in groups.values():
        for a, b in product(group, repeat=2):
            if a == b:
                continue
            mixed = a[:7] + b[7:]
            assert history(mixed)[:8] == history(a)[:8]
            assert mixed[4:11] == b[4:11]
            assert history(mixed)[13:] == history(b)[13:]
            collisions += 1
            changed_both += int(a[1:5] != b[1:5] and a[7:11] != b[7:11])
    assert changed_both > 0
    print(f"Mixed replays: {collisions}, including {changed_both} changing both strings")


if __name__ == "__main__":
    relation_checks()
    weight_checks()
    check_tapes()
