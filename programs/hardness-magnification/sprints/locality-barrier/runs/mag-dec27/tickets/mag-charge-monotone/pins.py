"""Check the two alternatives in oracle.md on small signed AND DAGs."""
from collections import Counter
from itertools import combinations, product
from random import Random

RNG = Random(317451)
COUNTS = Counter()


def components(size, edges):
    parent = list(range(size))

    def find(x):
        while x != parent[x]:
            x = parent[x]
        return x

    for x, y in edges:
        parent[find(y)] = find(x)
    return [find(i) for i in range(size)]


def matching(A, gates):
    # Try each binary gate in topological order, keeping earlier successes.
    owner = {}

    def place(g, seen):
        for i in gates[g]:
            if i < A and i not in seen:
                seen.add(i)
                if i not in owner or place(owner[i], seen):
                    owner[i] = g
                    return True
        return False

    for g in gates:
        place(g, set())
    return {g: i for i, g in owner.items()}


def check(A, queries, pairs, outputs):
    start = A + queries
    T = start + len(pairs)
    gates = dict(enumerate(pairs, start))
    signed = {g: (RNG.randrange(2), RNG.randrange(2)) for g in gates}
    match = matching(A, gates)
    # Whole truth tables in columns, including every answer pin assignment.
    scale = 1 << start
    ones = (1 << scale) - 1
    cols = [ones // (1 + (1 << (1 << i))) << (1 << i) for i in range(start)]
    for g, (u, v) in gates.items():
        a, b = signed[g]
        cols.append((cols[u] ^ (a * ones)) & (cols[v] ^ (b * ones)))

    def verify(i, controls, kind):
        assert i < A and i not in controls
        restrict = ones ^ cols[i]
        for u, x in controls.items():
            assert u < A
            restrict &= cols[u] if x else ones ^ cols[u]
        assert restrict.bit_count() == 1 << (start - 1 - len(controls))
        for j in outputs:
            assert not ((cols[j] ^ (cols[j] >> (1 << i))) & restrict)
        COUNTS[kind] += 1
        COUNTS["assignments"] += restrict.bit_count()
        COUNTS["max_controls"] = max(COUNTS["max_controls"], len(controls))

    # Count all trees without stubs, even if this case would not be needed.
    labels = components(A, [(u, v) for u, v in pairs if max(u, v) < A])
    trees = 0
    for c in set(labels):
        group = {i for i in range(A) if labels[i] == c}
        incidence = [g for g in gates if group.intersection(gates[g])]
        assert len(incidence) >= len(group)-1
        if len(incidence) != len(group)-1:
            continue
        trees += 1
        if group.intersection(outputs):
            continue
        degree = Counter(i for g in incidence for i in gates[g])
        i = min(group, key=lambda h: degree[h])
        assert degree[i] <= 1
        controls = {}
        if incidence:
            g, = [g for g in incidence if i in gates[g]]
            other = 1 - gates[g].index(i)
            controls[gates[g][other]] = signed[g][other]
        verify(i, controls, "leaves")
    assert trees == A - len(match)

    # Count all components with no outputs after removing opposite pins.
    keep, cut = [], {}
    child = [[] for _ in range(T)]
    for g, pair in gates.items():
        for i in pair:
            if g in match and match[g] != i:
                cut[g] = i
            else:
                keep.append((g, i))
                child[i].append(g)
    label = components(T, keep)
    inactive = set(label[:A]) - {label[o] for o in outputs}
    assert len(inactive) >= A + len(match) - len(gates) - len(outputs)
    assert len(cut) == len(match)
    used = set()
    for c in inactive:
        # Stress the earliest matching condition on every row of the component.
        for i in range(A):
            if label[i] != c:
                continue
            reach = {i}
            for j in range(T):
                if j in reach:
                    reach.update(child[j])
            controls = {}
            for g, tail in cut.items():
                if tail in reach:
                    assert label[tail] == c
                    u = match[g]
                    assert u != i and u not in controls
                    controls[u] = signed[g][gates[g].index(u)]
                    used.add(g)
            verify(i, controls, "component_rows")
    assert len(used) <= A
    COUNTS["graphs"] += 1


def main():
    # All normalized three-gate topologies, ten selected one- or two-output lists.
    for pairs in product(*(combinations(range(4 + g), 2) for g in range(3))):
        for outputs in ((6,), (0,), (3,), (4,), (5,), (0, 6), (4, 6), (5, 6),
                        (3, 5), (6, 6)):
            check(3, 1, pairs, outputs)
    print("exhaustive topologies and indicated outputs", dict(COUNTS))
    COUNTS.clear()
    for _ in range(5000):
        A = RNG.randint(4, 10)
        Q = RNG.randint(0, 2)
        count = RNG.randint(A // 2, 2 * A)
        pairs = [tuple(RNG.sample(range(A + Q + j), 2)) for j in range(count)]
        outputs = (A + Q + count - 1, RNG.randrange(A + Q + count))
        check(A, Q, pairs, outputs)
    print("random graphs", dict(COUNTS))

    # Countercontrol: matching the later gate cuts an alternate path from i.
    # h = i OR (i AND q). Fixing q cannot make h insensitive to i.
    gates = {2: (0, 1), 3: (0, 2)}
    assert matching(1, gates) == {2: 0}
    assert all((i or (i and q)) == i for i, q in product(range(2), repeat=2))
    print("late matching countercontrol passed")


if __name__ == "__main__":
    main()
