"""Finite falsification tests for address.md. Run with python3 -B replay.py."""
from collections import Counter
from itertools import product
from random import Random

LETTERS = "01#"
STATES = range(4)
WALL, PATH = -1, -2
counts = Counter()


def sample(rng, size):
    # Walls stall forever. Long corridors keep head direction in the state.
    table = {}
    for q, b in product(STATES, LETTERS):
        table[q, b, WALL] = (q, WALL, 0, 0)
        table[q, b, PATH] = (q, PATH, (1 if q & 1 else -1), 0)
        for x in range(12):
            y = x ^ int(rng.random() < 0.30)
            # 0 stay on input, 1 request advance, 2/3 terminal reject/accept.
            op = rng.choice(([0] * 10 + [1] * 6 + [2, 3]) if b != "#"
                            else ([0] * 4 + [1] * 5 + [2] * 4 + [3] * 4))
            p = rng.randrange(4)
            step = rng.choice([0, -1 if not p & 1 else 1] * 2 + [-1, 1])
            if op >= 2:
                y, step = x, 0
            table[q, b, x] = (p, y, step, op)
    tape = [WALL]
    stations = []
    for j in range(size):
        tape.extend([PATH] * rng.choice([0, 0, 1, 4, 43, 83]))
        stations.append(len(tape))
        tape.append(rng.randrange(12))
    tape += [PATH] * rng.choice([0, 5, 41]) + [WALL]
    return table, tuple(tape), rng.choice(stations), rng.choice(STATES)


def direct(machine, word):
    """Evaluate the actual step table. Track history separately from the tape."""
    table, tape, x, q = machine
    seen, old, events, changes = set(), set(), [], []
    j = 0
    image = list(tape)
    memory = tuple(image)
    while (q, x, j, memory) not in seen:
        seen.add((q, x, j, memory))
        b = word[j]
        t = image[x]
        p, y, step, op = table[q, b, t]
        if op >= 2:
            counts["halts at marker" if b == "#" else "early halts"] += 1
            events.append((x, len(old)))
            return op - 2, events, changes
        advance = op == 1 and b != "#"
        if x in old or y != t or advance:
            events.append((x, len(old)))
        if x in old:
            counts["old visits"] += 1
        if op == 1 and b == "#":
            counts["marker advance attempts"] += 1
        if y != t:
            if x in old:
                counts["rewrites"] += 1
            old.add(x)
            changes.append(x)
            counts["restores"] += int(y == tape[x])
            counts["advancing writes"] += int(advance)
            image[x] = y
            memory = tuple(image)
        x, q = x + step, p
        j += int(advance)
    counts["divergent runs"] += 1
    return None, events, changes


def frozen(machine):
    """Compute all pre-event jumps on the ORIGINAL tape (finite walls here)."""
    table, tape, root, _ = machine
    edges = []
    for s in range(len(tape)):
        dest = {v for v in (s - 1, s + 1) if 0 <= v < len(tape)}
        for q, b in product(STATES, LETTERS):
            x = s
            seen = set()
            while (x, q) not in seen:
                seen.add((x, q))
                p, y, step, op = table[q, b, tape[x]]
                if op >= 2 or y != tape[x] or (op == 1 and b != "#"):
                    dest.add(x)
                    break
                x, q = x + step, p
            else:
                counts["infinite frozen walks"] += 1
        assert len(dest) <= 3 * len(STATES) + 2
        edges.append(dest)
    cuts = [set() for _ in tape]
    for x, dest in enumerate(edges):
        for y in dest:
            for b in range(min(x, y), max(x, y)):
                cuts[b].add(y)
    assert max(map(len, cuts)) <= 6 * len(STATES) + 2
    dist = {root: 0}
    todo = [root]
    for x in todo:
        for y in edges[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                todo.append(y)
    return dist


def describe(machine, sites):
    table, tape, start, initial = machine
    index = {site: i for i, site in enumerate(sites)}
    answers = {}
    for u, direction, q0, b in product(sites, (-1, 1), STATES, LETTERS):
        x, q = u + direction, q0
        seen = set()
        answer = None
        if x in index:
            counts["empty gap entries"] += 1
        while 0 <= x < len(tape) and (x, q) not in seen:
            if x in index:
                assert index[x] in (index[u], index[u] + direction)
                answer = (x != u, q)
                break
            seen.add((x, q))
            p, value, step, code = table[q, b, tape[x]]
            if value != tape[x] or code >= 2 or (code == 1 and b != "#"):
                counts["gap event abort replies"] += 1
                break
            x, q = x + step, p
        counts["nonempty returns"] += int(bool(seen) and answer is not None)
        counts["same-side returns"] += int(answer is not None and x == u)
        answers[index[u], direction, q0, b] = answer
    # No distances, physical positions, cost data or unlisted symbols.
    return tuple(tape[u] for u in sites), initial, index[start], answers


def truncated(table, description, word, budget):
    contents, q, slot, answers = description
    cursor = mask = 0
    seen = set()
    while (slot, q, contents, cursor, mask) not in seen:
        seen.add((slot, q, contents, cursor, mask))
        letter = word[cursor]
        q, value, step, op = table[q, letter, contents[slot]]
        if op >= 2:
            return op == 3
        if contents[slot] != value:
            contents = contents[:slot] + (value,) + contents[slot + 1:]
            mask |= 1 << slot
            if mask.bit_count() > budget:
                return False
        if op == 1 and letter != "#":
            cursor += 1
        if step:
            reply = answers[slot, step, q, word[cursor]]
            if reply is None:
                counts["abort during simulation"] += 1
                return False
            through, q = reply
            if through:
                slot += step
    counts["detected repeats"] += 1
    return False


def check(machine, n):
    table, tape, start, _ = machine
    dist = frozen(machine)
    assert dist[start] == 0 and len(dist) == len(tape)
    runs = {}
    for bits in product("01", repeat=n):
        w = "".join(bits) + "#"
        runs[w] = direct(machine, w)
    counts["direct"] += len(runs)
    for e in (0, 1, 2, 4, 8, 12):
        radius = 2 * (n + e + 1)
        sites = sorted(k for k, d in dist.items() if d <= radius)
        counts["omitted positions"] += len(tape) - len(sites)
        desc = describe(machine, sites)
        for w, (accepted, events, writes) in runs.items():
            for x, sofar in events:
                if sofar <= e:
                    assert dist[x] <= radius
                    counts["event checks"] += 1
            answer = truncated(table, desc, w, e)
            assert answer == (accepted == 1 and len(set(writes)) <= e)
            counts["predictions"] += 1
            counts["listed"] += answer
            counts["excluded positives"] += int(accepted == 1 and not answer)
    # A deliberately too-small set can only lose positives.
    desc = describe(machine, [start])
    for w, (accepted, _, _) in runs.items():
        ans = truncated(table, desc, w, len(tape))
        assert not ans or accepted == 1
        counts["lost by shrinking"] += int(accepted == 1 and not ans)


if __name__ == "__main__":
    rng = Random(174645)
    for num in range(320):
        check(sample(rng, 6 + num % 11), num % 7)
    for k in ("old visits", "restores", "rewrites", "advancing writes", "marker advance attempts",
              "same-side returns", "nonempty returns", "gap event abort replies", "detected repeats",
              "excluded positives", "lost by shrinking"):
        assert counts[k] > 0, k
    for k in sorted(counts):
        print(k, counts[k])
