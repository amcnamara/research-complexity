"""Check actual triangle incidences and the two exposed score comparisons."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, count, product
from math import comb


def mask(n):
    size = 4 * ((n * (n - 3) + 3) // 4)
    group = []
    first = {}
    copies = []
    for i in range(n):
        copies.append(len(group))
        for j in range(n):
            if (i - j) % n not in (0, 1, n - 1):
                first[i, j] = len(group)
                group.append(i)
        if i == 0:
            group.extend([i] * (size - n * (n - 3)))
    assert len(group) == size

    # Ports are (label, index). A reader, if any, is the second endpoint.
    links = [((a, 3), ((a + 1) % size, 2)) for a in range(size)]
    links += [((first[i, j], 1), (first[j, i], 1)) for i, j in first if i < j]
    if size > n * (n - 3):
        links.append(((n - 3, 1), (n - 2, 1)))
    ports = list(product(range(size), (1, 2, 3)))
    assert Counter(p for edge in links for p in edge) == Counter(ports)
    readers = {q: (group[p[0]], group[q[0]]) for p, q in links
               if group[p[0]] != group[q[0]]}
    assert all(p[1] != 3 for p in readers)
    assert Counter(tuple(sorted(pair)) for pair in readers.values()) == Counter(
        combinations(range(n), 2))
    return group, copies, ports, links, readers


def geometric_check(n):
    """Build two abstract simplicial pieces with marked and shared rings."""
    group, _, ports, links, _ = mask(n)
    size = len(group)
    vertices = count()
    triangles = {}
    sheets = defaultdict(list)
    seam, mark, hub = set(), set(), set()
    occurrences = defaultdict(list)

    def vertex():
        return next(vertices)

    def ring(kind):
        face = tuple(vertex() for _ in range(3))
        kind.update(combinations(face, 2))
        return face

    def triangle(owner, a, b, c):
        key = tuple(sorted((a, b, c)))
        assert len(set(key)) == 3 and key not in triangles
        triangles[key] = owner
        sheets[owner].append(key)

    def tube(owner, a, b):
        for j in range(3):
            k = (j + 1) % 3
            triangle(owner, a[j], a[k], b[k])
            triangle(owner, a[j], b[j], b[k])

    def pants(owner, holes):
        axes = [(vertex(), vertex()) for _ in range(3)]
        for j, f in enumerate(product(*axes)):
            if j < 3:
                tube(owner, f, holes[j])
            else:
                triangle(owner, *f)

    edges = [(("x", p[0]), ("y", p)) for p in ports]
    edges += [(("e", k), ("y", p)) for k, link in enumerate(links) for p in link]
    for k, edge in enumerate(edges):
        center = ring(hub)
        for j, v in enumerate(edge):
            entry = ring(seam)
            occurrences[v].append(entry)
            pants(("right", k, j), [entry, ring(mark), center])
        tube(("right", k, 2), center, ring(mark))
    for v, rings in occurrences.items():
        owner = ("left", v)
        if len(rings) == 3:
            pants(owner, rings)
        else:
            assert len(rings) == 2
            tube(owner, *rings)
    for k in range(3 * size // 2):
        center = vertex()
        for a, b in combinations(ring(mark), 2):
            triangle(("left", "spare", k), center, a, b)

    incidence = defaultdict(list)
    for face in triangles:
        for edge in combinations(face, 2):
            incidence[edge].append(face)
    assert mark | hub | seam <= incidence.keys()
    assert len(mark) == 3 * 39 * size // 2
    assert len(seam) == 3 * 12 * size
    assert len(hub) == 3 * 6 * size
    neighbors = defaultdict(set)
    for edge, faces in incidence.items():
        owners = {triangles[t] for t in faces}
        if edge in mark:
            assert len(faces) == 1
        elif edge in hub:
            assert len(faces) == len(owners) == 3
            assert len({v[1] for v in owners}) == 1
        elif edge in seam:
            assert len(faces) == 2 and {v[0] for v in owners} == {"left", "right"}
        else:
            assert len(faces) == 2 and len(owners) == 1
            a, b = faces
            neighbors[a].add(b)
            neighbors[b].add(a)
    # A binary zero boundary on the private interior equates the whole sheet.
    for faces in sheets.values():
        seen, todo = set(), [faces[0]]
        while todo:
            f = todo.pop()
            if f not in seen:
                seen.add(f)
                todo.extend(neighbors[f])
        assert seen == set(faces)
    assert len(triangles) == 733 * size // 2
    return len(triangles)


def price_check(n):
    group, copies, ports, links, readers = mask(n)
    size, pairs = len(group), comb(n, 2)
    s = 9 * size // 2
    big = pairs + 2

    def score(x, e, y, z):
        U = sum(z[b, 3] for b in range(size))
        primary = 2 * sum(e) + sum(y.values()) + 3 * size // 2 + 2 * U
        primary -= sum(x[p[0]] + y[p] for p in ports if p not in readers)
        primary += 2 * sum(z[p] for p in ports if p[1] != 3 and p not in readers)
        reader = sum(x[p[0]] + y[p] - 2 * z[p] for p in readers)
        return primary, big * primary + reader + x[copies[0]]

    # Flexibility in the actual primary face. Test only its prescribed generators.
    totals = Counter()
    for choices in product(range(2), repeat=n):
        x = [choices[i] for i in group]
        y = {p: x[a[0]] for a, b in links for p in (a, b)}
        e = [1 - y[a] for a, _ in links]
        z = {p: x[p[0]] * y[p] for p in ports}
        primary, full = score(x, e, y, z)
        assert primary == s
        cut = sum(choices) * (n - sum(choices))
        assert full == big * s + cut + choices[0]
        totals[full] += 1
    expected = big * s + n * n // 4 + 1
    assert max(totals) == expected
    assert totals[expected] == sum(comb(n-1, k-1) for k in {n//2, (n+1)//2})

    # Half section. Each edge uses a genuine nonnegative 2x2 table.
    half = Fraction(1, 2)
    z = {p: 0 if p in readers else half for p in ports}
    for joint in [*z.values(), 0]:
        table = (joint, half - joint, half - joint, joint)
        assert sum(table) == 1 and min(table) >= 0
    primary, relaxed = score([half] * size, [half] * len(links),
                             dict.fromkeys(ports, half), z)
    assert primary == s and relaxed == big * s + pairs + half
    early = score([1] * size, [1] * len(links),
                  dict.fromkeys(ports, 1), dict.fromkeys(ports, 1))
    assert early[0] == s + 3 * size and early[1] > relaxed > expected

    # Exact early optimum. Independently tabulate the three projected
    # states at each unshared port and the four states at port two.
    count1 = n * (n - 3) // 2
    rb = sum((b, 1) in readers and (b, 2) not in readers for b in range(size))
    assert rb == count1 - n + 2
    assert (copies[0], 1) not in readers
    value = big * s   # all links and all spares
    multiplicity = 1
    for b in range(size):
        table = {}
        for local in product(range(2), repeat=6):
            a, x2, c, y1, y2, y3 = local
            record = (x2, y1, y2, y3, a*y1, x2*y2, c*y3)
            row = big * sum(record[1:4])
            for t in (1, 2, 3):
                loss = x2 + record[t] - 2*record[t+3]
                row += loss if (b, t) in readers else -big * loss
            table[record] = row + (x2 if b == copies[0] else 0)
        best = max(table.values())
        wins = {key for key, reward in table.items() if reward == best}
        bit = int((b, 1) in readers and (b, 2) not in readers)
        options = [1] if bit or (b, 2) in readers else [0, 1]
        assert wins == {(bit, 1, y, 1, int((b, 1) not in readers), bit*y, 1)
                        for y in options}
        value += best
        multiplicity *= len(wins)
    assert value == big * (s + 4*size - count1 + n) + pairs + rb
    assert multiplicity == 2**(size - n - rb)
    return size, expected, totals[expected], str(relaxed), value, multiplicity


def raw_check():
    # Compare the true 64 local states before rows to the three independent menus.
    records = Counter()
    for a, b, c, y1, y2, y3 in product(range(2), repeat=6):
        records[(y1, a*y1), (b, y2, b*y2), (y3, c*y3)] += 1
    triangle = [(0, 0), (1, 0), (1, 1)]
    simplex = [(x, y, x*y) for x, y in product(range(2), repeat=2)]
    assert set(records) == set(product(triangle, simplex, triangle))
    assert all(k == 2**(2 - p[0][0] - p[2][0]) for p, k in records.items())
    # All ties on two third ports after the sum, including zero scores.
    for a, b, c in product(range(-2, 3), repeat=3):
        true = Counter((y, z, u+v) for (y, u), (z, v) in product(triangle, repeat=2))
        value = max(a*y + b*z + c*t for y, z, t in true)
        assert value == max(0, a+max(0, c)) + max(0, b+max(0, c))
        actual = {r for r in true if sum(i*j for i, j in zip((a, b, c), r)) == value}
        assert actual == {(y, z, t) for y, z in product(range(2), repeat=2)
                           if a*y+b*z+max(0,c)*(y+z) == value
                           for t in range(y+z+1) if c*t == max(0,c)*(y+z)}
        assert all(w == comb(y+z, t) for (y, z, t), w in true.items())
    return len(records)


if __name__ == "__main__":
    print("raw joint records", raw_check())
    for k in range(4, 10):
        print(k, "triangles", geometric_check(k), "prices", price_check(k))
