"""Structural controls for hour six. No circuit minimization or oracle implementation."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product


def raw_graphs():
    # Isolated raw bit, one-raw pin (including an earlier answer on its
    # other input), forcing two-raw gate, or XOR with two raw pins.
    n = 6
    edges = [(i, j, a) for i, j in combinations(range(n), 2) for a in (0, 1, 2)]
    gates = edges + [(i, i, 3) for i in range(n)]
    totals = Counter()
    for gs in combinations_with_replacement(gates, 3):
        charge = sum(1 + (kind == 2) for _, _, kind in gs)
        neighbors = [set() for _ in range(n)]
        bad = set()
        for i, j, kind in gs:
            neighbors[i].add(j)
            neighbors[j].add(i)
            if kind >= 2:
                bad.update((i, j))
        unseen = set(range(n))
        leaves = [[], []]
        while unseen:
            root = min(unseen)
            comp = {root}
            stack = [root]
            while stack:
                v = stack.pop()
                stack.extend(neighbors[v] - comp)
                comp.update(neighbors[v])
            unseen -= comp
            own = [g for g in gs if g[0] in comp]
            if comp & bad or len(own) != len(comp) - 1:
                continue
            if not own:
                leaves[0].append(root)
                continue
            v = min(i for i in comp if len(neighbors[i]) == 1)
            i, j, kind = next(g for g in own if v in g[:2])
            leaves[kind].append(v)
        selected = max(leaves, key=len)
        value = leaves.index(selected)
        assert 2 * len(selected) >= n - charge
        totals['graphs'] += 1
        # AND forces at zero, OR at one. Check every simultaneous change.
        for bits in product((0, 1), repeat=len(selected)):
            x = [value] * n
            for v, bit in zip(selected, bits):
                x[v] = bit
            for i, j, kind in gs:
                if kind == 3:
                    assert x[i] == value
                elif kind == 2:
                    assert x[i] ^ x[j] == 0
                elif kind == 1:
                    assert x[i] | x[j] == value
                else:
                    assert x[i] & x[j] == value
            totals['settings'] += 1
    print('raw restrictions', dict(totals))


def matching():
    # One loop per block and a cycle. The first endpoint owns the reply.
    pairs = [(4*i, 4*i+1) for i in range(4)]
    pairs += [(4*i+2, 4*((i+1) % 4)+3) for i in range(4)]
    full = (1 << 16) - 1
    positives = {x ^ delta for x in (0, 1, 16, 256)
                 for delta in (0, 3, full, full ^ 3)}
    totals = Counter()
    for count in range(9):
        edges = pairs[:count]
        flipped = sum((1 << i) | (1 << j) for i, j in edges)
        assert len({p for e in edges for p in e}) == 2 * count
        assert max(Counter(i//4 for i, _ in edges).values(), default=0) <= 2

        def label(x):
            syndrome = sum((((x >> i) ^ (x >> j)) & 1) << i for i, j in edges)
            return (x & ~flipped) | syndrome

        references = {}
        for x in sorted(positives):
            references.setdefault(label(x), x)

        def attempt(x, ref):
            active = {b for b in range(4) if ((x ^ ref) >> (4*b)) & 15}
            if len(active) > 2:
                return False
            rebuilt = ref
            for i, j in edges:
                if i//4 in active and j//4 in active and (x ^ ref) & (1 << i):
                    rebuilt ^= (1 << i) | (1 << j)
            if label(x) == label(ref):
                assert rebuilt == x
            return rebuilt in positives

        for x in range(1 << 16):
            z = label(x)
            ref = references.get(z, 0)
            first = attempt(x, ref)
            passed = first or attempt(x, ref ^ flipped)
            assert (passed and z in references) == (x in positives)
            totals['cases'] += 1
            totals['second pass needed'] += int(x in positives and not first)
            totals['false hits without image check'] += int(passed and z not in references)
    assert totals['second pass needed'] and totals['false hits without image check']
    print('matching', dict(totals))


def restarts():
    total = inside = escapes = fail_without = 0
    for unpaired in range(3, 7):
        for order in permutations(range(3)):
            assigned = dict(zip((i for i in range(3,7) if i != unpaired), order))
            choices = [list(combinations(range(i), 2)) if i == unpaired else
                       [(assigned[i], j) for j in range(i) if j != assigned[i]]
                       for i in range(3, 7)]
            for pins in product(*choices):
                for unit in combinations(range(3), 2):
                    for avoid in range(3, 7):
                        reached = set(unit)
                        forced = set()
                        for i, (a, b) in enumerate(pins, 3):
                            if i == avoid:
                                continue
                            if i in assigned and b in reached:
                                if a not in unit:
                                    forced.add(i)
                                else:
                                    inside += 1
                            if a in reached or (i not in assigned and b in reached):
                                reached.add(i)
                        actual = set(unit)
                        unrestricted = set(unit)
                        for i, (a, b) in enumerate(pins, 3):
                            if i == avoid:
                                continue
                            if i not in forced and (a in actual or b in actual):
                                actual.add(i)
                            if a in unrestricted or b in unrestricted:
                                unrestricted.add(i)
                        assert actual <= reached, (unit, pins, avoid)
                        total += 1
                        escapes += bool(forced)
                        fail_without += bool(unrestricted - reached)
    print('instances, internal restarts, external forcing instances, failures if unforced',total,inside,escapes,fail_without)


if __name__ == "__main__":
    raw_graphs()
    matching()
    restarts()
