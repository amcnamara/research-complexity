"""Check routing on physical sites using interval masks and hull coloring.

One edge is indexed by its endpoint farther from the output.  Slots are
unions of complete retained frames.  No observations are merged.
"""

from collections import Counter
from itertools import combinations
from random import Random

rng = Random(62031)
counts = Counter()


def tree(order, comb):
    """Each array node stores the mask of data positions below it."""
    tot = len(order)
    masks = [1 << i for i in range(tot)]
    parent = {}

    def build(labels):
        if len(labels) == 1:
            return labels[0]
        pivot = 1 if comb else rng.randrange(1, len(labels))
        left, right = build(labels[:pivot]), build(labels[pivot:])
        node = len(masks)
        masks.append(masks[left] | masks[right])
        parent[left] = parent[right] = node
        return node

    top = build(order)
    out = top + 1
    parent[top] = out
    depth = {out: 0}
    for i in reversed(range(out)):
        depth[i] = depth[parent[i]] + 1
    return masks, parent, depth, out


def interval(start, length):
    return ((1 << length)-1) << start


def check(n, R, length, shuffle, comb):
    width = length*R
    frames = 2 + length*n
    tot = R*frames
    order = list(range(tot))
    if shuffle == "local":
        # Interchange leaves at slot boundaries, including partial interchanges.
        for j in range(n+1):
            u = R + width*j
            if rng.random() < .8:
                i = rng.randrange(1, R+1)
                order[u-i:u+i] = reversed(order[u-i:u+i])
    elif shuffle == "global":
        rng.shuffle(order)
    elif shuffle == "slots":
        tiles = [order[u:u+width] for u in range(R, tot-R, width)]
        rng.shuffle(tiles)
        order = order[:R] + sum(tiles, []) + order[-R:]
    masks, parent, depth, out = tree(order, comb)
    crossings = [((m ^ (m >> 1)) & ((1 << (tot-1))-1)).bit_count() for m in masks]
    B = max(crossings)
    # Every edge, both matching parities, including two unmatched frames.
    groups = [[interval(i*R, 2*R) for i in range(p, frames-1, 2)]
              for p in range(2)]
    groups[1].extend([interval(0, R), interval(tot-R, R)])
    for m, hits in zip(masks, crossings):
        good = max(sum((group & m) not in (0, group) for group in partition)
                   for partition in groups)
        assert hits <= 2*(2*R-1)*good
        counts["edge_tests"] += 1

    slots = [interval(R+i*width, width) for i in range(n)]
    hulls = []
    for slot in slots:
        edges = {e for e, m in enumerate(masks) if m & slot not in (0, slot)}
        hulls.append(edges | {parent[e] for e in edges})
    load = Counter(v for hull in hulls for v in hull)
    assert 2*max(load.values()) <= 3*B and out not in load

    # Greedy coloring in increasing top depth. Choose the largest color.
    colors = []
    for i in sorted(range(n), key=lambda j: min(depth[v] for v in hulls[j])):
        for used, members in colors:
            if hulls[i].isdisjoint(used):
                used.update(hulls[i])
                members.append(i)
                break
        else:
            colors.append((set(hulls[i]), [i]))
    assert len(colors) <= max(load.values())
    chosen = max((members for _, members in colors), key=len)
    assert 3*B*len(chosen) >= 2*n
    all_slots = sum(slots[i] for i in chosen)
    exits = {}
    for i in chosen:
        # Edges towards other chosen hulls or the output, including that
        # output even when there is only one slot in the color.
        h = hulls[i]
        other = all_slots ^ slots[i]
        cuts = {e for e, p in parent.items()
                if (e in h and p not in h) or
                (e not in h and p in h and masks[e] & other)}
        assert cuts
        if len(cuts) <= 2:
            exits[i] = cuts
        else:
            counts["rejected_branch_hulls"] += 1
    assert 2*len(exits) >= len(chosen)+1
    assert 3*B*len(exits) >= n
    # Label each retained site by its component after the exit edges are
    # cut. No component may serve both sides. The output has label zero.
    retained = sum(slots[i] for i in exits)
    for r in (1, 2, 3):
        candidates = list(combinations(sorted(exits), r))
        for group in rng.sample(candidates, min(5, len(candidates))):
            cuts = set().union(*(exits[i] for i in group))
            assert len(cuts) <= 2*r
            left = sum(slots[i] for i in group)
            components = {0: 0}
            for i in range(tot):
                if (1 << i) & retained:
                    label = sum(1 << j for j, edge in enumerate(cuts)
                                if masks[edge] & (1 << i))
                    side = int(bool((1 << i) & left))
                    assert components.setdefault(label, side) == side
            counts["joint_cuts"] += 1
    counts["trees"] += 1


if __name__ == "__main__":
    for size in (18, 36):
        for sites in (2, 4, 6):
            for mode in ("none", "local", "global", "slots"):
                for comb in (False, True):
                    for _ in range(3):
                        check(size, sites, 2, mode, comb)
    assert counts["rejected_branch_hulls"] > 0
    print(dict(counts))
