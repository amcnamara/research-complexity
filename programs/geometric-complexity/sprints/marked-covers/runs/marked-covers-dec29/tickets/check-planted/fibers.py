"""Count fixed-meridian extensions from closed braids by direct underpasses."""

from collections import Counter
from itertools import permutations, product

P = list(permutations(range(5)))
ids = {p: i for i, p in enumerate(P)}
unit = ids[tuple(range(5))]
mul = [[ids[tuple(g[x] for x in h)] for h in P] for g in P]
inv = [r.index(unit) for r in mul]
m = ids[(1, 0, 3, 2, 4)]
D = [i for i in range(len(P))
     if mul[i][i] == unit and sum(x == y for x, y in enumerate(P[i])) == 1]
Z = [i for i in range(len(P)) if mul[i][m] == mul[m][i]]


def torus(n, power):
    """Trace the ordinary downward closure of (R_1 ... R_{n - 1})^power."""
    for tail in product(D, repeat=n - 1):
        seed = (m, *tail)
        # Signed crossing factors agree for involutions, but the underpass changes.
        row = list(seed)
        names = list(range(n))
        parts = [unit] * n
        for _ in range(abs(power)):
            for j in (range(n - 1) if power > 0 else reversed(range(n - 1))):
                u = j + int(power < 0)
                v = 2 * j + 1 - u
                x, y = row[u], row[v]
                parts[names[u]] = mul[parts[names[u]]][y]
                row[u] = mul[mul[y][x]][y]
                row[u], row[v] = row[v], row[u]
                names[u], names[v] = names[v], names[u]
        if tuple(row) != seed:
            continue
        strand = 0
        longitude = m if power * (n - 1) % 2 else unit
        for i in range(n):
            longitude = mul[longitude][parts[strand]]
            strand = names.index(strand)
            assert (strand == 0) == (i == n - 1)
        yield seed, longitude


def generated(seed):
    found = {unit}
    queue = [unit]
    for g in queue:
        for s in seed:
            u = mul[g][s]
            if u not in found:
                found.add(u)
                queue.append(u)
    return found


def conjugate(t, seed):
    return tuple(mul[mul[t][s]][inv[t]] for s in seed)


def orbit(seed):
    return min(conjugate(t, seed) for t in Z)


def filled(L, R):
    w = mul[L][R]
    f = m
    for _ in range(15):
        f = mul[f][w]
    return f == unit


def table(n, p, cap):
    restrictions = list(torus(n, p))
    extensions = set()
    for seed, longitude in restrictions:
        assert longitude in (unit, m)
        choices = [v for v, r in cap if filled(r, longitude)]
        assert len(choices) == (8 if longitude == unit else 1)
        for v in choices:
            assert len(generated(seed + v)) == 60
            extensions.add((seed, v))
    classes = {min((conjugate(t, x), conjugate(t, y)) for t in Z)
               for x, y in extensions}
    counts = Counter(orbit(u) for u, v in classes)
    # Independent prediction from the orbit partition of the restriction.
    for u, longitude in restrictions:
        size = len({P[g][4] for g in generated(u)})
        constant = len(set(u)) == 1
        predicted = 1 if constant or longitude != unit else (8 if size == 5 else 4)
        assert counts[orbit(u)] == predicted
        stabilizer = [g for g in Z if conjugate(g, u) == u]
        assert len(stabilizer) * predicted == (1 if longitude == m else 8)
    answer = sum(counts.values())
    print((n, p), "fixed-meridian extensions", len(extensions),
          "classes per restriction orbit", sorted(counts.values()), "total", answer)
    return answer


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert len(D) == 15 and len(Z) == 8
    cap = list(torus(3, 5))
    assert Counter((len(generated(u)), lon) for u, lon in cap) == {
        (2, unit): 1, (60, m): 8}
    active = {seed for seed, lon in cap if lon == m}
    explicit = (m, ids[(0, 2, 1, 4, 3)], ids[(4, 1, 3, 2, 0)])
    assert {conjugate(t, explicit) for t in Z} == active
    for n, p, expected in [(1, 1, 1), (2, 3, 5), (2, 5, 9), (3, 5, 2),
                           (2, 15, 13), (3, -5, 2)]:
        assert table(n, p, cap) == expected
