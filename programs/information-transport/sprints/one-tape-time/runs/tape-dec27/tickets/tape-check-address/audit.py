"""Exercise the proof on one fixed control for d=2. Run with python3 -B audit.py."""
from collections import Counter, defaultdict
from itertools import combinations, product

counts = Counter()
IDS = range(4)


def bits(value):
    return f"{value:02b}"


def layout(rows, style):
    """Unbounded blank rays beyond two turns. Each style changes the geometry."""
    home = (-23, 0, 100)[style]
    tape = {home: "H"}
    for sign in (-1, 1):
        x = home
        for j in range(2):
            row = rows[2 * (sign > 0) + j]
            for k, b in enumerate(bits(row)):
                pad = (2, 23, 3 + (x + row + k) % 6)[style]
                x += sign * (pad + 1)
                # Uppercase tokens trigger a quiet one-cell backtrack.
                tape[x] = ("AB" if style == 2 else "ab")[int(b)]
                x += sign
                tape[x] = "W" if k == 0 and row == 3 else "S"
        tape[x + sign * (style + 1)] = "T"
    return home, tape


def step(q, a, b):
    """Only control, scanned work letter and current input. Return
    control, written symbol, displacement and requested input advance.
    """
    match q:
        case ("start",):
            assert a == "H"
            return ("second", 2 * int(b) - 1), "h", 0, 1
        case ("second", s):
            assert a == "h"
            return ("find", s, 2 * int(b), 0), "H", s, 1
        case ("find", s, skip, col):
            if skip:
                return ("find", s, skip - int(a in "SW"), col), a, s, 0
            if a == ".":
                return q, a, s, 0
            assert a in "abAB"
            good = (a.lower() == "b") == (b == "1")
            return ("back" if a.isupper() else "check", s, col, good), a, (
                -s if a.isupper() else s), 0
        case ("back", s, col, good):
            return ("again", s, col, good), a, s, 0
        case ("again", s, col, good):
            return ("check", s, col, good), a, s, 0
        case ("check", s, col, good):
            assert a in "SW"
            if not good:
                return ("no",), "!", s, 1
            if not col:
                return ("find", s, 0, 1), "w" if a == "W" else a, s, 1
            assert a == "S"
            return ("out", s), "*", s, 1
        case ("out", s):
            assert b == "#"
            if a == "T":
                return ("return", s), a, -s, 1
            return q, a, s, 1
        case ("return", s):
            assert b == "#"
            if a == "H":
                return ("finish", s), a, -s, 1
            return q, {"w": "W", "*": "S"}.get(a, a), -s, 1
        case ("finish", s):
            assert a == "." and b == "#"
            return ("yes",), "!", -s, 1
        case _:
            raise AssertionError(q)


def trace(prep, word):
    home, original = prep
    image = original.copy()
    q, x, j = ("start",), home, 0
    changed, log = set(), []
    while q[0] not in ("yes", "no"):
        assert len(log) < 2000  # Failing guard for this finite audit only.
        b = (word + "#")[j]
        a = image.get(x, ".")
        p, t, motion, advance = step(q, a, b)
        take = bool(advance and b != "#")
        event = take or t != a or p[0] in ("yes", "no")
        log.append((x, q, b, event))
        if t != a:
            changed.add(x)
            image[x] = t
            counts["restores"] += int(t == original.get(x, "."))
        counts["empty advances"] += int(advance and not take)
        x, q, j = x + motion, p, j + take
    if q == ("yes",):
        assert sum(image[u] != original.get(u, ".") for u in changed) == 1
        assert log[-1][0] in changed
    return q == ("yes",), len(changed), log


def activation(home, paths, budget):
    """Select one minimum-rank history per site, retaining the actual walks."""
    rank, edges = {home: 0}, {}
    for path in paths:
        active = {home}
        for j, (v, _, _, event) in enumerate(path):
            if not event or v in active:
                continue
            number = len(active)
            if v not in rank or number < rank[v]:
                start = max(i for i in range(j) if path[i][0] in active)
                segment = path[start:j+1]
                assert all(x not in active and not ev for x, _, _, ev in segment[1:-1])
                rank[v], edges[v] = number, segment
            active.add(v)
        assert len(active) <= 4 + budget + 2
    sites = tuple(sorted(rank))
    h = 4 + budget + 2
    assert max(rank.values()) < h
    labels = defaultdict(set)
    for v, segment in edges.items():
        u = segment[0][0]
        assert rank[u] < rank[v]
        first = {}
        for (x, *_), (y, q, b, _) in zip(segment, segment[1:]):
            cut = min(x, y)
            if x == y or not min(u, v) <= cut < max(u, v):
                continue
            if cut in first:
                counts["multiple passages"] += 1
            else:
                first[cut] = (y-x, q, b)
        assert len(first) == abs(u-v)
        for cut, key in first.items():
            assert key[0] == (1 if u < v else -1)
            assert key not in labels[cut]
            labels[cut].add(key)
    signatures = set()
    for j in range(len(sites) + 1):
        left = set(sites[:j])
        signed = [0] * h
        signed[0] = int(home in left)
        for v, segment in edges.items():
            u = segment[0][0]
            signed[rank[v]] += int(v in left) - int(u in left)
        assert tuple(signed) not in signatures
        signatures.add(tuple(signed))
        counts["cuts"] += 1
    return sites


def describe(prep, paths, budget):
    home, tape = prep
    sites = activation(home, paths, budget)
    slot = {x: j for j, x in enumerate(sites)}
    used = {}
    for path in paths:
        visits = [j for j, row in enumerate(path) if row[0] in slot]
        assert visits[0] == 0 and visits[-1] == len(path) - 1
        for j, k in zip(visits, visits[1:]):
            u = path[j][0]
            x, q, b, _ = path[j+1]
            if x == u:
                continue
            v, landing, held, _ = path[k]
            assert held == b and all(not a[3] for a in path[j+1:k])
            key = slot[u], x-u, q, b
            assert slot[v]-slot[u] in (0, x-u)
            result = slot[v]-slot[u], landing
            assert used.setdefault(key, result) == result
            counts["same side"] += int(u == v)
            counts["immediate"] += int(k == j+1)
    return tuple(tape.get(x, ".") for x in sites), slot[home], frozenset(used.items())


def main():
    answers, groups, shorter = {}, defaultdict(list), defaultdict(set)
    for rows in product(IDS, repeat=4):
        for style in range(3):
            prep = layout(rows, style)
            positives = {}
            for i, z in product(IDS, repeat=2):
                ok, cost, path = trace(prep, bits(i) + bits(z))
                assert ok == (z == rows[i])
                answers[rows, style, i, z] = ok, cost
                if ok:
                    assert cost == 3 + int(z == 3)
                    positives[i] = path
            for budget in (3, 4):
                cheap = [i for i in IDS if answers[rows, style, i, rows[i]][1] <= budget]
                for r in range(1, len(cheap) + 1):
                    for sample in combinations(cheap, r):
                        desc = describe(prep, [positives[i] for i in sample], budget)
                        groups[budget, r, desc].append((rows, style, sample))
                        if r == 1:
                            # Forget the newly exposed letter, but retain the rest.
                            key = desc[:2] + (frozenset((k[:3], v) for k, v in desc[2]),)
                            i = sample[0]
                            shorter[budget, key, i].add(rows[i])
                        counts["selections"] += 1

    for (budget, r, _), members in groups.items():
        fixed = {(i, rows[i]) for rows, _, sample in members for i in sample}
        assert len({rows for rows, _, _ in members}) <= 4**(4-r)
        assert {style for _, style, _ in members} == {0, 1, 2}
        for rows, style, _ in members:
            for i, value in fixed:
                ok, cost = answers[rows, style, i, value]
                assert ok and cost <= budget
                counts["transfers"] += 1
        counts["classes", budget, r] += 1
    counts["conflicts without letter"] = sum(len(v) > 1 for v in shorter.values())
    counts["direct"] = len(answers)
    counts["descriptions"] = len(groups)
    assert all(counts[k] for k in ("same side", "immediate", "multiple passages",
                                   "restores", "empty advances", "conflicts without letter"))
    for key, number in counts.items():
        print(key, number)


if __name__ == "__main__":
    main()
