"""Check (2) for all monotone labels by monotone extremal labels at the test point."""
from itertools import product


def subsets(mask):
    while mask:
        yield mask
        mask = (mask - 1) & mask
    yield 0


def buckets(mask, width):
    flags = [1 << i for i in range(mask.bit_length()) if (mask >> i) & 1]
    for slots in product(range(width), repeat=len(flags)):
        yield [sum(f for f, j in zip(flags, slots) if j == a) for a in range(width)]


def test_gate(x, c, low, high, A, B, true):
    if (c & low) & ~x:
        return False
    if x & high & ~c:
        return True
    for I in range(1 << len(A)):
        Ia = [p for i, p in enumerate(A) if I >> i & 1]
        if any((x & p).bit_count() <= (c & p).bit_count() for p in Ia):
            continue
        for J in range(1 << len(B)):
            Jb = [p for j, p in enumerate(B) if J >> j & 1]
            if any((x & p).bit_count() >= (c & p).bit_count() for p in Jb):
                continue
            S = sum(Ia) + sum(Jb)
            count = (x & S).bit_count()
            target = (c & S).bit_count() + len(Ia) - len(Jb)
            restored = (x & S) | (c & ~S)
            # Least increasing bit true at x, or greatest increasing bit false there.
            label = (x & ~restored) == 0 if true else (restored & ~x) != 0
            if count < target or (count == target and not label):
                break
        else:
            return True
    return False


def check(n, width):
    pairs = passed = rejected = mixed = 0
    masks = range(1 << n)
    blocks = [list(buckets(a, width)) for a in masks]
    for x, c in product(masks, repeat=2):
        extra = x & ~c
        holes = c & ~x
        if (extra | holes).bit_count() > width:
            continue
        pairs += 1
        mixed += bool(extra and holes)
        for low, high in product(masks, repeat=2):
            pos = not (extra & ~low or holes & low)
            neg = not (holes & ~high or extra & high)
            if not (pos or neg):
                continue
            # Bucket labels outside the two disjoint differences are immaterial.
            for A in blocks[low & ~high]:
                for B in blocks[high & ~low]:
                    if pos and all((s & holes).bit_count() <= 1 for s in B):
                        passed += 1
                        assert test_gate(x, c, low, high, A, B, True)
                    if neg and all((s & extra).bit_count() <= 1 for s in A):
                        rejected += 1
                        assert not test_gate(x, c, low, high, A, B, False)
    return pairs, mixed, passed, rejected


def verify_partition():
    # Use integer points on a line so the annulus boundaries are attained.
    # Check every nonempty subset and each of its points with u=1 and t=2.
    checks = 0
    for mask in range(1, 1 << 10):
        points = [i for i in range(10) if mask >> i & 1]
        for p in points:
            near = [x for x in points if abs(x - p) <= 2]
            for j in (1, 2):
                big = {x for x in points if abs(x - p) <= 4*j}
                small = {x for x in points if abs(x - p) <= 4*(j-1)}
                for x in near:
                    candidates = {z for z in points if abs(z - x) <= 4*j-2}
                    assert small <= candidates <= big
                    checks += 1
    return checks


if __name__ == "__main__":
    for k in (1, 2, 3, 4):
        print("radius, pairs, mixed, yes, no", k, *check(4, k))
    print("annulus inclusions", verify_partition())
