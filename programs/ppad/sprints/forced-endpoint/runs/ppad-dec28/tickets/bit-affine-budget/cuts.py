"""Finite checks of the graph and Walsh calculations. No CNF solver."""
from collections import Counter


def directions(m, copies):
    return (list(range(m)) + list(reversed(range(m-1))))*copies


def transitions(m):
    # Exact distributions from starting index 0. Translating the starting
    # label translates the law. Count all coin words, including repeat bits.
    masks = directions(m, 3)
    count = 0
    for start in range(len(masks)):
        ways = [1] + [0]*((1 << m)-1)
        seen = set()
        for offset, t in enumerate(masks[start:], 1):
            seen.add(t)
            ways = [v + ways[i ^ (1 << t)] for i, v in enumerate(ways)]
            assert sum(ways) == 1 << offset
            assert len(seen) >= min(m, offset//2)
            end = start + offset
            target = masks[end] if end < len(masks) else 0
            peak = max(v + ways[i ^ (1 << target)] for i, v in enumerate(ways))
            assert peak << min(m, offset//2) <= 2 << offset
            count += 1
    return count


def tiny_graph():
    # Small wiring test only. Four positions and two banks, one final pair
    # of comparisons per two indices. A unit charge at vertex zero.
    axes = directions(2, 2) + [0]
    wires = []

    def vertex(t, i):
        j = 1 - axes[t]
        return 2*t + ((i >> j) & 1)

    for t in range(len(axes)-1):
        for i in range(4):
            wires.append((vertex(t, i), vertex(t+1, i)))
    steps = 2*len(axes)
    masks = [0]*steps
    for j, (u, v) in enumerate(wires):
        for x in (u, v):
            masks[x] |= 3 << (2*j)
    cuts = [0]
    for h in masks:
        cuts += [x ^ h for x in cuts]
    assert set(Counter(cuts).values()) == {2}
    return masks, cuts, 1 << (2*len(wires))


def test_dual():
    masks, cuts, hub = tiny_graph()
    full = len(cuts)-1
    internal = masks[4]
    assert internal.bit_count() == 8
    assert {h for h in cuts if h & ~internal == 0} == {0, internal}
    for u in ({0}, {0, hub, internal ^ hub, internal}):
        w = 4
        near = {t for t, h in enumerate(cuts) if min((h ^ a).bit_count() for a in u) <= w}
        component = {0}
        while True:
            adjacent = {t ^ (1 << v) for t in component for v in range(len(masks))}
            new = (near & adjacent) - component
            if not new:
                break
            component.update(new)
        assert full not in component
        assert not any(full ^ t in component for t in component)
        mu = {cuts[t]: 1-2*(t & 1) for t in component}
        pairs = 0
        for t in near:
            for v, h in enumerate(masks):
                if t ^ (1 << v) in near:
                    assert mu.get(cuts[t] ^ h, 0) == (1-2*(v == 0))*mu.get(cuts[t], 0)
                    pairs += 1
        print("space size, near, component, pairs", len(u), len(near), len(component), pairs)
        if len(u) > 1:
            assert mu[internal] == 1
            # The only two supported characters on this local cube. The
            # two inputs decode to 0 and both outputs to 1 in the first test.
            for assignment in range(256):
                odd = assignment.bit_count() % 2
                numerator = mu[0] + mu[internal]*(1-2*odd)
                assert numerator == (0 if odd else 2)
                if assignment == 0b01010000:
                    print("even count error", numerator, "/ 256")


if __name__ == "__main__":
    print("intervals", sum(transitions(m) for m in range(2, 9)))
    test_dual()
