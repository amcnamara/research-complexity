"""Independent finite checks of stopped intervals and adaptive erasure records."""
from collections import Counter, defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def lag(i, t):
    q = i - t
    return q > 0 and (q & (q-1)) == 0


def pivots(colors):
    n = len(colors)
    d = n.bit_length() - 1
    assert n == 2**d and d >= 1

    def split(start, width):
        if width == 1:
            return []
        q = width // 2
        l = sum(colors[start:start+q])
        r = sum(colors[start+q:start+width])
        # |l-r|/width >= 1/(4 sqrt(d)), tested inclusively using integers.
        if 16*d*(l-r)**2 >= width**2:
            return [(i, i+q) for i in range(start, start+q) if colors[i] != colors[i+q]]
        # Later blocks first makes the resulting minor upper triangular.
        return split(start+q, q) + split(start, q)

    pairs = split(0, n)
    assert 4096*d*len(pairs)**2 >= 9*n**2
    side = max((0, 1), key=lambda bit: sum(colors[x] == bit for x, _ in pairs))
    kept = [(x, y) for x, y in pairs if colors[x] == side]
    assert 2*len(kept) >= len(pairs)
    for i, (x, y) in enumerate(kept):
        assert colors[y] != side and lag(y, x)
        assert not any(lag(y, earlier) for earlier, _ in kept[:i])


def check_colors():
    total = 0
    for n in (2, 4, 8, 16):
        for colors in product((0, 1), repeat=n):
            if n <= 8*sum(colors) <= 7*n:
                pivots(colors)
                total += 1
    print("balanced colorings checked", total)


def predicate(word):
    # The unique exceptional word at each positive length is all zeros.
    if not word:
        return 0
    return (len(word) % 2) ^ int("1" in word)


def trace(scripts):
    """Give each bit its visit of origin, and keep actual reply histories.
    '?' submits. 'a' appends the most recent reply in that same visit.
    """
    word, calls, histories = [], [], []
    layout, boundaries = [], []
    for i, script in enumerate(scripts):
        replies, made = [], 0
        first = None
        for ch in script:
            if ch == "?":
                if first is None:
                    first = made
                reply = predicate("".join(b for _, b in word))
                replies.append(reply)
                calls.append((tuple(word), i, reply))
                word, made = [], 0
            else:
                word.append((i, str(replies[-1]) if ch == "a" else ch))
                made += 1
        histories.append(tuple(replies))
        layout.append((first, made))
        boundaries.append((len(calls), len(word)))

    # First-call layout. Ignore every unsubmitted tail length.
    last = max((i for i, replies in enumerate(histories) if replies), default=-1)
    first_log = tuple((p, k if i < last else None, histories[i][:1])
                      for i, (p, k) in enumerate(layout))
    marked = [call for j, call in enumerate(calls) if not j or calls[j-1][1] != call[1]]
    assert len(marked) <= len(scripts)
    assert sum(len(c[0]) for c in marked) <= sum(len(c[0]) for c in calls)

    # Source convention, independently reconstructed from boundary observations.
    junctions, spanning = [], []
    prev = None
    for j, length in boundaries[:-1]:
        if not length:
            junctions.append(("empty",))
            prev = None
        elif j == len(calls):
            junctions.append(("tail", prev == j))
            prev = j
        else:
            bits, _, reply = calls[j]
            junctions.append(("live", length, len(bits), reply, prev == j))
            if prev != j:
                spanning.append(calls[j])
            prev = j
    assert spanning == [c for c in calls if c[0] and c[0][0][0] < c[1]]
    return tuple(histories), ((first_log, marked), (tuple(junctions), spanning))


def row_labels(calls, owners):
    # Only the all-zero projection is occupied at positive lengths.
    return tuple(all(b == "0" for v, b in bits if owners[v] == 0) for bits, _, _ in calls)


def group_checks():
    menu = ["".join(seq) for k in range(3) for seq in product("01?", repeat=k)]
    menu += ["?a?", "0?a", "1?a", "0?0?0", "1?1?1"]
    paths = {s: trace(s) for s in product(menu, repeat=3)}
    for convention in (0, 1):
        counts = Counter()
        for owners in ((0, 1, 0), (1, 0, 1), (0, 1, 1)):
            groups = defaultdict(list)
            for s, (hist, logs) in paths.items():
                if not any(hist):
                    continue
                record, calls = logs[convention]
                groups[record].append((s, hist, row_labels(calls, owners)))
            for group in groups.values():
                for left, right in product(group, repeat=2):
                    mixed = tuple((left, right)[owner][0][i] for i, owner in enumerate(owners))
                    expected = tuple((left, right)[owner][1][i] for i, owner in enumerate(owners))
                    actual = paths[mixed][0]
                    if left[2] == right[2]:
                        assert actual == expected
                        counts["checked"] += 1
                        counts["unequal call counts"] += tuple(map(len, left[1])) != tuple(map(len, right[1]))
                    elif actual != expected:
                        counts["failed without labels"] += 1
        assert all(counts[k] > 0 for k in ("checked", "unequal call counts", "failed without labels"))
        print(("first", "junction")[convention], dict(counts))


def rebuild_control():
    left, right = ("0", "", "1?"), ("1", "0?0", "1?")
    a, b = trace(left), trace(right)
    ra, rb = a[1][1][0], b[1][1][0]
    assert ra != rb and [r[:-1] for r in ra] == [r[:-1] for r in rb]
    # Misreading both records as one carried word gives default rows 01 and 11.
    assert predicate("01") == predicate("11") != predicate("00")
    assert a[1][0][0] != b[1][0][0]
    mixed = trace((left[0], right[1], left[2]))
    assert mixed[0][1] != b[0][1]
    print("rebuild control", ra, rb, mixed[0])


def strip(bits):
    """A finite run fragment with work heads 0,0,1 | 2 | 1 | 0,1,2.
    The vertical bars separate four visits. Cursor 2 pauses at the first
    crossing. The stop after consuming pair 3 hands the strip to the suffix.
    """
    a, b, c, d, e, f, g, h, u, v = bits
    data = ((0, 0), (a, 0), (b, c), (d, 0), (e, f), (g, 0), (h, 0))
    # u and v are private choices of the first and second owners.
    scripts = (str(a), str(v), str(d), "?a?")
    replies, logs = trace(scripts)
    first, calls = logs[0]
    labels = row_labels(calls, (0, 1, 0, 1))
    assert len(calls) == 1 and calls[0][0] == ((0, str(a)), (1, str(v)), (2, str(d)))

    tape = [0, 0, 0]
    visits = [[], [], [], []]
    pos = cursor = 0

    def step(owner_visit, val, move, advance):
        nonlocal pos, cursor
        visits[owner_visit].append((pos, cursor, data[cursor], tape[pos], val))
        tape[pos] = val
        pos += move
        cursor += advance

    step(0, 0, 0, 1)
    step(0, a ^ u, 1, 1)
    step(0, 0, 1, 0)
    step(1, b ^ v, -1, 1)
    step(2, d, -1, 1)
    assert (pos, cursor) == (0, 4)
    snapshot = tuple(tape[:2])
    step(3, replies[3][0], 1, 1)
    step(3, replies[3][0], 1, 1)
    step(3, replies[3][1], 0, 1)
    assert cursor == len(data)
    # Positions, control, ownership, final marker and all move flags are fixed.
    common = (first, labels, data[0], data[3], data[4])
    return (common, snapshot, data[2]), tuple(zip(visits, replies))


def check_strip():
    paths = {s: strip(s) for s in product((0, 1), repeat=10)}
    for omitted in (None, 1, 2):
        groups = defaultdict(list)
        for choices, (record, _) in paths.items():
            fields = tuple(field for i, field in enumerate(record) if i != omitted)
            groups[fields].append(choices)
        checked = failures = novel = 0
        for group in groups.values():
            for l, r in product(group, repeat=2):
                mixed = tuple(l[i] if i in (0, 3, 8) else r[i] for i in range(10))
                expected = tuple(paths[who][1][j] for j, who in enumerate((l, r, l, r)))
                failures += paths[mixed][1] != expected
                checked += 1
                novel += mixed != l and mixed != r
        assert novel > 0
        assert (failures == 0) == (omitted is None)
        print("strip", {None: "full", 1: "no snapshot", 2: "no held pair"}[omitted],
              "checked", checked, "failed", failures, "new combinations", novel)


if __name__ == "__main__":
    check_colors()
    group_checks()
    rebuild_control()
    check_strip()
