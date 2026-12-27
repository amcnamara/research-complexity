"""Finite checks of activation, separation and the two retention flags."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions for this replay")


def block(x, R, W):
    if abs(x) <= R:
        return 0
    return (1 if x > 0 else -1) * (1 + (abs(x) - R - 1) // W)


def start(b, R, W):
    assert b
    return R + 1 + (b-1)*W if b > 0 else -R + b*W


def check_activation():
    # Two complete blocks on either side of [-1,1]. An edit toggles a bit.
    # The tree keys are physical open regions, expressed as half-open
    # intervals. Compare the physical offsets with a sorted list of words.
    cases = restores = 0
    for W in (2, 3, 4):
        rays = [(-1-2*W, -1), (2, 2+2*W)]
        tape = {x: (x + x//3) % 2 for lo, hi in rays for x in range(lo, hi)}
        for path in product(tape, repeat=4):
            physical = tape.copy()
            gaps = rays.copy()
            reports = {}
            live = []
            names = []
            for x in path:
                b = block(x, 1, W)
                left = start(b, 1, W)
                offset = x-left
                assert 0 <= offset < W
                if b not in names:
                    ((lo, hi),) = [g for g in gaps if g[0] <= x < g[1]]
                    gaps.remove((lo, hi))
                    assert (lo, hi) not in reports
                    reports[lo, hi] = x
                    assert lo <= left < left+W <= hi
                    gaps.extend([(lo, left), (left+W, hi)])
                    rank = sum(earlier < b for earlier in names)
                    names.insert(rank, b)
                    live.insert(rank, [tape[i] for i in range(left, left+W)])
                physical[x] ^= 1
                live[names.index(b)][offset] ^= 1
                restores += physical[x] == tape[x]
                assert names == sorted(set(names))
                assert all(physical[start(k, 1, W)+j] == v for k, row in zip(names, live)
                           for j, v in enumerate(row))

            def recover(lo, hi):
                if (lo, hi) not in reports:
                    return []
                x = reports[lo, hi]
                b = block(x, 1, W)
                left = start(b, 1, W)
                return recover(lo, left) + [b] + recover(left+W, hi)

            assert names == recover(*rays[0]) + recover(*rays[1])
            assert len(names) == len(reports)
            cases += 1
    print(f"activation histories {cases}, restorations {restores}")


def check_flags():
    # The retention center has radius one. The edit center can be smaller,
    # equal or larger. Every other site is absent, listed or listed+changed.
    sites = list(range(-5, 6))
    cases = holes = 0
    for status in product((0, 1, 2), repeat=8):
        code = status[:4] + (2, 1, 2) + status[4:]
        listed = [x for x, s in zip(sites, code) if s]
        moved = {x for x, s in zip(sites, code) if s == 2}
        for R in (0, 1, 3):
            for W in (1, 2, 3, 4):
                ids = [block(x, R, W) for x in listed]
                flags = [(b != 0, i == 0 or b != ids[i-1]) for i, b in enumerate(ids)]
                observed = [x in moved for x in listed]
                seen = set()
                group = 0
                for (outside, fresh), edit in zip(flags, observed):
                    if fresh:
                        group += 1
                    if outside and edit:
                        seen.add(group)
                true = sorted({block(x, R, W) for x in moved} - {0})
                assert len(seen) == len(true)
                holes += any(b and b == ids[i-1] and listed[i] != listed[i-1]+1
                             for i, b in enumerate(ids) if i)
                witnesses = [min(x for x in moved if block(x, R, W) == b)
                             for b in true[::2]]
                assert len(witnesses)*2 >= len(true)
                assert all(y-x >= W for x, y in zip(witnesses, witnesses[1:]))
                cases += 1
    print(f"retention lists {cases}, with holes inside blocks {holes}")


def check_union():
    # Acceptance, low edit cost and successful retention are three
    # overlapping tests. Exhaust arbitrary integer weights 0..2 per atom.
    events = list(product((False, True), repeat=3))
    cases = bad_sum = 0
    for weights in product(range(3), repeat=8):
        union = cheap = retained = extra = 0
        for (accept, low, kept), wt in zip(events, weights):
            if accept:
                union += wt * (low or kept)
                cheap += wt * low
                retained += wt * kept
                extra += wt * (kept and not low)
        assert union == cheap + extra
        bad_sum += union != cheap + retained
        cases += 1
    print(f"union laws {cases}, overcounts from direct addition {bad_sum}")


if __name__ == "__main__":
    check_activation()
    check_flags()
    check_union()
