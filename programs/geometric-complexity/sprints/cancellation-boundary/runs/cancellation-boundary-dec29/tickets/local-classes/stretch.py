"""Fixed finite tests of the path sections and cheap common additions.

All cases use the existing center and port rows. Only short local paths
and fixed small complete matchings are enumerated.
"""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial

from fibers import delta, incidences, perfect, point


def path(p, q, centers, spare, sigma):
    slots = [p]
    for t, j in enumerate(sigma):
        slots.append(centers[j])
        if t < len(spare):
            slots.append(spare[t])
    slots.append(q)
    assert len(set(slots)) == len(slots)
    return slots


def coverings(slots):
    """Require every internal row covered and leave the two ends free."""
    out = {}
    for used in product((0, 1), repeat=len(slots)-1):
        if all(a+b == 1 for a, b in zip(used, used[1:])):
            ends = used[0], used[-1]
            assert ends not in out
            out[ends] = used
    return out


def pools(m, e, h, shifts):
    return [4*m+j*h+(e+a) % h for j, a in enumerate(shifts)]


def layouts(k, h, shift):
    for sigma in permutations(range(k)):
        for shifts in product(range(h if shift else 1), repeat=k):
            yield sigma, shifts


def oriented(s, k, sigma, shifts):
    """Return the section for the cubic cycle with opposite chords."""
    m = s*k
    graph = incidences(s)
    blocks = []
    for e, (u, v, p, q) in enumerate(graph):
        centers = pools(m, e, len(graph), shifts)
        extra = m+3*s+e*(k-1)
        slots = path(p-s+m, q-s+m, centers, range(extra, extra+k-1), sigma)
        blocks.append((u, v, slots))
    vertices = [j for _, _, slots in blocks for j in slots]
    assert len(set(vertices)) == len(vertices)
    assert min(vertices) >= m and max(vertices) < 11*m//2
    assert all((v < 4*m) == (i % 2 == 0)
               for _, _, slots in blocks for i, v in enumerate(slots))

    def section(x):
        choice = {row: 0 for row in range(m, 11*m//2)}
        for u, v, slots in blocks:
            assert x[u]+x[v] <= 1
            # y = x[u]. Use edges numbered 0,2,... when the first port pairs.
            choice[slots[0] if x[u] else slots[-1]] = u if x[u] else v
            for a, b in zip(slots[x[u]::2], slots[1+x[u]::2]):
                choice[a], choice[b] = b, a
        for a, b in choice.items():
            if b >= m:
                assert choice[b] == a and (a < 4*m) != (b < 4*m)
        out = point(m, x+(0,)*(m-s), choice, 3)
        for i in range(s):
            for t in range(3):
                assert (("product", m+3*i+t, i) in out) == bool(x[i])
        return out

    base = section((0,)*s)
    dirs = []
    for i in range(s):
        xi = tuple(int(j == i) for j in range(s))
        d = delta(section(xi), base)
        # These two points are in the bipartite control with only i allowed.
        assert ("bit", i) not in base and d["bit", i] == 1
        dirs.append(d)

    # Test every small bit fixing and every remaining free singleton.
    stable = [x for x in product((0, 1), repeat=s)
              if all(x[u]+x[v] <= 1 for u, v, _, _ in graph)]
    for x in stable:
        expansion = Counter(base)
        for i in range(s):
            if x[i]:
                expansion.update(dirs[i])
        assert expansion == Counter(section(x))
    for pins in product((-1, 0, 1), repeat=s):
        face = [x for x in stable if all(t == -1 or t == a for t, a in zip(pins, x))]
        if not face:
            continue
        floor = tuple(int(t == 1) for t in pins)
        assert floor in face
        for i in range(s):
            if pins[i] == -1 and any(x[i] for x in face):
                raised = tuple(int(j == i or b) for j, b in enumerate(floor))
                assert raised in face
                assert delta(section(raised), section(floor)) == dirs[i]
    return dirs


def cubic(s, k, shift=False):
    seen = {}
    for key in layouts(k, 3*s//2, shift):
        dirs = oriented(s, k, *key)
        for coeffs in product((-1, 0, 1), repeat=s):
            if not any(coeffs):
                continue
            support = frozenset(coord for a, d in zip(coeffs, dirs) if a
                                for coord in d if coord[0] == "match")
            assert support and seen.setdefault(support, key) == key
    count = factorial(k)*((3*s//2)**k if shift else 1)
    assert len(seen) == count*(2**s-1)
    print("cubic", s, k, "placements", count, "supports", len(seen))


def matching(ell, k, shift=False):
    # Same bipartition after deleting the forced final edges of a fixed matching.
    edges = list(combinations(range(ell), 2))
    m = 4*((ell+k*len(edges)+3)//4)
    menu = list(perfect(list(range(ell))))
    seen = {}
    for key in layouts(k, len(edges), shift):
        sigma, shifts = key
        blocks = []
        for e, (a, b) in enumerate(edges):
            bottom = m+ell+e*k
            centers = pools(m, e, len(edges), shifts)
            slots = path(m+a, m+b, centers, range(bottom, bottom+k), sigma)
            blocks.append((a, b, slots))
        points = []
        for pairs in menu:
            choice = {j: 0 for j in range(m, 11*m//2)}
            forced = set()
            for a, b, slots in blocks:
                off = int(pairs[a] != b)
                if not off:
                    forced.add(tuple(slots[-2:]))
                for u, v in zip(slots[off::2], slots[1+off::2]):
                    assert choice[u] == choice[v] == 0
                    assert (u, v) in forced or (u < 4*m) != (v < 4*m)
                    choice[u], choice[v] = v, u
            assert len(forced) == ell//2
            p = point(m, (0,)*m, choice, 2)
            assert p == point(m, (0,)*m, choice, 3)
            points.append(p)
        for a, b in combinations(points, 2):
            support = a ^ b
            assert support and seen.setdefault(support, key) == key
    assert len(menu) <= 6*comb(ell, 4)
    count = factorial(k)*(len(edges)**k if shift else 1)
    assert len(seen) == count*comb(len(menu), 2)  # for ell = 6
    print("matching", ell, k, "placements", count, "supports", len(seen))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    for k in range(1, 7):
        for spare in (k-1, k):
            slots = path(0, 1, range(2, 2+k), range(2+k, 2+k+spare), range(k))
            assert set(coverings(slots)) == ({(0, 1), (1, 0)} if spare < k
                                             else {(0, 0), (1, 1)})
    cubic(4, 5)
    cubic(8, 2)
    matching(6, 4)
    cubic(4, 3, shift=True)
    matching(6, 2, shift=True)
