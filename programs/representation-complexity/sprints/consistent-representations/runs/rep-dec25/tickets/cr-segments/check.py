"""Independent finite diagnostics for cr-segments. Run with Python 3.13."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def trees(n):
    """All rooted binary trees on n payload leaves, with an extra output above."""
    if n == 1:
        yield (1,)
        return
    leaf = 1 << (n - 1)
    for tree in trees(n - 1):
        for edge in tree:
            # Subdivide that edge, also allowing the one to the output.
            yield (leaf, edge | leaf) + tuple(
                u | leaf if u != edge and edge & u == edge else u for u in tree
            )


def merge_tree(atoms, rng):
    nodes = list(atoms)
    pool = list(nodes)
    while len(pool) > 1:
        a = pool.pop(rng.randrange(len(pool)))
        b = pool.pop(rng.randrange(len(pool)))
        pool.append(a | b)
        nodes.append(a | b)
    return nodes


def test_tree(tree, slots, selections):
    def lca(labels):
        return min((u for u in tree if labels & u == labels), key=int.bit_count)

    tops = [lca(s) for s in slots]
    edges = [{u for u in tree if 0 < (u & s) < s} for s in slots]
    hulls = [e | {v} for v, e in zip(tops, edges)]
    vertex_load = Counter(v for h in hulls for v in h)
    edge_load = Counter(v for e in edges for v in e)
    peak = max(vertex_load.values())
    assert 2 * peak <= 3 * max(edge_load.values())
    pairs = sum(bool(a & b) for a, b in combinations(hulls, 2))
    assert pairs == (sum(comb(i, 2) for i in vertex_load.values())
                     - sum(comb(i, 2) for i in edge_load.values()))
    assert pairs <= len(slots) * (peak - 1)
    hist = Counter()
    deletions = Counter()
    for chosen in selections:
        if any(hulls[i] & hulls[j] for i, j in combinations(chosen, 2)):
            hist["meet"] += 1
            continue
        live = sum(slots[i] for i in chosen)
        mark = {}
        for i in chosen:
            foreign = tops[i] & (live ^ slots[i])
            # The least descendant cluster containing all foreign leaves
            # is an allowable hole exactly when it contains no own leaf.
            hole = lca(foreign) if foreign else 0
            if hole & slots[i]:
                rest = tuple(j for j in chosen if j != i)
                reps = [slots[j] & -slots[j] for j in rest]
                forks = {lca(a | b) for a, b in combinations(reps, 2)}
                assert len(forks) == len(rest) - 1
                assert hulls[i] & forks
                deletions[rest] += 1
            else:
                mark[i] = {tops[i], hole} - {0}
        if len(mark) != len(chosen):
            hist["fork"] += 1
            continue
        # Symmetric difference of cuts, interpreted by root-to-leaf parity.
        for size in range(1, 1 + len(chosen)):
            for union in combinations(chosen, size):
                cuts = set()
                for i in union:
                    cuts ^= mark[i]
                assert len(cuts) <= 2 * size
                color = 0
                for edge in cuts:
                    color ^= edge
                assert color & live == sum(slots[i] for i in union)
        hist["pass"] += 1
    for rest, count in deletions.items():
        assert count <= peak * (len(rest) - 1)
    return hist


def geometry():
    # Unequal slots, 7 payload leaves plus the output.
    hist = Counter()
    for tree in trees(7):
        hist.update(test_tree(tree, [7, 24, 96], [(0, 1, 2)]))
    assert sum(hist.values()) == 10395 and len(hist) == 3
    print("seven payload leaves", dict(hist))

    # Three groups of three slots, quotas 1, 2, 1. Sites inside an
    # unselected slot are fixed, even inside a selected slot's hull.
    rng = Random(7301)
    slots = [7 << (3 * i) for i in range(9)]
    masks = [(a, b, c, d) for a in range(3) for b, c in combinations(range(3, 6), 2)
             for d in range(6, 9)]
    hist.clear()
    for k in range(10):
        for _ in range(25):
            tree, frontier = [], []
            for i in range(9):
                bits = [1 << (3 * i + j) for j in range(3)]
                if i < k:
                    tree.extend(merge_tree(bits, rng)[:-1])
                    frontier.append(slots[i])
                else:
                    frontier.extend(bits)
            tree.extend(merge_tree(frontier, rng))
            hist.update(test_tree(tree, slots, masks))
    assert len(hist) == 3
    print("27 payload leaves", dict(hist))

    # Three cherries, each enforcing equality. After ordering the rows by
    # a,b,c, the nonzero columns of the joint matrix are distinct unit axes.
    support = [(a, b, c, a, b, c) for a, b, c in product(range(2), repeat=3)]
    for outs, rank in [({0}, 4), ({1}, 4), ({0, 1}, 8)]:
        nonzero = [(v[:3], v[3:]) for v in support if v[5] in outs]
        assert all(len({p[j] for p in nonzero}) == len(nonzero) == rank for j in (0, 1))
    print("output slices 4, 4, joint rank 8")


def gram_test():
    """A signed test law with six live payload bits, bond two and local flags."""
    bits = (0, 1)
    rng = Random(17)
    core = [{p: rng.randrange(-2, 3) for p in product(bits, repeat=4)} for _ in range(6)]
    mass = Counter()
    incoherent = Counter()
    for word in product(bits, repeat=6):
        for flags in product(bits, repeat=6):
            total = 0
            for interior in product(bits, repeat=5):
                path = (0,) + interior + (0,)
                value = 1
                for i in range(6):
                    value *= core[i][word[i], flags[i], path[i], path[i+1]]
                total += value
                incoherent[word] += value**2
            mass[word] += total**2
    assert mass != incoherent and min(mass.values()) > 0
    expected = Counter()
    for word, value in mass.items():
        for j in range(7):
            expected[word[:j]] += value
    # Independently sum out the entire suffix on a two-dimensional bond.
    # Check every prefix and positive semidefiniteness, including rank loss.
    gram = {(i, j): int(i == j == 0) for i in bits for j in bits}
    ranks = set()
    for t in range(6, -1, -1):
        det = gram[0, 0] * gram[1, 1] - gram[0, 1] * gram[1, 0]
        assert gram[1, 0] == gram[0, 1]
        assert min(gram[0, 0], gram[1, 1], det) >= 0
        ranks.add(2 if det else 1)
        for word in product(bits, repeat=t):
            actual = 0
            for flags in product(bits, repeat=t):
                row = [1, 0]
                for i, (x, a) in enumerate(zip(word, flags)):
                    row = [sum(row[u] * core[i][x, a, u, v] for u in bits) for v in bits]
                actual += sum(row[i] * gram[i, j] * row[j] for i, j in product(bits, repeat=2))
            assert expected[word] == actual
        if t:
            A = core[t-1]
            gram = {(i, j): sum(A[x, a, i, u] * gram[u, v] * A[x, a, j, v]
                               for x, a, u, v in product(bits, repeat=4))
                    for i, j in product(bits, repeat=2)}
    assert ranks == {1, 2}
    print("signed law, Gram prefix identities", len(expected))
    return {x: Fraction(z, expected[()]) for x, z in expected.items()}


def prefixes():
    marginal = gram_test()
    # Six slots with two payload bits each, quotas 1 and 2.
    def encode(header, mask, payload):
        return header + tuple(v for i, bit in enumerate(mask)
                              for v in (bit, payload[2*i], payload[2*i+1]))

    full = Counter()
    for a in range(3):
        for b, c in combinations(range(3, 6), 2):
            mask = [int(i in (a, b, c)) for i in range(6)]
            for live in product(range(2), repeat=6):
                it = iter(live)
                payload = [next(it) if s else 0 for s in mask for _ in range(2)]
                full[encode((0, 0), mask, payload)] += marginal[live] / 27
    for parity, header in enumerate(((0, 1), (1, 0))):
        pairs = range(parity, 11, 2)
        for values in product(range(2), repeat=len(pairs)):
            payload = [0] * 12
            for i, v in zip(pairs, values):
                payload[i] = payload[i+1] = v
            full[encode(header, [0] * 6, payload)] += Fraction(1, 3 * 2**len(pairs))
    assert sum(full.values()) == 1

    def readout(prefix):
        if len(prefix) < 2:
            return 1 if not prefix else Fraction(2 - prefix[0], 3)
        branch = 2 * prefix[0] + prefix[1]
        if branch == 3:
            return 0
        live, count, pending = (), 0, None
        prob = Fraction(1, 3)
        for j, v in enumerate(prefix[2:]):
            slot, pos = divmod(j, 3)
            if not branch:
                q = 1 + slot // 3
                if pos == 0:
                    if slot % 3 == 0:
                        count = 0
                        prob /= comb(3, q)
                    selected = v
                    count += selected
                    if count > q or count + 2 - slot % 3 < q:
                        return 0
                elif selected:
                    live += (v,)
                elif v:
                    return 0
            elif not pos:
                if v:
                    return 0
            else:
                idx = slot * 2 + pos - 1
                if pending is not None:
                    if v != pending:
                        return 0
                    pending = None
                elif idx % 2 == branch - 1 and idx < 11:
                    pending = v
                    prob /= 2
                elif v:
                    return 0
        if not branch:
            if len(prefix) > 2:
                prob *= comb(2 - slot % 3, q - count)
            prob *= marginal[live]
        return prob

    expected = Counter()
    for word, value in full.items():
        for j in range(len(word)+1):
            expected[word[:j]] += value
    tested = {()} | {word + (i,) for word in expected if len(word) < 20 for i in (0, 1)}
    for word in tested:
        assert readout(word) == expected[word], word
    print("visible words, positive prefixes, checked readouts", len(full), len(expected), len(tested))


def schedule():
    t = 100001
    H0 = 2 + 160 * t**4 * (36 * 10**7 * (t + 1) + 1)

    def length(k):
        H = 2 * k
        b = 10**7 * k * (t * k + 2) * k**4
        m = 2 * H * (4*k + 1) * (H * t**2)**2
        S = k * (t + 1)
        meet = Fraction(6*k*H*t*t, m)
        branch = Fraction(6*k*(S-2)*S, m-t+1)
        assert meet + branch < Fraction(1, 2)
        result = 2 + H * m * (36*b + 1)
        assert result <= H0 * k**11
        return result

    def copies(j, k):
        return (j >> (k**6)) - (j >> (k**6 + 1))

    def end(j):
        return j + sum(copies(j, k) * (length(k)-1) for k in range(2, 11)
                       if k**6 < j.bit_length())

    checks = 0
    for k in (2, 3, 4, 5, 6, 8, 10):
        size = length(k)
        for odd in (1, 3, 13):
            i = odd << (k**6)
            before, final = end(i-1), end(i)
            assert final - before == size and final <= i * (1 + H0)
            for offset in (0, 1, 2, size // 2, size - 1, size):
                N = before + offset
                started, completed = i - (offset == 0), i - (offset < size)
                assert copies(started, k) == odd // 2 + (offset > 0)
                assert copies(completed, k) == odd // 2 + (offset == size)
                assert copies(started, k) <= (N >> (k**6))
                J = N // (1 + H0)
                assert end(J) <= N and copies(J, k) <= copies(completed, k)
                assert J <= ((copies(J, k) + 1) << (k**6 + 1))
                checks += 1
    print("actual schedule boundary tests", checks)
    for width in (1, 2, 3, 5, 20, 500):
        power = width**t
        k = 2 + (power - 1).bit_length()
        assert power <= 1 << (k-2)
        if k > 2:
            assert 1 << (k-3) < power
        length(k)
    print("integer width thresholds", 6)


if __name__ == "__main__":
    geometry()
    prefixes()
    schedule()
