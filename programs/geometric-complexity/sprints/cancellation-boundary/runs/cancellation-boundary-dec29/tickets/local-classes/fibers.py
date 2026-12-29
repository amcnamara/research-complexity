"""Check the cover readings, projections, slack boxes and the shifted sections.

Only fixed small response sets are compared. There is no optimization oracle.
"""

from collections import Counter, defaultdict
from itertools import combinations, product

from contour import host, layout, physical, stress


def labeled(n):
    data, labels = host(n)
    plan = layout.layout(data, 9, 4)
    words = stress.check_grid(data, plan)
    return plan, words, labels


def populate(n, x, choice):
    """Choose the unique binary prefix and position assignment."""
    b = {}
    m = len(x)
    assert set(choice) == set(range(m, n))
    for i in range(n):
        b["s", i, 0] = total = 0
        for t, j in enumerate((j for j in range(n) if j != i), start=1):
            a = x[i] if i < m else int(choice[i] == j)
            b["a", i, j] = a
            total += a if i >= m else 0
            b["s", i, t] = total
        if i >= m:
            assert total == 1 and (choice[i] < m or choice[choice[i]] == i)
    return b


def trace(plan, words, labels, b):
    bits = {v: b[key] for key, v in labels.items()}
    assert len(b) == len(labels)
    marks = physical(plan, words, bits)
    assert {v: d for (v, w), d in marks.items() if w is None} == bits
    products = {}
    for (v, w), d in marks.items():
        if w is not None:
            assert bits[v]+bits[w]-d == 2*bits[v]*bits[w]
            products[v, w] = bits[v]*bits[w]
    # A signed score with repeated singles, auxiliary terms and large coefficients.
    weights = {p: ((j*73) % 137 - 68) * (2**80 if j % 11 == 0 else 1)
               for j, p in enumerate(marks)}
    twice = 2*sum(weights[v, None]*a for v, a in bits.items())
    doubled = {v: 2*weights[v, None] for v in bits}
    for (v, w), z in products.items():
        c = weights[v, w]
        twice += 2*c*z
        doubled[v] += c
        doubled[w] += c
    assert twice == (sum(doubled[v]*marks[v, None] for v in bits) -
                     sum(weights[k]*marks[k] for k in products))
    return tuple(marks.values())


def perfect(rows):
    if not rows:
        yield {}
    else:
        i, *rest = rows
        for j in rest:
            for c in perfect([k for k in rest if k != j]):
                yield c | {i: j, j: i}


def endpoints(n):
    chart = labeled(n)
    corr = {trace(*chart, populate(n, x, {})) for x in product(range(2), repeat=n)}
    pm = {trace(*chart, populate(n, (), c)) for c in perfect(list(range(n)))}
    assert len(corr) == 2**n and len(pm) == {4: 3, 6: 15}[n]
    assert pm.isdisjoint(corr)
    print("endpoints", n, len(corr), len(pm))


def point(m, x, choice, degree):
    """Sparse indicator set for a projected reading on the mixed face."""
    coord = {("bit", i) for i in range(m) if x[i]}
    for j, k in choice.items():
        if k >= m:
            assert choice[k] == j
            coord.add(("match", min(j, k), max(j, k)))
        else:
            coord.add(("exit", j, k))
            if 0 <= j-m-3*k < degree and x[k]:
                coord.add(("product", j, k))
    return frozenset(coord)


def projection_collision():
    # Keep all other rows fixed. Correlate or anticorrelate x0 with its third flag.
    m, j = 4, 6
    states = {}
    for x0, y in product(range(2), repeat=2):
        c = {u: 1 for u in range(m, 22)} | {j: 1-y}
        states[x0, y] = [point(m, (x0, 0, 0, 0), c, d) for d in (2, 3)]
    assert all(len({s[k] for s in states.values()}) == 4 for k in range(2))
    for k in range(2):
        diag = Counter(states[0, 0][k]) + Counter(states[1, 1][k])
        off = Counter(states[0, 1][k]) + Counter(states[1, 0][k])
        assert (diag == off) == (k == 0)


def incidences(m):
    # Cycle with opposite chords. Give every vertex at least one outgoing edge.
    arcs = [(u, (u+1) % m) for u in range(m)] + [(u, u+m//2) for u in range(m//2)]
    used = Counter()

    def port(u):
        used[u] += 1
        return m+3*u+used[u]-1
    edges = [(u, v, port(u), port(v)) for u, v in arcs]
    assert set(used.values()) == {3}
    return edges


def choices(m, edges, shift, flags):
    # Flag at first port, other port complementary.
    c = {}
    for e, ((u, v, p, q), y) in enumerate(zip(edges, flags, strict=True)):
        center = 4*m+(e+shift) % len(edges)
        if y:
            c.update({center: q, q: center, p: u})
        else:
            c.update({center: p, p: center, q: v})
    return c


def lost_face():
    # Two diagonals agree on P2. One is in the projected cubic face, and
    # the other uses a generator violating the first port bound at edge e.
    edges = incidences(4)
    i, j = 0, 6
    e = next(k for k, (_, _, p, q) in enumerate(edges) if j in (p, q))
    states = {}
    for x, y in product(range(2), repeat=2):
        flags = [int(u == i) for u, _, _, _ in edges]
        flags[e] = y if edges[e][0] == i else 1-y
        c = choices(4, edges, 0, flags)
        assert (c[j] == i) == bool(y)
        assert all(c[k] == i for k in (4, 5))
        states[x, y] = Counter(point(4, (x, 0, 0, 0), c, 2))
    assert states[0, 0]+states[1, 1] == states[0, 1]+states[1, 0]


def full_cubic():
    m = 4
    chart = labeled(22)
    edges = incidences(m)
    readings = set()
    projected = [set(), set()]
    by_bits = defaultdict(list)
    for flags in product(range(2), repeat=len(edges)):
        c = choices(m, edges, 0, flags)
        for x in product(range(2), repeat=m):
            if any(x[i] and c[j] != i for i in range(m)
                   for j in range(m+3*i, m+3*i+3)):
                continue
            readings.add(trace(*chart, populate(22, x, c)))
            for d in (2, 3):
                projected[d-2].add(point(m, x, c, d))
            by_bits[x].append(flags)
    assert len(readings) == len(projected[0]) == len(projected[1]) == 96
    assert len(by_bits) == 5
    for x, observed in by_bits.items():
        intervals = [range(x[u], 2-x[v]) for u, v, _, _ in edges]
        assert set(observed) == set(product(*intervals))
        assert len(observed) == 2**(6-3*sum(x))
        for coeff in product((-1, 0, 1), repeat=6):
            scores = [sum(a*b for a, b in zip(coeff, flags)) for flags in observed]
            top = max(scores)
            tied = {f for f, score in zip(observed, scores) if score == top}
            predicted = [r if c == 0 else [max(r) if c > 0 else min(r)]
                         for c, r in zip(coeff, intervals)]
            assert tied == set(product(*predicted))
    print("literal K4", len(readings), Counter(map(len, by_bits.values())), "signs", 3**6)


def delta(a, b):
    return Counter({j: 1 for j in a-b} | {j: -1 for j in b-a})


def sections(m):
    edges = incidences(m)
    total = len(edges)
    idle = (0,)*m
    all_x = [x for x in product(range(2), repeat=m)
             if all(x[u]+x[v] <= 1 for u, v, p, q in edges)]
    observed = set()
    for shift in range(total):
        def selected(x):
            c = choices(m, edges, shift, [x[u] for u, _, _, _ in edges])
            return point(m, x, c, 3)

        origin = selected(idle)
        basis = []
        for i in range(m):
            direction = delta(selected(tuple(int(i == j) for j in range(m))), origin)
            # Rebuild the generator using only local port and center information.
            expected = Counter({("bit", i): 1})
            for t in range(3):
                expected["product", m+3*i+t, i] = 1
            for e, (u, v, p, q) in enumerate(edges):
                if u != i:
                    continue
                center = 4*m+(e+shift) % total
                expected["match", p, center] -= 1
                expected["match", q, center] += 1
                expected["exit", p, i] += 1
                expected["exit", q, v] -= 1
            assert direction == expected
            private = {key for key in direction if key[0] == "match"}
            assert private and private.isdisjoint(observed)
            observed.update(private)
            basis.append(direction)
        for x in all_x:
            out = Counter(origin)
            for i in range(m):
                if x[i]:
                    out.update(basis[i])
            assert out == Counter(selected(x))
    assert len(observed) == 2*total**2
    print("sections", m, len(all_x), total, "private directions", m*total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    endpoints(4)
    endpoints(6)
    projection_collision()
    lost_face()
    full_cubic()
    for size in (4, 8, 12):
        sections(size)
