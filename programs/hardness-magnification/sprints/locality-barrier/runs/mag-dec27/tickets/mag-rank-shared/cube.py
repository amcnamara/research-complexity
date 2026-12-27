"""Small combinatorial replays of the counting steps of blocks.md."""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, factorial

STAR = -1


def delta(support):
    """Coboundary over F_2, with each face given by a word in 0, 1, *."""
    out = set()
    for f in support:
        for i, val in enumerate(f):
            if val != STAR:
                out.symmetric_difference_update({f[:i]+(STAR,)+f[i+1:]})
    return out


def primitive(a):
    assert not delta(a)
    if not a:
        return set()
    assert next(iter(a)).count(STAR) > 0
    pieces = {i: {f[1:] for f in a if f[0] == i} for i in (0, 1, STAR)}
    left = int(len(pieces[0]) > len(pieces[1]))
    v = primitive(pieces[left])
    result = {(left,)+f for f in v} | {(1-left,)+f for f in v ^ pieces[STAR]}
    assert delta(result) == a and len(result) <= len(a)
    return result


def all_cocycles():
    total = 0
    for j in (1, 2, 3):
        faces = [f for f in product((0, 1, STAR), repeat=3) if f.count(STAR) == j]
        for k in range(len(faces)+1):
            for support in combinations(faces, k):
                if not delta(support):
                    primitive(set(support))
                    total += 1
    print(total, "closed cochains of positive degree on the 3-cube")


def triangulate(p, b, m):
    """For each original face, enumerate all its top-dimensional simplices."""
    data = []
    for f in product((0, 1, STAR), repeat=p):
        axes = [i for i in range(p) if f[i] == STAR]
        j = len(axes)
        if j > b:
            continue
        corners = list(product(*[(0, 1) if x == STAR else (x,) for x in f]))
        simplices = []
        for start in product(*[range(m) if x == STAR else (x*m,) for x in f]):
            for order in permutations(axes):
                points = [start]
                for i in order:
                    point = list(points[-1])
                    point[i] += 1
                    points.append(tuple(point))
                simplices.append(points)
        assert len(simplices) == factorial(j)*m**j
        data.append((j, f, corners, simplices))
    return data


def down(cochains):
    """Add cochains along all ways to remove one label."""
    out = defaultdict(set)
    for labels, support in cochains.items():
        for l in labels:
            out[labels-{l}] ^= support
    return out


def replay(p, b, m, data, coloring):
    # A fully labeled b-simplex violates the hypothesis. Skip those colorings.
    a = [defaultdict(set) for _ in range(b+1)]
    corners_seen = defaultdict(set)
    for j, face, corners, simplices in data:
        for points in simplices:
            labels = frozenset(coloring[v] for v in points)
            if len(labels) > b:
                return False
            for l in labels:
                corners_seen[l].update(corners)
            if len(labels) == j+1:
                a[j][labels].symmetric_difference_update({face})
    assert not a[b]
    d = {}
    for j in range(b-1, -1, -1):
        above, correction = down(a[j+1]), down(d)
        d = {}
        for labels in a[j].keys() | above.keys() | correction.keys():
            assert delta(a[j][labels]) == above[labels]
            z = a[j][labels] ^ correction[labels]
            assert not delta(z)
            d[labels] = primitive(z) if j else z
    corners = set(product((0, 1), repeat=p))
    total = set()
    for (label,), z in d.items():
        assert not z or z == corners
        total ^= z
        mass = sum(factorial(j)*len(s) for j in range(b)
                   for labels, s in a[j].items() if label in labels)
        bound = sum(factorial(j)**2 * m**j * comb(p, j) for j in range(b))
        assert len(z) <= mass <= len(corners_seen[label])*bound
    assert total == corners
    return True


def small_skeletons():
    data = triangulate(2, 2, 2)
    points = list(product(range(3), repeat=2))
    valid = sum(replay(2, 2, 2, data, dict(zip(points, colors)))
                for colors in product(range(3), repeat=9))
    assert 0 < valid < 3**9
    print(valid, "of", 3**9, "colorings obey the simplex condition on the square")
    for p, b, m in [(5, 3, 4), (6, 4, 2)]:
        data = triangulate(p, b, m)
        for choice in range(1 << p):
            def value(point):
                h = sum(m-x if (choice >> i) & 1 else x for i, x in enumerate(point))
                return h*(b-1)//b
            # In any refined cell the sum spans at most b, so <= b labels occur.
            coloring = {v: value(v) for v in product(range(m+1), repeat=p)}
            assert replay(p, b, m, data, coloring)
        print(1 << p, "reflected labelings on the", b, "skeleton in dimension", p)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are checked.")
    all_cocycles()
    small_skeletons()
