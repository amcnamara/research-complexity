"""Exhaustive controls for visit counts and omitted rounds in chains.md."""
from itertools import combinations_with_replacement as weak, product
from math import ceil
from collections import Counter


def run(code, h, omit, supplies, clip):
    # One substitute per level here. Once faulty, also try changing the
    # substitutes at off-path parents using the second supplied mask.
    active = {0}
    kept = []
    ideal = []
    fault = None
    for i in range(h):
        scale = 1 << (h - 1 - i)
        bit = (code // scale) % 2
        read = int(any(code >= min((2 * a + 1) * scale, clip) for a in active))
        if fault is None:
            assert active == {code // (2 * scale)} and bit == read
        if not (omit >> i & 1):
            kept.append(read)
            ideal.append(bit)
        nxt = set()
        for a in active:
            left = (supplies[a % 2] >> i) & 1 if omit >> i & 1 else 1-read
            if left == read and fault is None:
                fault = (len(kept), bit)
            if left:
                nxt.add(2*a)
            if read:
                nxt.add(2*a+1)
        active = nxt
    if fault is not None:
        start, tail = fault
        assert all(z == tail for z in kept[start:])
    else:
        assert kept == ideal and active == {code}
    if code == (1 << h) - 1:
        assert all(kept)
    return kept, fault


def prune():
    h = 4
    n = 1 << h
    trials = faults = 0
    for clip in range(8, n):
        for omit in range(n):
            r = h - omit.bit_count()
            seen = [set() for _ in range(r+1)]
            for code in [*range(clip), n-1]:
                for masks in product(range(n), repeat=2):
                    kept, fault = run(code, h, omit, masks, clip)
                    trials += 1
                    if fault is not None:
                        faults += 1
                        for l in range(fault[0]+1, r+1):
                            seen[l].add(tuple(kept))
            assert all(len(xs) <= 1 << l for l, xs in enumerate(seen))
    print("selector runs, faults", trials, faults)


def intervals():
    checks = sharp = 0
    for seq in weak(range(6), 9):
        # Reverse orientation is equivalent. Four two-flip block steps.
        strict = [seq[i:i+3] for i in range(0, 8, 2) if seq[i] < seq[i+2]]
        for mask in range(64):
            hit = sum(any(mask >> x & 1 for x in step) for step in strict)
            assert hit <= 2*mask.bit_count()
            sharp += hit == 2*mask.bit_count() > 0
            checks += 1
    print("interval charges, tight nonzero", checks, sharp)


def visits():
    trials = skips = 0
    n = 8
    # All monotone old paths on a short chain. Score jumps can skip bins.
    for old in weak(range(n), 8):
        for unit in (1, 2, 3):
            shifted = [p + i//unit for i, p in enumerate(old)]
            skips += any(y-x > 1 for x, y in zip(shifted, shifted[1:]))
            for mask in range(16):
                sizes = Counter(x & mask for x in shifted)
                assert max(sizes.values()) <= unit * (16 >> mask.bit_count())
                trials += 1
    print("digit-pattern tests, paths skipping levels", trials, skips)


if __name__ == "__main__":
    prune()
    intervals()
    visits()
