"""Audit the named-candidate construction. Only the tests enumerate indices.

probe uses at most two table records per pair of local proposals.
Terminal slots are (side, index) as in the pinned router.
"""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"bit-minority-budget"))
from router import Box, E, W, IN, audit

X, Y, A, B = range(4)  # left bottom, right bottom, left top, right top


def powerset(items):
    for j in range(len(items)+1):
        yield from combinations(items, j)


def controls(rows, special, allow_exit=True):
    """Map rows to ordinary columns, None or the exit symbol 'out'."""
    available = tuple(i for i in rows if i != special)
    for p in permutations(rows):
        for deleted in powerset(available):
            yield dict(zip(p, (None, *(None if j in deleted else j for j in available))))
        if allow_exit:
            yield dict(zip(p, ("out", *available)))


def instance(n, outer, choice=None, pool=None, start=None, inner=None, supply=()):
    t = {}
    blue = "out" not in outer.values()
    for i in range(n):
        t["f", i] = outer[i], (start if outer[i] == "out" else None)
        t["p", i] = None
        t["g", i] = i
        t["h", i] = i
        t["r", i] = None
        t["switch", i] = i == choice
        t["top", i] = 0
    for i, j in outer.items():
        if j not in (None, "out"):
            t["p", j] = i
    if blue:
        assert pool is None and start is None and inner is None
        decision = int(choice is not None)
    else:
        assert choice is None and start in pool and set(inner) == set(pool)
        i, = [i for i in outer if outer[i] == "out"]
        t["r", start] = i
        for j in pool:
            t["g", j] = inner[j]
            t["h", j] = None
        for j, k in inner.items():
            if k not in (None, "out"):
                t["h", k] = j
        decision = int("out" not in inner.values())
    for j in supply:
        t["top", j] = 2*decision-1
    return t, decision


def probe(n, side, v, read):
    """Return predecessor and successor with None for a missing incidence."""
    unused = (None, None)
    if isinstance(v, tuple):
        d, j = v
        if d == IN:
            return (None, 0) if side == X else unused
        if d != (E if side in (X, A) else W):
            return unused
        if side in (A, B):
            z = read("top", j) if j < n else 0
            return unused if not z else ((j, None) if (side == A) == (z > 0) else (None, j))
        if j < n:
            out, target = read("f", j)
            if out != "out":
                return unused
            return (j, None) if side == X else (None, target)
        if j < 2*n:
            if read("g", j-n) != "out":
                return unused
            return (None, n+j) if side == X else (j-n, None)
        if j < 4*n and read("switch", (j-2*n)//2):
            return (n+j, None) if side == X else (None, n+j)
        return unused
    if side in (A, B):
        z = read("top", v) if v < n else 0
        wall = (E if side == A else W, v)
        return unused if not z else ((None, wall) if (side == A) == (z > 0) else (wall, None))
    if v < n:
        if side == X:
            pred = n+v if v else (IN, 0)
            j = read("f", v)[0]
            wall = E, v
        else:
            i = read("r", v)
            pred = n+v if i is None else (W, i)
            j = read("g", v)
            wall = W, n+v
        return pred, (None if j is None else wall if j == "out" else n+j)
    if v < 2*n:
        j = v-n
        if side == X:
            return (read("p", j), j) if j else unused
        return read("h", j), (j if read("r", j) is None else None)
    if v < 3*n:
        return ((E, v-n), None) if side == X and read("g", v-2*n) == "out" else unused
    if v < 5*n and read("switch", (v-3*n)//2):
        return (None, (E, v-n)) if side == X else ((W, v-n), None)
    return unused


def boxes(n, t, z, supply, heavy=False):
    stats = Counter(boards=1)
    ports, charge = {}, {}
    r = 1 << (5*n-1).bit_length()
    m = 1 << (4*n-1).bit_length()
    mixed = set()
    for group in (X, Y, A, B):
        local = {}
        reads = []

        def read(a, i):
            reads.append((a, i))
            return t[a, i]

        vertices = [*range(r), *((E if group in (X, A) else W, j) for j in range(m)), (IN, 0)]
        for v in vertices:
            reads.clear()
            local[v] = probe(n, group, v, read)
            assert len(reads) <= 2
            stats["proposals"] += 1
        arcs = []
        p, faces = {}, []
        for v, (a, b) in local.items():
            if a is not None:
                assert local[a][1] == v
            if b is not None:
                assert local[b][0] == v
                arcs.append((v, b))
            net = int(a is not None)-int(b is not None)
            if isinstance(v, tuple):
                assert a is None or b is None
                if net:
                    p[v] = -net
            elif net:
                faces.append(net)
        assert sum(faces) == sum(p.values())
        assert bool(faces) == bool(sum(faces)) and len(p) <= 3
        ports[group] = p
        charge[group] = sum(faces)
        if faces:
            assert (group in (Y, B)) ^ (sum(faces) < 0) == z
        if len(p) == 3 and abs(sum(faces)) == 1:
            mixed.add(group)
        b = Box(r, m, p, arcs, group == A, group == Y)
        if heavy:
            stats.update(audit(b))
    for a, b in ((X, Y), (A, B)):
        assert {k: s for (d, k), s in ports[a].items() if d == E} == {
            k: -s for (d, k), s in ports[b].items() if d == W}
    assert ports[X][IN, 0] == 1
    assert len(supply) == len(ports[A]) == len(ports[B]) and len(supply) in (1, 3)
    assert sum(charge.values()) == 1 and (charge[Y]+charge[B] > 0) == z
    has_exit = any(t["f", j][0] == "out" for j in range(n))
    changed = any(t["switch", j] for j in range(n))
    back = any(t["g", j] == "out" for j in range(n))
    assert (charge[X], charge[Y]) == ((-1, 2) if changed else
                                     (0, 1) if has_exit and not back else (1, 0))
    assert mixed == ({X} if changed or back else set())
    stats["neutral_X"] += int(charge[X] == 0)
    stats["return"] += int(back)
    stats["switch"] += int(changed)
    return stats


def check(n):
    ids = tuple(range(n))
    total = Counter()
    supplies = [s for s in powerset(ids) if len(s) in (1, 3)]
    for outer in controls(ids, 0):
        if "out" not in outer.values():
            for change, supply in product((None, *ids), supplies):
                t, z = instance(n, outer, change, supply=supply)
                total.update(boxes(n, t, z, supply))
            continue
        hole, = [i for i in outer if outer[i] == "out"]
        base, _ = instance(n, outer | {hole: None})
        for pool in powerset(ids):
            if len(pool) < 2:
                continue
            for start in pool:
                allowed = {("f", hole)} | set(product(("g", "h", "r"), pool))
                for inner in controls(pool, start):
                    empty, _ = instance(n, outer, None, pool, start, inner)
                    diff = {key for key in base if base[key] != empty[key]}
                    assert diff <= allowed and ("f", hole) in diff and ("r", start) in diff
                    for i in set(ids)-set(pool):
                        assert all(base[key, i] == empty[key, i] for key in ("g", "h", "r"))
                    total["extensions"] += 1
                    for supply in supplies:
                        t, z = instance(n, outer, None, pool, start, inner, supply)
                        total.update(boxes(n, t, z, supply))
    return total


def routed():
    # Empty cycles, outer switch, neutral X with a deleted inner image, and return.
    stats = Counter()
    for outer, k, pool, s, inner in [
        ({0: 1, 1: None}, None, None, None, None),
        ({0: None, 1: None}, 1, None, None, None),
        ({0: 1, 1: "out"}, None, (0, 1), 1, {0: None, 1: None}),
        ({0: "out", 1: 1}, None, (0, 1), 1, {0: "out", 1: 0}),
    ]:
        t, z = instance(2, outer, k, pool, s, inner, (1,))
        stats.update(boxes(2, t, z, (1,), heavy=True))
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    print("all", dict(check(3)), flush=True)
    print("routed", dict(routed()))
