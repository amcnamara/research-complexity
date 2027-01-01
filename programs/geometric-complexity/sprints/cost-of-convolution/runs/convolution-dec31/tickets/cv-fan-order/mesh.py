"""Exact checks of the fan labels in order.md, without fitting any labels."""

from itertools import combinations, product


def name(block, value, width):
    """One of two positions per digit in a block."""
    assert 0 <= value < 1 << width
    return {(block, j, (value >> j) & 1) for j in range(width)}


def controls():
    left = name("shared", 0, 2)
    chamber = name("shared", 3, 2)
    missing = name("shared", 1, 2)
    assert missing <= (left | chamber)
    assert not missing <= (left | name("different", 3, 2))
    print("Shared block gives false inclusion. Separate blocks reject it.")


def polygon(n):
    """Closed cones of the refined two-dimensional simplex or cube fan.

    The 2n rays of the flag fan alternate old and inserted rays around
    a circle. Each chamber is identified with its two-color orthant.
    Rays below use integer coefficients in that basis.
    """
    d, H = 2, 3
    M = 2 * d * H + 1
    assert 2 * n < 8 * (d + 1 + (2 * n - 1).bit_length())
    # Every one-ray face lies in two flag chambers. With the prescribed
    # q, heights are 0, 2, 3 at support sizes 0, 1, 2.
    height = (0, 2, 3)
    width = 2 * n
    zero = (0,) * width
    labels = {frozenset(): set()}

    def vec(a, b, x, y):
        return tuple(x if i == a else y if i == b else 0 for i in range(width))

    def endpoint(exp):
        # exp ranges from 0 (equal coefficients) to M+1 (zero ratio).
        return name(("ratio", exp % 2), exp, (M + 1).bit_length())

    def point(v):
        # For the small order pattern use all oriented strict comparisons.
        colors = (sum(v[::2]), sum(v[1::2]), 0)
        bits = {("gt", i, j) for i, x in enumerate(colors)
                for j, y in enumerate(colors) if x > y}
        index = sorted((i for i, x in enumerate(v) if x), key=v.__getitem__, reverse=True)
        r = len(index)
        if not r:
            return bits
        x, y = sorted(colors[:2], reverse=True)
        if not y:
            bits |= endpoint(M + 1)
        elif y << M < x:
            bits |= endpoint(M) | endpoint(M + 1)
        else:
            e = next(j for j in range(M + 1) if y << j >= x)
            bits |= endpoint(e)
            if y << e > x:
                bits |= endpoint(e - 1)
        if x > y:
            bits |= name(("gap", 1), height[1], 2)
        if y:
            bits |= name(("gap", 2), height[2], 2)
        for k in range(1, 2 * height[r] + 1):
            anchor = next(i for i in range(1, r + 1) if 2 * height[i] >= k)
            cutoff = v[index[anchor - 1]]
            # Distinct fixed names for these few faces suffice in this test.
            face = sum(1 << i for i in index if v[i] << (d * k) >= cutoff)
            bits |= name(("letter", k), face, width)
        return bits

    assert point(zero) == set()
    for i in range(width):
        j = (i + 1) % width
        for a, b in [(i, j), (j, i)]:
            rays = [vec(a, b, 1 << e, 1) for e in range(M + 1)]
            rays.append(vec(a, b, 1, 0))
            for v in rays:
                labels[frozenset([v])] = point(v)
            for v, w in zip(rays, rays[1:]):
                mid = tuple(x + y for x, y in zip(v, w))
                # In dimension two every cutoff crossing is a mesh endpoint.
                labels[frozenset([v, w])] = point(v) | point(w) | point(mid)
    assert len(labels) == 1 + 4 * width * (M + 1)
    for s, a in labels.items():
        for t, b in labels.items():
            assert (s <= t) == (a <= b), (s, t)
    print(f"{n}-gon, {len(labels)} cones, {len(labels) ** 2} ordered pairs checked")


def varying(loss, heights, step):
    """Slots where the last rank can change membership in a box of losses.

    Index j with finite entry e represents the closed loss interval
    [e-1,e]. M+1 represents the tail [M,infinity]. Zero-based ranks.
    """
    M = 2 * len(heights) * heights[-1] + 1
    slots = []
    for k in range(1, 2 * heights[-1] + 1):
        j = next(i for i, h in enumerate(heights) if 2 * h >= k)
        tail = loss[j:]
        if M + 1 in tail:
            continue
        upper = sum(tail)
        if upper - len(tail) <= step * k < upper:
            slots.append(k)
    return slots


def boxes():
    # All possible strictly increasing heights through 5 for three ranks.
    # Only the last rank is tested for each height list.
    checked = changed = 0
    for d in (2, 3):
        for heights in combinations(range(1, 6), d):
            M = 2 * d * heights[-1] + 1
            for loss in product(range(1, M + 2), repeat=d - 1):
                slots = varying(loss, heights, d)
                assert len(slots) <= 1
                checked += 1
                changed += bool(slots)
    assert changed > 0
    print(f"{checked} height and loss boxes, {changed} with one variable slot")
    assert varying((1, 2), (3, 4, 5), 1) == [1, 2]
    print("Step one permits two variable slots for a single rank.")


if __name__ == "__main__":
    controls()
    polygon(3)
    polygon(4)
    boxes()
