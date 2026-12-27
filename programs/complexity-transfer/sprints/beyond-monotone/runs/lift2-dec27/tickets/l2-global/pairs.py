"""Check every monotone producer and ordered pair of monotone continuations on four bits."""
from itertools import product


def masks(points):
    return sum(1 << i for i in points)


def main():
    # Two independent two-bit words. 11 accepts and 00, 01 reject. 10 is free.
    pos, neg = {3}, {0, 1}
    points = range(16)
    yes = {i for i in points if i // 4 in pos or i % 4 in pos}
    no = {4 * x + y for x in neg for y in neg}
    ym, nm = masks(yes), masks(no)
    up = [masks(j for j in points if j & i == i) for i in points]
    monotone = [m for m in range(65536) if all(
        not (m >> i & 1) or m & up[i] == up[i] for i in points)]
    assert len(monotone) == 168
    counts = [0, 0]
    orientations = [0] * 4
    missed = 0
    # H <= J. Test all exact sources, retaining arbitrary answers in the gap.
    for h, j in product(monotone, repeat=2):
        if h & ~j or h & nm or j & ym != ym:
            continue
        for g in monotone:
            output = h | (j & ~g)
            if output & ym != ym or output & nm:
                continue
            anchor = next((b for b in sorted(neg) if (g >> (4 * b)) & 1), None)
            if anchor is None:
                chosen = [j >> (4 * x) & 1 for x in range(4)]
            else:
                chosen = [h >> (4 * anchor + x) & 1 for x in range(4)]
            counts[int(anchor is not None)] += 1
            assert all(chosen[a] == 1 and chosen[b] == 0 for a in pos for b in neg)
            left, right = (ym & g).bit_count(), (nm & g).bit_count()
            for a, c in enumerate([len(yes) - left, left]):
                for b, d in enumerate([len(no) - right, right]):
                    orientations[2 * a + b] += c * d
            # Check the entire residual product, including the case of both errors.
            failed_h, failed_j = ym & ~h, nm & j
            assert not failed_h & g and not failed_j & ~g
            missed += failed_h.bit_count() * failed_j.bit_count()
    assert all(counts) and all(orientations) and missed
    assert sum(orientations) == sum(counts) * len(yes) * len(no)
    print("Upper slice, fixed-negative slice:", counts)
    print("Producer pairs 00, 01, 10, 11:", orientations)
    print("Pairs missed by both continuations:", missed)


if __name__ == "__main__":
    main()
