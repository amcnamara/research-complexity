"""Independent ordered-underpass count for a six-plat on five sheets."""

from itertools import permutations, product

P = list(permutations(range(5)))
index = {p: i for i, p in enumerate(P)}
one = index[tuple(range(5))]
mul = [[index[tuple(p[j] for j in r)] for r in P] for p in P]
inv = [row.index(one) for row in mul]
D = [i for i, p in enumerate(P)
     if mul[i][i] == one and sum(j != x for j, x in enumerate(p)) == 4]


def travel(letters, size):
    """Record overstrand and understrand by their initial names, then trace caps."""
    names = list(range(size))
    passes = []
    for k in letters:
        i = abs(k) - 1
        left, right = names[i:i + 2]
        passes.append((left, right) if k > 0 else (right, left))
        names[i], names[i + 1] = right, left
    itinerary = []
    current = 0
    while current not in itinerary:
        other = names[names.index(current) ^ 1]
        itinerary.extend((current, other))
        current = other ^ 1
    return passes, names, itinerary


def power(letter, n):
    return [letter if n >= 0 else -letter] * abs(n)


def raised(g, n):
    answer = one
    for _ in range(abs(n)):
        answer = mul[answer][g]
    return answer if n >= 0 else inv[answer]


def caps(seeds, a, b, c):
    x, y, z = seeds
    left = raised(mul[x][y], a)
    right = raised(mul[y][z], b)
    last = raised(mul[mul[x][left]][mul[z][right]], c)
    return left == right and mul[left][last] == one


def positions(k):
    """One-line notation, with sheets numbered from 1."""
    return ''.join(str(j + 1) for j in P[k])


def count(a, b, c):
    word = power(2, a) + power(4, b) + [4, 3, 5, 4] + power(2, c)
    crossings, bottom, walk = travel(word, 6)
    assert bottom == [0, 2, 3, 5, 1, 4] and walk == [0, 2, 3, 5, 4, 1]
    closed = set()
    filled = set()
    for seeds in product(D, repeat=3):
        arcs = [g for g in seeds for _ in range(2)]
        trace = [one] * 6
        # All labels are involutions. Inversion at signed crossings has no effect.
        for under, over in crossings:
            g, h = arcs[under], arcs[over]
            trace[under] = mul[trace[under]][h]
            arcs[under] = mul[mul[h][g]][h]
        ok = all(arcs[i] == arcs[j] for i, j in zip(bottom[::2], bottom[1::2]))
        assert ok == caps(seeds, a, b, c)
        if not ok:
            continue
        closed.add(seeds)
        x = seeds[0]
        longitude = x if len(word) % 2 else one
        for u, v in zip(walk[::2], walk[1::2]):
            longitude = mul[longitude][trace[u]]
            longitude = mul[longitude][inv[trace[v]]]
        assert mul[longitude][x] == mul[x][longitude]
        relation = x
        for _ in range(15):
            relation = mul[relation][longitude]
        if relation == one:
            filled.add(seeds)
        if seeds == sample and c in (2, 32):
            print("Paths by initial name", *map(positions, trace),
                  "longitude", positions(longitude))
    # For these eight inputs compare the entire filled subset with a single orbit.
    assert filled == (orbit if a % 3 == b % 5 == 0 and c % 4 == 2 else set())
    print((a, b, c), "closed triples", len(closed), "total filled", 1 + len(filled))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError('Run without -O to check assertions')
    assert len(D) == 15
    sample = tuple(index[p] for p in ((1, 0, 3, 2, 4),
                                      (1, 0, 4, 3, 2),
                                      (2, 3, 0, 1, 4)))
    orbit = {tuple(mul[mul[t][g]][inv[t]] for g in sample) for t in range(len(P))}
    assert len(orbit) == 120
    for slots in [(3, 5, 2), (23, 5, 2), (3, 17, 2), (3, 5, 32),
                  (3, 5, 0), (3, 5, 30), (-57, 65, -58), (-57, -55, -60)]:
        count(*slots)
