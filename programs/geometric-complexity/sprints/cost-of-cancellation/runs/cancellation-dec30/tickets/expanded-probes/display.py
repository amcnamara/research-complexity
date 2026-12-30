"""Three fixed contact tests on one 22-row host. No search over input graphs."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import sys

# Check the historical maps used below, then import them from the checkout.
source = (Path(__file__).resolve().parents[5] / "cancellation-boundary" / "runs"
          / "cancellation-boundary-dec29" / "tickets" / "one-host")
for name, digest in [
    ("host.py", "fb3e500f799b697a586e716135ffaf4ec4bc621042d99b33603dfa0a283c6d9b"),
    ("dictionary.py", "f8d39f799fc30de4511609c81445a5d74d9cbc92657aac559f5be65edd5ee9ea"),
]:
    assert sha256((source / name).read_bytes()).hexdigest() == digest

sys.path.insert(0, str(source))
import dictionary as d  # noqa: E402

bits = range(1, 5)
edges = list(combinations(bits, 2))
centers = dict(zip(edges, range(17, 23), strict=True))
ports = {(i, j): 5 + 3 * (i - 1) + t for i in bits
         for t, j in enumerate(a for a in bits if a != i)}
links = {p: centers[tuple(sorted(ij))] for ij, p in ports.items()}


def score(weights, values):
    return sum(v * values[k] for k, v in weights.items())


def check_full(face, active, partner, direction, optimum):
    # Directly populate binary readings without the forward dictionary.
    singles = {}
    for i in range(1, face.n + 1):
        prefix = 0
        singles[d.prefix(i, 0)] = 0
        for t, a in enumerate(d.row(face.n, i), 1):
            if i in face.I:
                singles[a] = int(i == active)
            else:
                singles[a] = int(a[2] == partner[i])
                prefix += singles[a]
            singles[d.prefix(i, t)] = prefix
        assert prefix == int(i not in face.I)
    full = d.binary_reading(face.h, singles)
    assert len(full) == len(face.keep) == 13 * face.n * (face.n - 1) // 2
    reduced = face.reduce(full)
    assert face.expand(reduced) == full
    assert score(face.energy, full) + face.constant == 0
    assert score(direction, full) == optimum
    assert all(full[key] == 0 and direction.get(key, 0) == 0 for key in free_axes(face.n))
    # Height-one switch on any free axis doubles every winning label.
    # Its two exposed labels both have price zero. Subtract the SAME one.
    axis = next(iter(free_axes(face.n)))
    assert {full[axis] + a - a for a in (0, 1)} == {0}
    assert {full[axis] + a - b for a, b in product((0, 1), repeat=2)} == {-1, 0, 1}
    return bytes(singles.values())


def free_axes(n):
    # One axis also for the unpadded test at n = 4.
    return (d.z(row[t], row[t + 1]) for i in range(5 if n == 22 else 1, n + 1)
            for row in (d.row(n, i),) for t in range(n - 2))


def matching(n):
    face = d.Face(n, [])
    bonus = {d.z(d.prefix(1, 1), d.prefix(1, 2)): -1}
    for j in range(5, n, 2):
        bonus[d.a(j, j + 1)] = 1
    direction, optimum = face.expose_then_score(bonus, (n - 4) // 2)
    winners = []
    for j in (2, 3, 4):
        a, b = sorted(set(range(2, 5)) - {j})
        partner = {1: j, j: 1, a: b, b: a}
        for i in range(5, n, 2):
            partner[i] = i + 1
            partner[i + 1] = i
        check_full(face, 0, partner, direction, optimum - int(j == 2))
        if j != 2:
            winners.append((j, a, b))
    assert winners == [(3, 2, 4), (4, 2, 3)]
    return face.keep, winners


def idle(rows):
    """The known tied completions of up to six idle centers."""
    if not rows:
        yield {}
        return
    a, *rest = rows
    for tail in idle(rest):
        for i in bits:
            yield {a: i, **tail}
    for b in rest:
        for tail in idle([j for j in rest if j != b]):
            yield {a: b, b: a, **tail}


def completions(active, pinned):
    base = {p: i for (i, _), p in ports.items()}
    if pinned:
        choices = [[i for i in e if i != active] for e in edges]
        for chosen in product(*choices):
            partner = base.copy()
            for e, i in zip(edges, chosen, strict=True):
                j = sum(e) - i
                p, c = ports[i, j], centers[e]
                partner[p], partner[c] = c, p
            yield partner
    else:
        for (i, _), p in ports.items():
            if active == i:
                c = links[p]
                base[p], base[c] = c, p
        for tail in idle([c for c in centers.values() if c not in base]):
            yield {**base, **tail}


def cubic(order, pinned):
    face = d.Face(22, bits)
    assert face.keep == order
    secondary = Counter()
    for (i, _), p in ports.items():
        secondary["x", i] += -1 if pinned else 1
        secondary["w", i, p] += 1 if pinned else -2
        if not pinned:
            secondary["y", p, i] += 2
            secondary["e", p, links[p]] += 1
    if pinned:
        for j, k in combinations(face.J, 2):
            if links.get(j) != k:
                secondary["e", j, k] = -1
        own = {(p, i) for (i, _), p in ports.items()}
        for j, i in product(face.J, bits):
            if (j, i) not in own:
                secondary["y", j, i] = -1
    direction, optimum = face.expose_then_score(face.expand_score(secondary),
                                               0 if pinned else 24)
    counts = []
    for active in range(5):
        readings = {check_full(face, active, partner, direction, optimum)
                    for partner in completions(active, pinned)}
        counts.append(len(readings))
    assert counts == ([64] + [8] * 4 if pinned else [8671] + [76] * 4)
    return counts


if __name__ == "__main__":
    order, four = matching(22)
    assert matching(4)[1] == four
    assert len(set(free_axes(22))) == 360
    print("coordinates", len(order), "partners", four, flush=True)
    for pinned in (True, False):
        counts = cubic(order, pinned)
        print("pinned" if pinned else "independent", counts, sum(counts), flush=True)
