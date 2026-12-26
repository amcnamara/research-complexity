"""Independent finite tests for the two matching claims. Run with python3 -B."""
from functools import cache
from itertools import product, permutations


def scores(weights):
    return tuple(sum(w for i, w in enumerate(weights) if x >> i & 1)
                 for x in range(1 << len(weights)))


@cache
def upper(weights, truth, a, d):
    """Use the top slice and a strict vote on children forcing a *zero*."""
    r, weight, W = len(weights), scores(weights), sum(weights)
    assert 0 <= a <= a + d <= W
    cube = range(1 << r)
    assert all((q >= a or not truth[x]) and (q <= a + d or truth[x])
               for x, q in enumerate(weight))
    # Inactive coordinates have no occurrences and may be omitted.
    mask = sum(1 << i for i, w in enumerate(weights) if w)
    images = [((q << r) - (x & mask), (q << r) + (x & mask))
              for x, q in enumerate(weight)]
    accepts = [images[x] for x in cube if weight[x] > a + d or
               (weight[x] == a + d and truth[x])]
    out = [any(u <= s and v <= t for u, v in accepts) for s, t in images]
    nodes = 1
    if d:
        vote = [0] * len(cube)
        for i, w in enumerate(weights):
            if not w:
                continue
            smaller = list(weights)
            smaller[i] -= 1
            q0 = scores(smaller)
            child = tuple(q0[x] > a + d - 1 or
                          (q0[x] >= a and truth[x & ~(1 << i)]) for x in cube)
            reply, cost = upper(tuple(smaller), child, a, d - 1)
            nodes += cost  # pay even when the test cache hit
            for x in cube:
                vote[x] += w * reply[x]
        out = [out[x] or vote[x] > W - a - d for x in cube]
    assert tuple(out) == truth and nodes <= (1 + r) ** d
    return tuple(out), nodes


def check_gate_lists():
    tested = clipped = repeated = 0
    # All increasing functions of up to four ordered positions, then
    # identify those positions with three source wires or constants.
    for n in range(5):
        domain = range(1 << n)
        functions = []
        for t in product((False, True), repeat=len(domain)):
            if any(t[x] and not t[x | (1 << i)] for x in domain for i in range(n)):
                continue
            intervals = [(a, d) for d in range(5) for a in range(-2, n + 2)
                         if all((not t[x] or a <= x.bit_count()) and
                                (t[x] or x.bit_count() <= a + d) for x in domain)]
            functions.append((t, intervals))
        assert len(functions) == (2, 3, 6, 20, 168)[n]
        for wires in product(range(5), repeat=n):
            weights = tuple(wires.count(i) for i in range(3))
            bias = wires.count(4)
            # Source 3 is false, source 4 is true.
            expand = [sum(1 << j for j, i in enumerate(wires)
                          if (x | 16) >> i & 1) for x in range(8)]
            for t, intervals in functions:
                truth = tuple(t[y] for y in expand)
                for a, d in intervals:
                    tested += 1
                    lo, hi = a - bias, a + d - bias
                    clipped += int(lo < 0)
                    repeated += int(max(weights) > 1)
                    if lo > sum(weights):
                        assert not any(truth)
                    elif hi < 0:
                        assert all(truth)
                    else:
                        start = max(lo, 0)
                        upper(weights, truth, start, min(hi, sum(weights)) - start)
    big = 1 << 1024
    t = tuple(bool((x & 1) or ((x & 2) and (x & 4))) for x in range(16))
    upper((big, big, 2, 1), t, big, 3)
    return tested, clipped, repeated, upper.cache_info().currsize


def has_cover(rows):
    """Tiny enumeration of disjoint partners, with isolated padding."""
    @cache
    def exists(i, used):
        return i == len(rows) or any(not (used >> v & 1) and
                                     exists(i + 1, used | (1 << v))
                                     for v in rows[i])
    ok = exists(0, 0)
    exists.cache_clear()
    return ok


def check_paths():
    cases = duplicates = 0
    for n in range(1, 4):
        for colors in range(1, 4):
            for family in product(permutations(range(n)), repeat=colors):
                old = sorted({(u, p[u]) for p in family for u in range(n)})
                ports = colors * n
                size = (2 * colors - 1) * n
                # External entries in either direction receive the same
                # variable whenever two colors realize the same pair.
                rows = [[] for _ in range(size + 1)]
                rows[size].append((size, None))
                for c, p in enumerate(family):
                    for u, v in enumerate(p):
                        rows[c*n + u].append((c*n + v, old.index((u, v))))
                        if c + 1 < colors:
                            link = ports + c*n + u
                            for j in [c*n + u, (c+1)*n + u]:
                                rows[j].append((link, None))
                                rows[link].append((j, None))
                edges = [(u, v) for u, row in enumerate(rows) for v, _ in row]
                assert len(set(edges)) == len(edges)
                assert all(len(row) <= 3 for row in rows)
                assert all(sum(v == j for _, v in edges) <= 3 for j in range(size+1))
                slots = [row + [None] * (3 - len(row)) for row in rows]
                for x in range(1 << len(old)):
                    original = [[v for i, (w, v) in enumerate(old)
                                 if w == u and x >> i & 1] for u in range(n)]
                    expected = any(all(v in original[u] for u, v in enumerate(p))
                                   for p in permutations(range(n)))
                    for filler in [0, 1]:
                        active = []
                        for row in slots:
                            flags = [filler if e is None else
                                     (e[1] is None or (x >> e[1] & 1)) for e in row]
                            active.append([e[0] for e, bit in zip(row, flags)
                                           if bit and e is not None])
                        assert has_cover(active) == expected
                        duplicates += int(len(old) < ports)
                        cases += 1
    return cases, duplicates


if __name__ == "__main__":
    print("gate tests, negative starts, repeated wires, distinct subproblems",
          check_gate_lists())
    print("split graph tests, including tests with duplicate edge colors",
          check_paths())
