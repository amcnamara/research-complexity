"""Independent tests of immutable passages and paired block witnesses."""
from collections import Counter, defaultdict
from itertools import product

# The marker is permanent. The scanned work letter and state suffice.
# A side s=-1 is left. The entry direction is -s.
PORTS = tuple(product((-1, 1), (0, 1)))


def visit(word, entry, at=None):
    side, bit = entry
    x = (0 if side < 0 else len(word)-1) if at is None else at
    direction = -side
    trace = []
    seen = set()
    while 0 <= x < len(word):
        if (x, direction, bit) in seen:
            return "loop", trace
        seen.add((x, direction, bit))
        a = word[x]
        if a == 5:
            return "halt", trace
        if a == 4:
            trace.append((x, x, a, a))
            continue
        if a == 3 and bit:
            # Two stationary changes restore the original letter.
            trace.extend(((x, x, a, 0), (x, x, 0, a)))
        if a == 2:
            direction *= -1
        if a == 1:
            # A same-symbol stationary write, followed by a real move.
            trace.append((x, x, a, a))
            bit ^= 1
        trace.append((x, x+direction, a, a))
        x += direction
    return (direction, bit), trace


def response(word, port):
    result, trace = visit(word, port)
    return (result if isinstance(result, tuple) and
            all(old == new for _, _, old, new in trace) else None)


def table(word):
    return tuple(response(word, p) for p in PORTS)


def passages():
    totals = Counter()
    for width in range(1, 7):
        classes = defaultdict(list)
        for w in product(range(5), repeat=width):
            classes[table(w)].append(w)
            totals["words"] += 1
        for key, words in classes.items():
            live = [p for p, q in zip(PORTS, key) if q is not None]
            if not live:
                continue
            for a, b in zip(words, words[1:]+words[:1]):
                if a == b:
                    continue
                # Repeated visits in both orders, with no reload.
                physical = list(b)
                for p in live + live[::-1]:
                    qa, ta = visit(a, p)
                    qb, tb = visit(physical, p)
                    for x, y, old, new in tb:
                        assert physical[x] == old == new
                        physical[x] = new
                    assert qa == qb == key[PORTS.index(p)]
                    assert physical == list(b)
                    totals["visits"] += 1
                    totals["returns to entry side"] += p[0] == qa[0]
                    totals["unequal durations"] += len(ta) != len(tb)
                    totals["unequal moves"] += (sum(x != y for x, y, _, _ in ta) !=
                                                sum(x != y for x, y, _, _ in tb))
    assert min(totals.values()) > 0

    # Omitting returns confuses a bounce with a loop.
    def through(w):
        return tuple(q if q and q[0] != p[0] else None for p, q in zip(PORTS, table(w)))
    left = (-1, 0)
    assert through((2,)) == through((4,)) and table((2,)) != table((4,))
    assert visit((2,), left)[0] == (-1, 0) and visit((4,), left)[0] == "loop"
    # A through-table cannot take the place of recording a cut block.
    a, b = (1, 1, 0), (0, 1, 1)
    assert table(a) == table(b) and visit(a, left, 1)[0] != visit(b, left, 1)[0]
    assert table((4,)) == table((5,))
    assert visit((4,), left)[0] == "loop" and visit((5,), left)[0] == "halt"
    # The final tape can be identical even though a write has occurred.
    assert response((3,), (-1, 1)) is None and visit((3,), (-1, 1))[0] == (1, 1)
    assert response((1,), left) == (1, 1)
    print("complete local response checks", dict(totals))


# Two adjacent blocks and their bounding edges. The last movement
# can complete the crossing threshold for both blocks simultaneously.
BLOCKS = ((1, 2), (3, 4))
WALK = (0, 1, 0, 1, 2, 1, 2, 3, 4, 5, 4, 3, 2)
CUT = (1, 0, 1, 1, 0, 1)


def scan(marker, rules):
    steps = []
    data = list(marker)
    visited = set()
    for n, (x, y) in enumerate(zip(WALK, WALK[1:])):
        v = data[x]
        k = rules[x-1] if 1 <= x <= 4 and x not in visited else 0
        visited.add(x)
        if k == 1:
            steps.append((x, x, v, v, n))
        if k == 2:
            steps.append((x, x, v, 1-v, n))
            steps.append((x, x, 1-v, v, n))
        if k == 3:
            data[x] = 1-v
        steps.append((x, y, v, data[x], n))
    return steps


def recompute(marker, steps):
    hits = Counter(max(x, y) for x, y, *_ in steps if x != y)
    arrival = {z for z in range(len(marker)) if marker[z] != CUT[z]}
    edits = {(x, v, w) for x, y, v, w, n in steps if v != w}
    out = {}
    for a, b in BLOCKS:
        inside = set(range(a, b+1))
        old = inside & arrival
        new = {(x, v, w) for x, v, w in edits if x in inside}
        if old and new and min(hits[e] for e in range(a, b+2)) >= 2:
            out[a] = old, new
    return out


def blocks():
    totals = Counter()
    for bits in product((0, 1), repeat=4):
        marker = (CUT[0], *bits, CUT[-1])
        for rules in product(range(4), repeat=4):
            xs = scan(marker, rules)
            # Alter the unprotected outside excursion before reaching 0.
            ys = [(-1, -2, 0, 0, -3), (-2, -1, 0, 0, -2), (-1, 0, 0, 0, -1)] + xs
            assert [e for e in ys if 0 <= e[0] <= 5] == xs
            pair = recompute(marker, xs)
            assert pair == recompute(marker, ys)
            assert recompute(marker, xs[:-1]) == {}
            direct = {lo for lo, hi in BLOCKS if any(marker[x] != CUT[x] for x in (lo, hi))
                      and any(rules[x-1] in (2, 3) for x in (lo, hi))}
            assert pair.keys() == direct
            for run in (xs, ys):
                bill = sum(x != y and max(x, y) in direct for x, y, *_ in run)
                assert 2*len(pair) <= bill <= sum(x != y for x, y, *_ in run)
            totals["histories"] += 1
            totals["jump of two"] += len(pair) == 2
            totals["disjoint witness sets"] += sum(
                not old.intersection(x for x, _, _ in edits) for old, edits in pair.values())
            totals["stationary only"] += sum(
                all(rules[x-1] == 2 for x, _, _ in edits) for _, edits in pair.values())
    assert min(totals.values()) > 0
    print("block checks", dict(totals))


if __name__ == "__main__":
    passages()
    blocks()
