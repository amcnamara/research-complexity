"""Exact small tests for path counts and the common-tree square construction.

A layer lists one predecessor bit mask per destination. In the quotient the
rows are destinations and the columns are predecessor classes. Integers in
the coded simulation are squared weights of individual runs. No real square
roots have to be rounded.
"""

from itertools import product
from math import isqrt, prod
from random import Random


def count(layers):
    values = [1]
    for layer in layers:
        values = [
            sum(v for i, v in enumerate(values) if mask & (1 << i))
            for mask in layer
        ]
    assert len(values) == 1
    return values[0]


def classes(layers):
    """Group same-signature destinations. Omit unreachable states."""
    parts = [1]
    for layer in layers:
        buckets = {}
        for v, incoming in enumerate(layer):
            row = tuple((incoming & group).bit_count() for group in parts)
            if any(row):
                buckets[row] = buckets.get(row, 0) | (1 << v)
        # Insertion order is the order of least members.
        parts = list(buckets.values())
        yield tuple(buckets)


def charge(degree):
    assert degree > 0
    return (degree - 1).bit_length()


def tags(matrices, budget):
    """Simulate all output labels together, keeping one state per prefix.

    The high bit of each code is a sentinel retaining leading zeros.
    Check for ambiguity both during the run and at the output.
    """
    active = {(0, 1, None, 1): 1}
    for t, matrix in enumerate(matrices):
        new = {}
        for (u, left, pivot, right), weight in active.items():
            successors = [j for j, row in enumerate(matrix) if row[u]]
            for v in successors:
                row = matrix[v]
                if pivot is not None:
                    n = charge(len(successors))
                    z = (right << n) + successors.index(v)
                    if z.bit_length() - 1 > budget:
                        continue
                    key = v, left, pivot, z
                else:
                    parents = [j for j, w in enumerate(row) if w]
                    n = charge(len(parents))
                    z = (left << n) + parents.index(u)
                    if t + 1 == len(matrices) or z.bit_length() - 1 > budget:
                        key = v, left, (t, u, v), 1
                    else:
                        key = v, z, None, 1
                assert key not in new
                new[key] = weight * row[u]
        active = new
    assert all(u == 0 and pivot is not None for u, _, pivot, _ in active)
    return {
        (left, pivot, right): w
        for (_, left, pivot, right), w in active.items()
    }


def enumerate_costs(matrices):
    """Independent optimum over every center of every quotient path."""
    total = {}
    for states in product(*(range(len(rows)) for rows in matrices)):
        path = (0,) + states
        weights = [rows[v][u] for rows, u, v in zip(matrices, path, states)]
        if not all(weights):
            continue
        incoming = []
        outgoing = []
        for rows, u, v in zip(matrices, path, states):
            incoming.append(charge(sum(bool(x) for x in rows[v])))
            outgoing.append(charge(sum(bool(r[u]) for r in rows)))
        cost = min(max(sum(incoming[:t]), sum(outgoing[t+1:]))
                   for t in range(len(matrices)))
        total[cost] = total.get(cost, 0) + prod(weights)
    return total


def verify(layers, budgets=(0, 1, 2)):
    matrices = tuple(classes(layers))
    histogram = enumerate_costs(matrices)
    assert sum(histogram.values()) == count(layers)
    for budget in budgets:
        exact = sum(v for k, v in histogram.items() if k <= budget)
        assert sum(tags(matrices, budget).values()) == exact
    return histogram


def programmed(steps):
    """Symbols 0, 1 write to A, 2, 3 write to B and 4 does nothing."""
    # The state order is U, A, B, V, W. U is the unit count.
    yield (1, 0, 0, 0, 0)
    for s in steps:
        first = [1, 2, 4, 0, 0]
        second = [1, 2, 4, 0, 0]
        if s < 4:
            counter = 1 + s // 2
            first[3] = s % 2
            first[4] = 1 << counter
            second[counter] |= 8 + 16
        yield tuple(first)
        yield tuple(second)
    yield (6,)


def test_steps():
    for steps in product(range(5), repeat=6):
        a = b = 0
        for s in steps:
            if s < 2:
                a = 2 * a + s
            elif s < 4:
                b = 2 * b + (s - 2)
        layers = tuple(programmed(steps))
        assert count(layers) == a + b
        assert sum(tags(tuple(classes(layers)), 0).values()) == a + b
        assert allocate(layers, len(layers) * 25)[0] == a + b
    return 5**6


def test_small():
    examples = sparse = 0
    for first in product(range(2), repeat=2):
        for edges in product(range(4), repeat=7):
            layers = (first, edges[:2], edges[2:4], edges[4:6], edges[6:])
            histogram = verify(layers)
            assert allocate(layers, 16)[0] == count(layers)
            examples += 1
            if all(sum(x.bit_count() for x in layer) <= 2 for layer in layers):
                assert set(histogram) <= {0}
                sparse += 1
    return examples, sparse


def test_dense():
    rng = Random(725)
    for _ in range(500):
        layers = [tuple(rng.randrange(2) for _ in range(4))]
        layers.extend(tuple(rng.randrange(16) for _ in range(4)) for _ in range(4))
        layers.append((rng.randrange(16),))
        verify(layers, range(5))
    # A regular dense layer can have different actual incoming subsets.
    q = 8
    masks = [i for i in range(1 << q) if i.bit_count() == 5]
    layers = [(1,) * q] + [tuple(rng.sample(masks, q)) for _ in range(128)]
    layers.append(((1 << q) - 1,))
    assert verify(layers, [0]) == {0: q * 5**128}
    assert allocate(layers, 1) == (q * 5**128, 1, 1)
    full = [(1,) * q] + [((1 << q) - 1,) * q] * 127 + [((1 << q) - 1,)]
    assert verify(full, [0]) == {0: q**128}
    assert allocate(full, 1) == (q**128, 1, 1)


def test_failure():
    # Split counts (1,1) to (1,2), then (a,b) -> (a+b,a).
    for budget in range(6):
        layers = ((1, 1), (1, 3)) + ((3, 1),) * (2 * budget + 2) + ((1,),)
        matrices = tuple(classes(layers))
        assert sum(tags(matrices, budget).values()) < count(layers)
        if budget < 3:
            verify(layers)
    return 6


def capacity(s, mantissa):
    """Round an integer up, retaining a power-of-two mantissa budget."""
    if not s:
        return 0
    quantum = max(1, (1 << (s.bit_length() - 1)) // mantissa)
    rounded = ((s + quantum - 1) // quantum) * quantum
    assert s <= rounded and mantissa * rounded <= (mantissa + 1) * s
    assert s > 1 or rounded == s
    return rounded


def slot_table(matrices, limit, mantissa):
    """Store squared amplitudes in the actual allocated positions.

    A missing dictionary entry means capacity zero. None means overflow.
    Positions filled by a real path carry its positive weight and unused
    positions carry zero. Keep the interface labels on both children.
    """
    if len(matrices) == 1:
        return {(u, v): [w] for v, row in enumerate(matrices[0])
                for u, w in enumerate(row) if w}
    mid = len(matrices) // 2
    left = slot_table(matrices[:mid], limit, mantissa)
    right = slot_table(matrices[mid:], limit, mantissa)
    result = {}
    for (u, k), a in sorted(left.items()):
        for (p, v), b in sorted(right.items()):
            if k != p:
                continue
            window = result.setdefault((u, v), [])
            if (window is None or a is None or b is None
                    or len(window) + len(a) * len(b) > limit):
                result[u, v] = None
            else:
                window.extend(x*y for x in a for y in b)
    for key, window in result.items():
        if window is not None:
            reserved = capacity(len(window), mantissa)
            result[key] = (window + [0] * (reserved - len(window))
                           if reserved <= limit else None)
    return result


def exact_runs(matrices):
    """Forward recurrence ignoring all positive multiplicities."""
    live = [1]
    for rows in matrices:
        live = [sum(n for n, w in zip(live, row) if w) for row in rows]
    return sum(live)


def allocate(layers, budget):
    matrices = tuple(classes(layers))
    h = (len(layers) - 1).bit_length()
    target = max(1, 2 * h * (budget.bit_length() - 1))
    mantissa = 1 << (target - 1).bit_length()
    result = slot_table(matrices, 2 * budget, mantissa).get((0, 0), [])
    ambiguity = exact_runs(matrices)
    if ambiguity <= budget:
        assert result is not None
        assert ambiguity <= len(result) <= 2 * ambiguity
    if result is None:
        return 0, ambiguity, 0
    assert sum(x != 0 for x in result) == ambiguity
    assert sum(result) == count(layers)
    return sum(result), ambiguity, len(result)


def test_slots():
    # Importantly, children of a small parent may have large, unused entries.
    # The right branch dies after a high-ambiguity prefix.
    dead = ((1, 1, 1), (1, 2, 6)) + ((1, 6, 2),) * 30 + ((1,),)
    assert allocate(dead, 1) == (1, 1, 1)
    # The same Fibonacci chain can be included beyond the pivot criterion.
    fib = ((1, 1), (1, 3)) + ((3, 1),) * 17 + ((1,),)
    weight, ambiguity, reserved = allocate(fib, 8192)
    assert weight == count(fib) and reserved > ambiguity
    assert allocate(fib, 64)[0] == 0
    assert sum(tags(tuple(classes(fib)), 2).values()) < weight
    # Early exits, zeros, both slack and overflow, no floating comparisons.
    rng = Random(731)
    overflows = 0
    for _ in range(2000):
        layers = [(1, 1, 1)]
        layers.extend(tuple(rng.randrange(8) for _ in range(3)) for _ in range(12))
        layers.append((rng.randrange(8),))
        raw = count(layers)
        score, paths, _ = allocate(layers, 4)
        assert score <= raw
        overflows += int(raw > 0 and score == 0)
        assert allocate(layers, max(1, paths))[0] == raw
    assert overflows > 0
    return overflows, (weight, ambiguity, reserved)


def assignment_table(keys):
    return product(range(2), repeat=len(keys))


def contract(tree, tables, limit):
    """Binary bonds. Each cluster entry is a list of squared slot weights."""
    boundary = {v: {v} for v in tree}
    state = {v: (sorted(tree[v]), {k: [x] for k, x in table.items() if x})
             for v, table in tables.items()}
    # Keep original edge identifiers while contracting clusters.
    endpoints = {e: {v for v, incident in tree.items() if e in incident}
                 for e in set().union(*tree.values())}
    owner = {v: v for v in tree}
    rounds = 0
    while len(state) > 1:
        candidates = []
        for e, pair in endpoints.items():
            a, b = sorted(owner[v] for v in pair)
            if a != b and len(state[a][0]) + len(state[b][0]) <= 4:
                candidates.append((a, b, e))
        n = len(state)
        busy = set()
        for a, b, e in candidates:
            if a in busy or b in busy:
                continue
            busy.update([a, b])
            ia, da = state.pop(a)
            ib, db = state.pop(b)
            interface = sorted(set(ia) ^ set(ib))
            assert len(interface) <= 2
            slots = {}
            for key in assignment_table(interface):
                fixed = dict(zip(interface, key))
                window = []
                for bit in (0, 1):
                    fixed[e] = bit
                    aa = da.get(tuple(fixed[i] for i in ia), [])
                    bb = db.get(tuple(fixed[i] for i in ib), [])
                    # A zero partner always overrides overflow.
                    if aa == [] or bb == []:
                        continue
                    if aa is None or bb is None or len(window) + len(aa)*len(bb) > limit:
                        window = None
                        break
                    window.extend(x*y for x in aa for y in bb)
                if window is None:
                    slots[key] = None
                elif window:
                    # Retain integers up to the entire small-test budget.
                    slots[key] = window
            state[a] = interface, slots
            moved = boundary.pop(b)
            boundary[a].update(moved)
            for v in moved:
                owner[v] = a
        assert 50 * (n - len(state)) >= n
        rounds += 1
    assert rounds <= len(tree)
    return next(iter(state.values()))[1].get((), [])


def test_trees():
    rng = Random(1871)
    cases = 0
    for n in range(2, 11):
        for _ in range(40):
            tree = {i: set() for i in range(n)}
            for i in range(1, n):
                p = rng.choice([v for v in range(i) if len(tree[v]) < 3])
                tree[p].add(i-1)
                tree[i].add(i-1)
            tables = {
                v: {k: rng.choice([0, 1, 2, 3]) for k in assignment_table(edges)}
                for v, edges in tree.items()
            }
            direct = []
            for bits in assignment_table(range(n-1)):
                score = prod(tables[v][tuple(bits[e] for e in sorted(edges))]
                             for v, edges in tree.items())
                if score:
                    direct.append(score)
            actual = contract(tree, tables, 1 << n)
            assert sorted(actual) == sorted(direct)
            little = contract(tree, tables, 4)
            assert (little is None) == (len(direct) > 4)
            if little is not None:
                assert sorted(little) == sorted(direct)
            cases += 1
    return cases


def test_differences():
    """The cyclic identity by exact counting and the difference set by integers."""
    for n in range(1, 65):
        m = 8 * n
        u = isqrt(m - 1) + 1
        indices = set(range(u)) | {j * u % m for j in range(u + 1)}
        assert len(indices) <= 2 * u + 1
        assert {(a-b) % m for a in indices for b in indices} == set(range(m))
        half = set(range(m // 2))
        for t in range(m // 2 + 1):
            assert len(half ^ {(x + t) % m for x in half}) == 2 * t


if __name__ == "__main__":
    print("All width-two chains and sparse subcollection", test_small())
    print("Six-step programs", test_steps())
    test_dense()
    print("Random width-four examples and long dense controls", 500, 2)
    print("Budgets with a strict omission", test_failure())
    print("Overflows in 2000 chains and Fibonacci (weight, paths, slots)", test_slots())
    print("Branched contractions with binary bonds", test_trees())
    test_differences()
    print("Cyclic half-interval and difference basis sizes", 64)
