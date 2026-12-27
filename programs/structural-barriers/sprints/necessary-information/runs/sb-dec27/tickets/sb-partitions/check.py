"""Exact finite tests of the row-partition proof. Run python3 -B check.py."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial, prod


def one_cell():
    """An optimal equal-only code can have only two row types in every cell."""
    h = 6
    a = frozenset(range(h // 2))
    b = frozenset(range(h // 2, h))
    counts = Counter(tuple(i in a for i in x) for x in permutations(range(h)))
    for choice in product((a, b), repeat=h):
        assert prod(map(len, choice)) == (h // 2) ** h
        assert max(Counter(choice).values()) >= h // 2
        if choice.count(a) == h // 2:
            assert counts[tuple(s == a for s in choice)] == factorial(h // 2) ** 2
            assert all(sum(i in s for s in choice) == h // 2 for i in range(h))
    assert len(counts) == 20 and sum(counts.values()) == factorial(h)
    print("One-cell control: 64 equal-volume cells, 720 permutations,",
          len(counts), "cells reached by permutations")


# Finite local instances of the split rule, with a hub and seven matched pairs.
# These lists test (2)-(4). They do not assert a protocol at q = 8.
H, Q, T = 16, 8, 8
ROWS = frozenset(range(H))
EDGES = ([(0, v) for v in range(1, H)]
         + [(v, v + 1) for v in range(1, H - 1, 2)])


@lru_cache(None)
def local(part):
    """Assign membership lists before choosing a letter at this node."""
    lists = {u: {0} for u in part}
    pairs = [part & {v, v + 1} for v in range(1, H, 2)]
    active = [s for s in pairs if s]
    for j in range(7):
        # Use one of two complementary letters for each non-hub group.
        pos = j % len(active)
        load = [0, 0]
        for group in active[pos:] + active[:pos]:
            side = int(load[0] > load[1])
            load[side] += len(group)
            for u in group:
                # One member of each intact pair omits its designated letter.
                if len(group) == 2 and u == 2 * j + 1:
                    continue
                lists[u].add(1 + 2 * j + side)
    cuts = {}
    for i in range(H):
        left = frozenset(u for u in part if i in lists[u])
        right = part - left
        if 4 * min(len(left), len(right)) >= len(part):
            cuts[i] = (left, right)
    assert len(cuts) * 2 >= H
    loss = {u: F(Q - len(s), H) for u, s in lists.items()}
    assert min(loss.values()) >= 0
    local_prob = {}
    for u, v in EDGES:
        if {u, v} <= part:
            assert len(lists[u] | lists[v]) <= Q
            local_prob[u, v] = F(len(cuts.keys() & (lists[u] ^ lists[v])), len(cuts))
            assert local_prob[u, v] <= 2 * (loss[u] + loss[v])
    return cuts, loss, local_prob


def histories(part):
    if len(part) < T:
        yield F(1), (part,), ()
        return
    cuts, _, _ = local(part)
    for i, (left, right) in cuts.items():
        for (pl, bl, hl), (pr, br, hr) in product(histories(left), histories(right)):
            yield pl * pr / len(cuts), bl + br, ((part, i),) + hl + hr


def adaptive_test():
    draws = list(histories(ROWS))
    assert sum(mass for mass, _, _ in draws) == 1
    visits, joint, terminal = Counter(), Counter(), Counter()
    final = Counter()
    for mass, blocks, log in draws:
        assert sum(map(len, blocks)) == H and frozenset.union(*blocks) == ROWS
        assert all(T <= len(b) * 4 and len(b) < T for b in blocks)
        assert len(log) == len(blocks) - 1 < 4 * H // T
        assert len(set(w for w, _ in log)) == len(log)
        terminal[frozenset(blocks)] += mass
        for w, i in log:
            visits[w] += mass
            joint[w, i] += mass
        for u, v in EDGES:
            apart = not any({u, v} <= b for b in blocks)
            crossings = sum({u, v} <= w and
                            ((u in local(w)[0][i][0]) != (v in local(w)[0][i][0]))
                            for w, i in log)
            assert crossings == int(apart)
            if apart:
                final[u, v] += mass
    assert len(set(visits.values())) > 1
    assert sum(visits.values()) <= F(4 * H, T)
    charges, predicted = Counter(), Counter()
    for w, reach in visits.items():
        cuts, loss, split = local(w)
        assert all(joint[w, i] == reach / len(cuts) for i in cuts)
        for u, value in loss.items():
            charges[u] += 2 * reach * value
        for e, prob in split.items():
            predicted[e] += reach * prob
    budget = max(sum(local(w)[1].values()) for w in visits)
    assert sum(charges.values()) <= 8 * H * budget / T
    assert all(final[e] == predicted[e] for e in EDGES)
    assert all(final[u, v] <= charges[u] + charges[v] for u, v in EDGES)

    threshold = F(T, H)
    z = {u for u in ROWS if charges[u] > threshold / 2}
    remaining = [e for e in EDGES if not z.intersection(e)]
    assert z == {0} and len(remaining) == 7
    for u, v in remaining:
        after = sum(p for blocks, p in terminal.items()
                    if not any({u, v} <= (b - z) for b in blocks))
        assert after == final[u, v] <= threshold
    assert (len(draws), len(terminal), len(visits)) == (742, 122, 14)
    assert sum(visits.values()) == F(31, 14)
    assert sum(charges.values()) == F(355, 112)
    assert max(final[e] for e in remaining) == F(6, 49)
    print(f"Adaptive example: {len(draws)} histories, {len(terminal)} partitions,",
          f"{len(visits)} split nodes, {len(EDGES)} edges, exception {z}")
    print("Expected split count", sum(visits.values()), "total charge", sum(charges.values()),
          "largest surviving edge probability", max(final[e] for e in remaining))


def marked_partitions(n):
    """Label zero is reserved for the exceptional set, possibly empty."""
    def extend(word, largest):
        if len(word) == n:
            yield word
            return
        for x in range(largest + 2):
            yield from extend(word + (x,), max(largest, x))

    yield from extend((), 0)


def rook_test():
    """Average over the two steps of the rook path for all partial partitions."""
    tested = 0
    for n in (2, 3):
        size = n * n
        edges = [(u, v) for u, v in combinations(range(size), 2)
                 if u // n == v // n or u % n == v % n]
        assert len(edges) == n * n * (n - 1)
        for labels in marked_partitions(size):
            counts = Counter(labels)
            z = counts.pop(0, 0)
            b = max(counts.values(), default=1)
            crossing = sum(1 for u, v in edges if labels[u] and labels[v]
                           and labels[u] != labels[v])
            # The probability for two independent endpoints to share a block
            # after extending by singleton exceptions is same / size^2.
            same = z + sum(k * k for k in counts.values())
            assert same <= b * size
            # Each surviving crossing edge is used in its two orientations,
            # each with probability 1/n^3, on the unique relevant step.
            assert size ** 2 - same <= 2 * crossing * n + 4 * z * size
            tested += 1
    assert tested == 116027
    print(f"Two-step rook bound: {tested} marked partitions at side lengths 2 and 3")
    for t in (2, 10, 100):
        n = t * t
        core = n * n * (n - 1)
        extra = t * (t ** 3) * (t ** 3 - 1) // 2
        assert F(core, core + extra) < F(2, t)
        assert F(t ** 3, 2 * n * n) == F(1, 2 * t)
    assert min(F(1, 12 ** 2 * 512), F(1, 12 ** 3 * 16)) == F(1, 73728)


if __name__ == "__main__":
    one_cell()
    adaptive_test()
    rook_test()
