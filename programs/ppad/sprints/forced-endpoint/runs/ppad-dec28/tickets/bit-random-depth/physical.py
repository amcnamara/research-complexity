"""Check probes on the published clock records and replay a small hidden triangle."""
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
PARENT = "cf15e77f64cc51babab082a306d1ecd6664875d9"


def load_parent():
    with TemporaryDirectory() as tmp:
        for file in ("instances.py", "edges.py"):
            src = (HERE.parent / "bit-binary-uses" / file).relative_to(ROOT)
            (Path(tmp) / file).write_bytes(subprocess.check_output(
                ["git", "show", f"{PARENT}:{src}"], cwd=ROOT))
        sys.path.insert(0, tmp)
        try:
            import instances
            import edges
        finally:
            sys.path.pop(0)
    return instances, edges


model, checks = load_parent()


def tests(layout, records, live, short, seed, t):
    rng = Random(seed)
    n = layout.n

    def get(h, i, word):
        return model.value(records[layout.target(h, i)], lambda a: word >> (a-1) & 1)

    # The output probe helper takes a predicate on the supplied vertex.
    # In the next loop masks are represented by one common packed random
    # word split into its lower and upper regions. The two bits inspected
    # are on disjoint supports. There is a hard trial cap.
    low = (1 << (8*n-1))-1
    fixed = set()
    is_short = False
    trials = 0
    for i in range(n):
        for h in range(3):
            while True:
                assert trials < 36*n
                trials += 1
                w = rng.getrandbits(layout.m)
                data = get(h, i, w & low)
                pool = get(h, i, w & ~low)
                assert not (data and pool)
                if data or pool:
                    break
            if h == 2:
                is_short |= bool(data)
            elif h == 0 and data:
                fixed.add(i)
            else:
                assert bool(data) == (i in fixed)
    assert is_short == short
    assert {layout.x(i) for i in fixed} == set(live)

    # Given the recovered live set, each forward tap has just one parent
    # in the union of clock and live coordinates. Read its name by masks.
    domain = list(range(1, layout.C+1)) + [layout.x(i) for i in fixed]
    parents = {layout.x(i): 0 for i in fixed}
    for digit in range(layout.m.bit_length()):
        mask = sum(1 << (p-1) for p in domain if p >> digit & 1)
        for i in fixed:
            parents[layout.x(i)] |= get(0, i, mask) << digit
    assert all(a in domain for a in parents.values())
    last = layout.k+1 if is_short else layout.L
    data = set()
    for u in range(last):
        clock = {a for j, row in layout.clock.items() if j <= u for a in row}
        data = {i for i, a in parents.items() if a in clock or a in data}
    word = data | {a for j, row in layout.clock.items() if j <= last for a in row}
    assert data == {i for i, j in live.items() if j <= last}
    assert (1 in word) == (not short)

    # Test the propagation rule using all data outputs at each supplied
    # vertex. These random masks never query a zero-pool bit set to one.
    marked = set()
    for _ in range(t):
        w = rng.getrandbits(8*n-1)
        marked.update(i for i in range(n) if get(0, i, w) or get(1, i, w))
    initial = set(marked)
    for _ in range(t-1):
        w = sum(1 << (layout.x(i)-1) for i in marked)
        marked.update(i for i in range(n) if get(0, i, w) or get(1, i, w))
    w = sum(1 << (layout.x(i)-1) for i in marked)
    detected = any(get(2, i, w) for i in range(n))
    assert marked <= fixed and not (detected and not short)

    # Use the construction only to check the exact miss criterion.
    stage = {a: 0 for a in range(1, layout.C+1)}
    for _ in range(layout.k):
        stage.update({i: stage[p]+1 for i, p in parents.items() if p in stage})
    assert detected == (short and any(stage[layout.x(i)] > layout.k-t for i in initial))
    return trials, int(short and not detected)


def normal():
    tests_run = missed = maximum = 0
    for k, n in [(1, 4096), (2, 32), (3, 64), (4, 128), (5, 256)]:
        d = model.Layout(k, n)
        order = list(range(n))
        Random(9+k).shuffle(order)
        live, long, short = model.complete(d, order)
        left, right = checks.compare(d, live, long, short, True)
        for is_short, records in enumerate((left, right)):
            for t in range(1, k+1):
                for z in range(4 if k == 1 else 24):
                    trials, miss = tests(d, records, live, is_short, z+123, t)
                    tests_run += 1
                    missed += miss
                    maximum = max(maximum, trials/n)
    print("record tests", tests_run, "whole misses", missed, "max trials/n", maximum)


def hidden():
    # Reduced constants to make the physical encoding small. These tests
    # check the completion rule, not the asymptotic lower-bound estimates.
    d = model.Layout(2, 4096)
    rng = Random(76)
    block = [range(64*j, 64*j+64) for j in range(3)]
    g = 200
    reserve = [201, 202, 203, 204]
    pool = iter(range(8*d.n, 16*d.n))
    latent = {}
    for group in block:
        for i in group:
            for h in range(2):
                private = [next(pool) for _ in range(16)]
                latent[h, i] = tuple(rng.sample(private, 2))
    guard_set = [next(pool) for _ in range(16)]
    for i in range(d.n):
        for h in range(3):
            if (h, i) not in latent and (h, i) != (2, g):
                latent[h, i] = next(pool), next(pool)
    latent[2, g] = guard_set[0], guard_set[1]

    def bit(w, p):
        return w >> (p-1) & 1

    def history_row(records, w, simulated):
        return tuple(0 if simulated and j == d.target(2, g) else
                     model.value(records[j], lambda p: bit(w, p)) for j in sorted(records))

    def pick(group, masks):
        cells = {}
        for a in group:
            if any(bit(w, x) != bit(w, y) for w in masks[:-1]
                   for x, y in (latent[0, a], latent[1, a])):
                continue
            code = tuple(bit(w, d.x(a)) for w in masks)
            cells.setdefault(code, []).append(d.x(a))
            if len(cells[code]) == 3:
                return cells[code]
        raise AssertionError("no triple in reduced sample")

    pairs = dict(latent)
    first = rng.getrandbits(d.m)
    (a, b, _), (c, e, _) = (pick(group, [first]) for group in block[:2])
    indices = {d.x(i): i for i in range(d.n)}
    for j, parent in enumerate((a, c)):
        for side in range(2):
            pairs[side, indices[parent]] = d.seeds[j][side], d.x(reserve[2*j+side])
    prior = history_row(d.records(pairs), first, True)
    second = Random(sum((j+1)*x for j, x in enumerate(prior))).getrandbits(d.m)
    masks = [first, second]
    tip, extra, _ = pick(block[2], masks)
    pairs[0, indices[tip]] = a, b
    pairs[1, indices[tip]] = c, e
    later = history_row(d.records(pairs), second, True)
    pairs[2, g] = next((p, q) for p in guard_set for q in guard_set if p < q
                       and all(bit(w, p) == bit(w, q) for w in masks))
    short = pairs | {(2, g): (tip, extra)}
    left, right = checks.compare(d, {a: 2, c: 4, tip: 3}, pairs, short, True)
    for rec in (left, right):
        assert history_row(rec, first, False) == prior
        assert history_row(rec, second, False) == later
    print("two adaptive whole histories agreed for both endpoint colours")


if __name__ == "__main__":
    normal()
    hidden()
