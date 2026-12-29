"""Replay the physical knot, all small fibers and literal two-plat comparisons.

Uses git only to read published sources by exact revision. Run with -B.
"""

from collections import Counter
from functools import cache, reduce
from itertools import permutations, product
from pathlib import Path
import runpy
from subprocess import check_output
from tempfile import TemporaryDirectory

from layout import layout, SEED, WINDOW
from stress import cases, chain, check_grid


PIN = "87cdf97ffa221975a47c2365dc4e59f8e198ebf2"


def published(relative):
    here = Path(__file__).resolve().parent
    data = check_output(["git", "show", f"{PIN}:../{relative}"], cwd=here)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / Path(relative).name
        path.write_bytes(data)
        return runpy.run_path(str(path))


old = published("single-fibers/family.py")
replay = published("framed-period/replay.py")
one = replay["ONE"]
mul, inv, power, perm, frame = (replay[name] for name in ("mul", "inv", "power", "perm", "frame"))
M, X, Y, Z = (perm((1, 2), (3, 4)), perm((1, 3), (2, 5)),
              perm((1, 2), (4, 5)), perm((1, 5), (2, 4)))
sym = tuple(permutations(one))


def fixed(x):
    return sum(i == j for i, j in enumerate(x))


double = tuple(x for x in sym if fixed(x) == 1 and mul(x, x) == one)


def braid(top, letters):
    """Return bottom colors, destinations and chronological records per input."""
    origin = list(range(len(top)))
    c = list(top)
    under = [[] for _ in c]
    for a in letters:
        i = abs(a) - 1
        u, o = (i, i+1) if a > 0 else (i+1, i)
        sign = 1 if a > 0 else -1
        g = power(c[o], sign)
        under[origin[u]].append((c[u], sign, g))
        c[u] = frame(c[u], g)
        c[i], c[i+1] = c[i+1], c[i]
        origin[i], origin[i+1] = origin[i+1], origin[i]
    return tuple(c), tuple(origin.index(j) for j in range(len(c))), under


@cache
def local(x, y, z):
    # The first lane is idle. The fourth local slot is the up return.
    word = [a-1 if a > 0 else a+1 for a in WINDOW]
    c, dest, records = braid((x, y, z, inv(z)), word)
    assert dest[3] == 3 and records[3] == []
    if c[2] != inv(c[3]):
        return None
    return c, dest, records


@cache
def seed(m, x, y):
    return braid((m, x, y), SEED)


def closed(seam, choices):
    m, x, y = seam
    for z in choices:
        data = local(x, y, z)
        if data is None:
            return False
        x, y = data[0][:2]
    return seed(m, x, y)[0] == seam


def walk(plan, seam, zmap):
    """Glue exits to inputs and traverse the resulting directed cycle once."""
    assert plan["window_word"] == WINDOW and plan["seed_word"] == SEED
    n = len(plan["windows"])
    m, x, y = seam
    legs, readings = {}, {}
    for i, window in enumerate(plan["windows"]):
        v = window["vertex"]
        z = zmap[v]
        colors = (m, x, y, z, inv(z))
        readings[v] = colors
        out, dest, notes = local(x, y, z)
        legs[i, 0] = m, [], (i+1, 0)
        for j, exit_slot in enumerate(dest[:3]):
            # Exit at the bottom of the last down lane goes onto the up leg.
            nxt = (i, 4) if exit_slot == 2 else (i+1, exit_slot+1)
            legs[i, j+1] = colors[j+1], notes[j], nxt
        # Traverse return backwards and then join to the top of the down lane.
        legs[i, 4] = inv(out[3]), [], (i, 3)
        x, y = out[:2]
    out, dest, notes = seed(m, x, y)
    assert out == seam
    for j, d in enumerate(dest):
        legs[n, j] = (m, x, y)[j], notes[j], (0, d)

    loc = (0, 0)
    current = m
    raw = preferred = one
    count = writhe = 0
    while loc in legs:
        initial, steps, loc = legs.pop(loc)
        assert current == initial
        for before, sign, factor in steps:
            assert current == before
            preferred = mul(mul(preferred, power(before, -sign)), factor)
            current = frame(current, factor)
            raw = mul(raw, factor)
            writhe += sign
            count += 1
    assert loc == (0, 0) and not legs and current == m
    assert count == 21*n + 10 and writhe == plan["writhe"]
    assert preferred == mul(raw, power(m, -writhe))
    return raw, preferred, readings


def block_test():
    assert len(double) == 15
    counts = Counter()
    for x, y in product(double, repeat=2):
        good = []
        for z in double:
            data = local(x, y, z)
            if data is None:
                continue
            out, dest, notes = data
            assert dest == (0, 2, 1, 3) and out == (x, y, z, inv(z))
            assert reduce(mul, (g for _, _, g in notes[0]), one) == one
            assert reduce(mul, (g for _, _, g in notes[1]+notes[2]), one) == y
            good.append(z)
        order = next(j for j in range(1, 6) if power(mul(x, y), j) == one)
        assert y in good and len(good) == 1 + (order == 5)
        if order == 5:
            others = {z for z in double if z != y and mul(y, z) == mul(z, y)
                      and x != z and power(mul(x, z), 5) == one}
            assert set(good) - {y} == others
        counts[order] += len(good)
    print("local", 15**3, "closed by incoming order", sorted(counts.items()))


def read_marks(words, readings, bits, reference=None):
    values = {key: replay["read"](readings[key[0]], word) for key, word in words.items()}
    for (v, w), mark in values.items():
        if w is None:
            expected, key = bits[v], (v,)
        elif v < w:
            mark = mul(mark, values[w, v])
            expected, key = bits[v] ^ bits[w], (v, w)
        else:
            continue
        assert 5 - fixed(mark) == 4 * expected
        if reference is not None:
            assert reference[key] == mark


def canonical(bits):
    return (M, X, Y) + tuple(Z if b else Y for b in bits)


def compare(data, fixed_meridian):
    plan = layout(data)
    words = check_grid(data, plan)
    vertices = sorted(data["marked"])
    n = len(vertices)
    order = [w["vertex"] for w in plan["windows"]]
    if n == 3:
        assert order != vertices
    lits = [old[k](n)["crossings"] for k in ("source", "manifold")]
    probes = {tuple(vertices[i-1] for i in p["indices"]): p["word"] for p in old["probes"](n)}
    seen, tested, exterior = Counter(), 0, 0
    for m in ((M,) if fixed_meridian else double):
        for x, y, *choices in product(double, repeat=2+n):
            tested += 1
            if not closed((m, x, y), choices):
                continue
            exterior += 1
            zmap = dict(zip(order, choices))
            top = (m, x, y) + tuple(zmap[v] for v in vertices)
            raw, preferred, readings = walk(plan, (m, x, y), zmap)
            for letters in lits:
                result = replay["trace"](replay["pairs"](*top), letters)
                assert result and result[2:4] == (raw, preferred)
            if mul(m, power(preferred, 15)) != one:
                assert top == (m,) * (n+3)
                continue
            assert preferred == m and (raw == one) == (n % 2 == 1)
            bits = tuple(zmap[v] != y for v in vertices)
            ref = {key: replay["read"](top, word) for key, word in probes.items()}
            read_marks(words, readings, dict(zip(vertices, bits)), ref)
            expected = {tuple(frame(a, p) for a in canonical(bits)) for p in sym}
            assert len(expected) == 120 and top in expected
            seen[bits] += 1
    factor = 1 if fixed_meridian else 15
    assert tested == factor * 15**(n+2) and exterior == factor * (1 + 8 * 2**n)
    assert len(seen) == 2**n and set(seen.values()) == {8 * factor}
    assert (False,)*n in seen
    print("enumerated", n, "visit", order, "tested", tested, "closed", exterior,
          "filled", sum(seen.values()), "per vector", 8*factor)


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    block_test()
    compare(chain(1), False)
    compare(chain(2), False)
    compare(next(data for name, data, _, _ in cases() if name == "branch"), True)
    for name, data, d, limit in cases():
        plan = layout(data, d, limit)
        words = check_grid(data, plan)
        vertices = sorted(data["marked"])
        for pattern in (lambda i: 0, lambda i: 1, lambda i: (i ^ (i >> 2)) & 1):
            bits = {v: pattern(i) for i, v in enumerate(vertices)}
            zmap = {v: Z if bits[v] else Y for v in vertices}
            raw, preferred, readings = walk(plan, (M, X, Y), zmap)
            assert preferred == M and (raw == one) == (len(vertices) % 2 == 1)
            read_marks(words, readings, bits)
        print("physical", name, "crossings", 21*len(vertices)+10, "patterns", 3)


if __name__ == "__main__":
    run()
