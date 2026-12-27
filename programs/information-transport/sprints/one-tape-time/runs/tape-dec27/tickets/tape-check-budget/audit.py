"""Check paired records on all seeds for k=2 and a local bounded-choice control."""
from collections import Counter, defaultdict
from itertools import combinations, product
from typing import NamedTuple

counts = Counter()
SELECTORS = tuple(product(range(2), repeat=2))


def images(v):
    # At modulus two both doubled terms vanish.
    return v, v, v ^ 2, v, v ^ 1


def data(u):
    out = []
    for half in (u[:4], u[4:]):
        out.extend(half[t] for v in range(4) for t in images(v))
        out.extend(half)
    return tuple(out)


def passes(block, b):
    return all(block[5*v+j] == block[20+images(v)[j]]
               for v in range(4) for j in ((0, 3, 4) if b else (0, 1, 2)))


def valid(word):
    return all(passes(word[24*i:24*(i+1)], word[48+i]) for i in (0, 1))


def flags(cell):
    # Each cell has a fixed 24-bit alphabet. Evaluate the two flags
    # independently of passes(), using the explicit port permutations.
    t = [(cell >> i) & 1 for i in range(24)]
    y = t[20:]
    ok0 = ok1 = True
    for v in range(4):
        a, b, c, d, e = t[5*v:5*v+5]
        ok0 &= a == b == y[v] and c == y[(v+2) % 4]
        ok1 &= a == d == y[v] and e == y[v+1 if v % 2 == 0 else v-1]
    return int(ok0) + 2 * int(ok1)


def site(i, guess):
    block, j = divmod(i, 24)
    v = j//5 if j < 20 else j-20
    right = v//2
    if guess == 0 and j in (2, 7, 12, 17):
        right ^= 1
    return 4*block + right


def options(state, symbol, b):
    """Only the state and scanned letters are arguments. A finite phase
    counter tracks the prescribed walk, including any branch on its timing.
    Each option gives control, written symbol, displacement, input advance.
    """
    phase, x = state

    def act(next_phase, value=symbol, move=0, take=0):
        return ((next_phase, x+move), value, move, take)

    def towards(dest):
        return int(x < dest) - int(dest < x)

    match phase:
        case ("start",):
            if b == 1:
                return [act(("load", 0, g), move=g) for g in (0, 1)]
            return [act(("load", 0, -1))]
        case ("load", i, g):
            dest = site(i, g)
            if x != dest:
                return [act(phase, move=towards(dest))]
            new = symbol | (b << (i % 24))
            if i % 24 == 23:
                # In block zero under guess one each checked equality stays
                # within one row. A missing row of all zeros passes. Carry
                # only the right row's validity flag to keep ignored ports
                # free to vary across the two tiles.
                if i == 23 and g == 1:
                    return [act(("join", 0, g, flags(new) & 2), 0, -1, 1)]
                # Otherwise carry the updated right symbol to the left.
                return [act(("join", i//24, g, new), new, -1, 1)]
            walk = towards(site(i+1, g)) if i % 3 else 0
            if g == -1 and i % 24 == 19:
                walk = 0
            return [act(("load", i+1, g), new, walk, 1)]
        case ("join", i, g, other):
            after = ("load", 24, g) if i == 0 else ("first", g)
            if i == 0 and g == 1:
                return [act(after, flags(symbol) & other)]
            return [act(after, flags(symbol | other))]
        case ("first", g):
            return [act(("last", g, b), take=1)]
        case ("last", g, a):
            return [act(("choose", g, a, b), take=1)]
        case ("choose", g, a, c):
            assert b == 2
            order = (0, 1) if a else (1, 0)
            def begin(good):
                return act(("test", (a, c), order, good), take=1)
            if g == -1 and a:
                return [begin(c == w) for w in range(2)]
            return [begin(g == -1 or g == a)]
        case ("test", bits, left, good):
            assert b == 2
            idx = left[0]
            if x != 4*idx:
                return [act(phase, move=towards(4*idx), take=1)]
            new = good and bool(symbol & (1 << bits[idx]))
            after = ("test", bits, left[1:], new) if len(left) > 1 else ("done", new)
            return [act(after, 0, take=1)]
        case _:
            raise AssertionError(phase)


class Step(NamedTuple):
    x: int
    i: int
    symbol: int
    move: int
    cursor: int
    used: int
    post: tuple
    value: int


def run(word, w):
    state, x, i, used = (("start",), -2), -2, 0, 0
    tape, history = defaultdict(int), []
    while state[0][0] != "done":
        assert state[1] == x and -2 <= x <= 5 and len(history) < 180
        b = word[i] if i < 50 else 2
        acts = options(state, tape[x], b)
        assert len(acts) in (1, 2)
        if len(acts) == 2:
            assert used == 0
            used = 1
            counts["early branch" if i == 0 else "late branch"] += 1
            act = acts[w]
        else:
            act = acts[0]
        state, value, move, take = act
        assert move in (-1, 0, 1) and take in (0, 1)
        j = i + int(b != 2 and take)
        history.append(Step(x, i, tape[x], move, j, used, state, value))
        tape[x] = value
        i, x = j, x + move
    counts["unused"] += int(used == 0)
    assert i == 50
    return state[0][1], history


def record(word, hist, width, shift, diff):
    def tile(x):
        return (x + 2 + shift)//width

    version, tape, labels, fields, visits = Counter(), defaultdict(int), [], [], []
    start = 0
    for h, step in enumerate(hist):
        x, i, old, move, j, used, state, value = step
        t = tile(x)
        label = t, version[t]
        assert old == tape[x]
        tape[x] = value
        direction = tile(x+move) - t
        snap = None
        if i < 48 and i != j:
            labels.append(label)
            block, idx = divmod(i, 24)
            if block in diff and idx == 19:
                freq = Counter(z[0] for z in labels[24*block:j:5])
                chosen = min(freq, key=lambda z: (-freq[z], z))
                lo = chosen * width - shift - 2
                snap = chosen, tuple(tape[z] for z in range(lo, lo+width)), x+move
                version[chosen] += 1
                counts["tied"] += int(bool(direction))
                counts["remote"] += int(chosen != tile(x+move))
        if direction or snap or h == len(hist)-1:
            held = word[j] if j < 50 else 2
            fields.append((direction, state, j, held, used, snap))
            visits.append((label, hist[start:h+1]))
            counts["empty visits"] += int(j == hist[start].i)
            start = h+1
    assert len(labels) == 48 and start == len(hist)
    return tuple(fields), tuple(labels), visits


def separated(labels, diff):
    result = set()
    for i in diff:
        t, bad = set(), 0
        block = labels[24*i:24*(i+1)]
        zero = block[:20:5]
        for v in range(4):
            bad += len(set(block[5*v:5*v+5])) > 1
            for j, w in enumerate(images(v)):
                if block[5*v+j] != block[20+w]:
                    t.add(w)
        gap = sum(zero[v] != zero[w] for v in range(4) for w in images(v)[1:])
        largest = max(Counter(zero).values())
        assert largest <= len(t)
        assert gap <= 4*(bad+len(t))
        assert 4 <= largest+56*gap <= 225*len(t)+224*bad
        counts["broken"] += bad
        result.update(4*i+v for v in t)
    return result


def groups_for(records, width, shift, w, pair):
    diff = {i for i in (0, 1) if pair[0][i] != pair[1][i]}
    groups = defaultdict(list)
    stripped = defaultdict(set)
    for seed, histories in records.items():
        if not all((b, w) in histories for b in pair):
            continue
        parts = [record(data(seed)+b, histories[b, w], width, shift, diff) for b in pair]
        key = tuple(p[0] for p in parts)
        assert parts[0][1] == parts[1][1]
        groups[key].append((seed, parts[0][1], tuple(p[2] for p in parts)))
        counts["records"] += 1
    for next_key, members in groups.items():
        counts["classes"] += 1
        u, labels, visits = members[0]
        fixed = separated(labels, diff)
        # Keep the location and other fields but delete the saved work image.
        weaker = tuple(tuple((direct, q, j, held, used, (snap[0], snap[2]) if snap else None)
                             for direct, q, j, held, used, snap in fields)
                       for fields in next_key)
        for candidate, _, _ in members:
            stripped[weaker].add(tuple((i, candidate[i]) for i in sorted(fixed)))
        assert len(members) <= 1 << (8-len(fixed))
        if len(members) == 1:
            continue
        counts["shared classes"] += 1
        for v, copy, other in members[1:]:
            assert labels == copy and all(u[i] == v[i] for i in fixed)
            for tag in set(labels):
                raw = tuple(a if z == tag else b for a, b, z in zip(data(u), data(v), labels))
                for b, xs, ys in zip(pair, visits, other):
                    assert len(xs) == len(ys)
                    assembled = []
                    for (x, first), (y, second) in zip(xs, ys):
                        assert x == y
                        assembled.extend(first if x == tag else second)
                    ok, actual = run(raw+b, w)
                    assert ok and valid(raw+b) and actual == assembled
                    counts["splices"] += 1
                    counts["changed splices"] += int(data(u) != raw != data(v))
                    counts["outside source"] += int(raw != data(raw[20:24]+raw[44:48]))

    counts["conflict without image"] += sum(len(vals) > 1 for vals in stripped.values())


def frequency_check():
    # Both frequency images must be distinct even after modular reduction.
    for k in range(2, 130):
        images_seen = set()
        s = k//8
        for x, y in product(range(-s, s+1), repeat=2):
            if x == y == 0:
                continue
            for t in (-2, 2):
                a, b = (x, y+t*x) if abs(x) >= abs(y) else (x+t*y, y)
                point = a % k, b % k
                assert point != (0, 0) and point not in images_seen
                images_seen.add(point)
        assert len(images_seen) == 2*((2*s+1)**2-1)
        counts["images"] += len(images_seen)


def main():
    records = defaultdict(dict)
    for seed in product(range(2), repeat=8):
        for w in range(2):
            prefix = None
            for b in SELECTORS:
                word = data(seed)+b
                ok, path = run(word, w)
                stop = next(t+1 for t, step in enumerate(path) if step.cursor == 48)
                if prefix is None:
                    prefix = path[:stop]
                assert prefix == path[:stop]
                if ok:
                    records[seed][b, w] = path
                counts["trials"] += 1
        assert {b for b, _ in records[seed]} == set(SELECTORS)
    print("direct", dict(counts))
    counts.clear()
    # Check one altered data bit at every position, including ignored ports.
    for b in SELECTORS:
        for j in range(48):
            word = tuple(int(i == j) for i in range(48)) + b
            ok = [run(word, w)[0] for w in range(2)]
            assert any(ok) == valid(word)
    print("alterations", 4*48)
    counts.clear()
    for width in range(1, 6):
        for shift in range(width):
            for w in range(2):
                for pair in combinations(SELECTORS, 2):
                    groups_for(records, width, shift, w, pair)
    frequency_check()
    print("paired", dict(sorted(counts.items())))
    for name in ("splices", "changed splices", "outside source", "tied", "remote",
                 "empty visits", "broken", "conflict without image"):
        assert counts[name] > 0, name


if __name__ == "__main__":
    main()
