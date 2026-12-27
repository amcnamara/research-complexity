"""Finite tests of the projection, read restrictions and counting argument."""
from itertools import combinations, product
from random import Random


def projections():
    """Delete up to five edges of the cube graph, including nontrivial cuts."""
    edges = [(u, u ^ b) for u in range(8) for b in (1, 2, 4) if u < (u ^ b)]
    words = [[] for _ in range(8)]
    for z in range(1 << len(edges)):
        syndrome = 1  # sole charge at zero
        for e, (u, v) in enumerate(edges):
            if z >> e & 1:
                syndrome ^= (1 << u) | (1 << v)
        if syndrome.bit_count() == 1:
            words[syndrome.bit_length() - 1].append(z)
    tests = constrained = nonlinear = 0
    for size in range(6):
        for S in combinations(range(len(edges)), size):
            parts = [{v} for v in range(8)]
            for e, (u, v) in enumerate(edges):
                if e in S:
                    continue
                left, right = parts[u], parts[v]
                for w in left | right:
                    parts[w] = left | right
            giant = max(parts, key=len)
            if len(giant) <= 4:
                continue
            cuts = {tuple(e for e in S if (edges[e][0] in p) ^ (edges[e][1] in p)):
                    int(0 in p) for p in parts if p != giant}
            mask = sum(1 << e for e in S)
            patterns = {sum(b << e for b, e in zip(a, S))
                        for a in product((0, 1), repeat=size)}
            valid = {z for z in patterns if all(
                sum(z >> e & 1 for e in c) % 2 == rhs for c, rhs in cuts.items())}
            for v in giant:
                assert valid == {z & mask for z in words[v]}
                tests += 1
            factors = [{e} for e in S]
            for c in cuts:
                own = set().union(*(f for f in factors if f.intersection(c)))
                factors = [f for f in factors if not f.intersection(c)] + [own]
            masks = [sum(1 << e for e in f) for f in factors]
            domains = [{v & m for v in valid} for m in masks]
            assert valid == {sum(a) for a in product(*domains)}
            projected = {z: sum(z & m if z & m in d else min(d)
                                for m, d in zip(masks, domains)) for z in patterns}
            assert all(projected[z] == z for z in valid)
            constrained += int(valid != patterns)
            if len(factors) < 2:
                continue
            # AND of bits in distinct factors. A retraction may introduce
            # further variables within those factors, never beyond them.
            i, j = min(factors[0]), min(factors[1])
            by_input = {}
            for z, p in projected.items():
                b = (p >> i) & (p >> j) & 1
                assert by_input.setdefault(z & (masks[0] | masks[1]), b) == b
                nonlinear += 1
    assert constrained and nonlinear
    print("sole-defect projections, constrained supports, AND cases:",
          tests, constrained, nonlinear)


def readers():
    """Check the orbit test and a failure of counting unrelated IP labels."""
    ternary = list(product(range(3), repeat=2))
    tested = largest = 0
    for mask in range(1 << len(ternary)):
        family = {v for i, v in enumerate(ternary) if mask >> i & 1}
        if all(x[0] == y[0] or x[1] == y[1] for x, y in combinations(family, 2)):
            tested += 1
            largest = max(largest, len(family))
            for z in ternary:
                assert sum(tuple((i + a) % 3 for i in z) in family
                           for a in range(3)) <= 1
    assert largest == 3
    # On edge i, read the private cell if its address is zero. Otherwise
    # prefer the common cell if available. Else use the zero vector.
    # Compare the two completely flat words zero and one.
    r = 8
    switched = many = 0
    for x in product(range(3), repeat=r + 1):
        read = [(a == 0, a != 0 and x[0] == 0) for a in x[1:]]
        if all(u ^ v for u, v in read):
            switched += 1
            many += sum(u for u, _ in read) >= 2
    assert switched == 3**r + 2 and many > 3**r // 2
    print("agreeing families, maximum, IP all switch, at least two private:",
          tested, largest, switched, many)


def traces():
    """Enumerate every prefix of valid paths in small binary trees.

    Each edge tests a seeded Boolean function on its own set of labels
    for a change between two arbitrary words. Dead choices are permitted.
    """
    rng = Random(62237)
    size = 5
    count = repeated = 0
    for _ in range(40):
        labels = [sorted(rng.sample(range(size), rng.randint(1, 3))) for _ in range(64)]
        tables = [[rng.randrange(2) for _ in range(1 << len(s))] for s in labels]

        def value(e, z):
            j = sum(((z >> i) & 1) << t for t, i in enumerate(labels[e]))
            return tables[e][j]

        prefixes = {}
        for x, y in combinations(range(1 << size), 2):
            q = 1
            if value(q, x) == value(q, y):
                continue
            seen, tape, route = set(), [], []
            while True:
                route.append(q)
                for i in labels[q]:
                    if i not in seen:
                        tape.append((q % 2, x >> i & 1, y >> i & 1))
                        seen.add(i)
                key = tuple(tape + [(0, 0, 0)] * (size - len(tape)))
                last = prefixes.get(key, [])
                a, b = sorted((last, route), key=len)
                assert a == b[:len(a)]
                repeated += bool(a)
                prefixes[key] = b.copy()
                count += 1
                if q >= 32:
                    break
                options = [i for i in (2*q, 2*q+1) if value(i, x) != value(i, y)]
                if len(options) != 1:
                    break
                q, = options
    assert repeated
    print("valid prefixes, coinciding tapes:", count, repeated)


if __name__ == "__main__":
    projections()
    readers()
    traces()
