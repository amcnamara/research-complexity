"""Print a sparse exposed face and coordinate projection. No optimization routine."""
from collections import Counter
from itertools import combinations, product
from random import Random


def pair(j, k):
    return "e", min(j, k), max(j, k)


def orientation(i, j, n):
    # Return reader and source. Antipodal ties go to the smaller reader.
    return (i, j) if 2*(j-i) <= n else (j, i)


def face(n, rows=None):
    """Zero-based labels, one-based ports. rows[3*i+t-1] names port t of i."""
    if n < 1:
        raise ValueError("positive n required")
    length = max(1, n-3)
    size = n*length
    m = 4*((size+3)//4)
    s = 9*m//2
    if rows is None:
        rows = list(range(3*m))
    if len(rows) != 3*m or len(set(rows)) != 3*m or not set(rows) <= set(range(s)):
        raise ValueError("port labels must be distinct rows")
    active = size if n >= 4 else 0
    ports = {(i, t): rows[3*i+t-1] for i in range(m) for t in (1, 2, 3)}
    normal = Counter()
    projection = [("x", i*length) for i in range(n)]
    # A link is (two ports, input controlling both exits, reader or None).
    links = []
    available = [set() for _ in range(n)]
    for i in range(n):
        start = i*length
        for a in range(start, start+length-1):
            links.append(((a, 2), (a+1, 1), i, None))
        available[i].update([(start, 1), (start+length-1, 2)])
        if active:
            available[i].update((a, 3) for a in range(start, start+length))

    def take(i, preferred):
        # Each input's list is pre-sorted. Prefer port three for readers.
        pool = triples[i] if preferred else ends[i]
        if not pool:
            pool = ends[i] if preferred else triples[i]
        return pool.pop()

    triples = [sorted(v for v in pool if v[1] == 3) for pool in available]
    ends = [sorted(v for v in pool if v[1] != 3) for pool in available]
    for i, j in combinations(range(n), 2):
        reader, source = orientation(i, j, n)
        a, b = take(reader, True), take(source, False)
        links.append((a, b, source, reader))
        projection.append(("z", *a))

    # Start with a reward of 2 per allowed pair and 1 per allowed exit.
    # Subtract disagreement on every bound port and every padding bit.
    exits = {j: 0 for j in range(s)}
    seen = set()
    for a, b, _, reader in links:
        normal[pair(ports[a], ports[b])] += 2
        for v in (a, b):
            j = ports[v]
            assert j not in seen
            seen.add(j)
            exits[j] = v[0]
            if v == b or reader is None:
                normal["x", v[0]] -= 1
                normal["y", j, v[0]] -= 1
                normal["z", *v] += 2
    for j, i in exits.items():
        normal["y", j, i] += 1
    for i in range(size, m):
        normal["x", i] -= 1
    return dict(n=n, length=length, size=size, m=m, s=s, active=active,
                ports=ports, links=links, exits=exits, projection=projection,
                normal={key: w for key, w in normal.items() if w}, value=s)


def coordinates(f):
    m, s = f["m"], f["s"]
    yield from (("x", i) for i in range(m))
    yield from (("e", j, k) for j, k in combinations(range(s), 2))
    yield from (("y", j, i) for j in range(s) for i in range(m))
    yield from (("z", i, t) for i in range(m) for t in (1, 2, 3)
                if t < 3 or i < f["active"])


def extend(f, bits):
    """Incidence record on the face, stored by its ones."""
    ones = {("x", i) for i in range(f["size"]) if bits[i//f["length"]]}
    free = set(range(f["s"]))
    for a, b, source, _ in f["links"]:
        if not bits[source]:
            j, k = f["ports"][a], f["ports"][b]
            ones.add(pair(j, k))
            free.remove(j)
            free.remove(k)
    ones.update(("y", j, f["exits"][j]) for j in free)
    for (i, t), j in f["ports"].items():
        if t < 3 or i < f["active"]:
            if ("x", i) in ones and ("y", j, i) in ones:
                ones.add(("z", i, t))
    return ones


def small_generators(f):
    """Independent reverse check after forbidden pairs and exits are removed."""
    fixed = {("y", j, i) for j, i in f["exits"].items()}
    for a, b, _, _ in f["links"]:
        for v in (a, b):
            fixed.remove(("y", f["ports"][v], v[0]))
    count = 0
    for x in product((0, 1), repeat=f["m"]):
        for flags in product((0, 1), repeat=len(f["links"])):
            ones = fixed | {("x", i) for i, xi in enumerate(x) if xi}
            for (a, b, _, _), flag in zip(f["links"], flags):
                if flag:
                    ones.update(("y", f["ports"][v], v[0]) for v in (a, b))
                else:
                    ones.add(pair(f["ports"][a], f["ports"][b]))
            for (i, t), j in f["ports"].items():
                if (t < 3 or i < f["active"]) and x[i] and ("y", j, i) in ones:
                    ones.add(("z", i, t))
            value = sum(f["normal"].get(k, 0) for k in ones)
            assert value <= f["value"]
            if value == f["value"]:
                count += 1
                bits = tuple(int(k in ones) for k in f["projection"][:f["n"]])
                assert extend(f, bits) == ones
    assert count == 2**f["n"]


def checks():
    for n in range(1, 101):
        base = face(n)
        m, s = base["m"], base["s"]
        f = face(n, Random(257*n).sample(range(s), 3*m))
        normal, proj = f["normal"], f["projection"]
        assert max(map(abs, normal.values())) <= 3
        assert len(proj) == len(set(proj)) == n*(n+1)//2
        read = {k for k in proj if k[0] == "z" and k[2] == 3}
        bound = {k for k in normal if k[0] == "z" and k[2] == 3}
        assert not (read & bound)
        assert len(read) == min(f["active"], n*(n-1)//2)
        assert len(bound) + len(read) == f["active"]
        if n > 9:
            continue
        universe = set(coordinates(f))
        assert len(universe) == 3*m + s*(s-1)//2 + s*m + f["active"]
        assert set(normal) | set(proj) <= universe
        if n <= 4:
            small_generators(f)
        # Recover the entire affine inverse from Hamming weights 0, 1 and 2.
        zero = extend(f, [0]*n)
        singles = [Counter(extend(f, [i == j for j in range(n)])) for i in range(n)]
        for v in singles:
            v.subtract(zero)
        pairs = {}
        for i, j in combinations(range(n), 2):
            v = Counter(extend(f, [k in (i, j) for k in range(n)]))
            v.subtract(zero)
            v.subtract(singles[i])
            v.subtract(singles[j])
            pairs[i, j] = v
        for bits in product((0, 1), repeat=n):
            ones = extend(f, bits)
            assert ones <= universe
            assert sum(normal.get(k, 0) for k in ones) == s
            assert tuple(int(k in ones) for k in proj) == bits + tuple(
                bits[i]*bits[j] for i, j in pairs)
            predicted = Counter(zero)
            for i, v in enumerate(singles):
                if bits[i]:
                    predicted.update(v)
            for (i, j), v in pairs.items():
                if bits[i] and bits[j]:
                    predicted.update(v)
            assert predicted == Counter(ones)
        print(n, "inputs,", m, "labels,", len(bound), "exposing and", len(read),
              "reading thirds,", len(universe), "coordinates")
    print("Counts and disjointness passed through n = 100")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    checks()
