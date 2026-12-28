"""Small structural controls for the incidence construction and affine variant."""
from collections import Counter, defaultdict
from itertools import combinations, product

POINTS = range(25)
LINES = [[5*x + (a*x+b) % 5 for x in range(5)] for a in range(5) for b in range(5)]
LINES += [[5*b+x for x in range(5)] for b in range(5)]
MARK = 0


def basis(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length() - 1
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return pivots


def contained(pivots, x):
    while x:
        i = x.bit_length() - 1
        if i not in pivots:
            return False
        x ^= pivots[i]
    return True


def partial():
    # One marked point. Any domain of at most five unmarked points
    # contains at most one complete residual line equation.
    masks = [sum(1 << x for x in row) for row in LINES]
    assert len(basis(masks)) == 25
    assert all(sum(x in row for row in LINES) == 6 for x in POINTS)
    assert min((a ^ b).bit_count() for a, b in combinations(masks, 2)) == 8
    assert min(((a | b) & ~1).bit_count() for a, b in combinations(masks, 2)) == 8
    domains = extensions = 0
    for k in range(6):
        for D in combinations(range(1, 25), k):
            mask = sum(1 << i for i in D) | 1
            full = [a for a in masks if a & ~mask == 0]
            assert len(full) <= 1
            domains += 1
            if not full:
                continue
            row = full[0]
            # Both settings of the marked point and all one-variable
            # restrictions of all solutions on this domain.
            for mark in (0, 1):
                words = [sum(b << i for i, b in zip(D, bits)) | mark
                         for bits in product((0, 1), repeat=k)]
                good = [x for x in words if (x & row).bit_count() % 2 == 0]
                assert len(good) * 2 == len(words)
                for i in D:
                    m = mask ^ (1 << i)
                    expected = {x & m for x in (words if (1 << i) & row else good)}
                    assert expected == {x & m for x in good}
                    extensions += 1
    print("25 points, 30 lines, rank 25, domains", domains, "projection checks", extensions)


def host():
    # Subdivide all 150 edges of the occurrence cycles. Each resulting
    # degree-two vertex gets two requests, all other exterior vertices one.
    incidence = defaultdict(list)
    edges = set()

    def link(u, v, kind):
        assert u != v and frozenset((u, v)) not in edges
        edges.add(frozenset((u, v)))
        bit = 1 << (len(edges) - 1)
        for x in (u, v):
            incidence[x].append((kind, bit))
        return bit

    planted = 0
    order = defaultdict(list)
    for j, line in enumerate(LINES):
        for i, x in enumerate(line):
            node = ('copy', x, j)
            order[x].append(node)
            planted |= link(node, ('sum', j, (0, 0, 1, 2, 2)[i]), 'check')
        for i in (0, 1):
            planted |= link(('sum', j, i), ('sum', j, i+1), 'check')
    for x, cycle in order.items():
        for i, u in enumerate(cycle):
            v = ('sub', x, i)
            link(u, v, 'cycle')
            link(v, cycle[(i+1) % len(cycle)], 'cycle')
    req = []
    for u in list(incidence):
        for _ in range(4 - len(incidence[u])):
            req.append(u)
    assert len(req) % 2 == 0
    for j, u in enumerate(req):
        link(u, ('core', j), 'primary')
        link(('core', j), ('core', (j+1) % len(req)), 'core')
        if j < len(req) // 2:
            link(('core', j), ('core', j+len(req)//2), 'core')
    assert all(len(row) == 4 for row in incidence.values())
    core = ('core', 0)
    n_edges = len(edges)
    for wide, pinned in product((False, True), repeat=2):
        # In the second variant drop primary requests at trivalent sites.
        off = sum(b for u in incidence if u[0] in ('copy', 'sum')
                  for kind, b in incidence[u] if kind == 'primary' and wide)
        rows = []
        sizes = Counter()
        for u, fields in incidence.items():
            aux = [b for kind, b in fields if kind in ('cycle', 'check')]
            base = sum(b for kind, b in fields if kind in ('primary', 'core')) & ~off
            star = []
            if base:
                if not wide:
                    base |= planted & sum(aux)
                star.append((base, int(u == core)))
            if u[0] == 'sum':
                a, b, c = aux
                star.extend(((a | b, 0), (a | c, 0)))
            elif aux and not (pinned and u == ('sub', MARK, 0)):
                star.append((sum(aux), 0))
            assert len(basis(a for a, _ in star)) == len(star)
            count = 0
            for bits in product((0, 1), repeat=4):
                port = sum(h*b for h, (_, b) in zip(bits, fields))
                count += all((port & a).bit_count() % 2 == rhs for a, rhs in star)
            sizes[count] += 1
            assert count >= (4 if wide else 2)
            rows.extend(star)
        # Each dependence selects matching endpoint labels exactly once.
        pivots = basis(a for a, _ in rows)
        assert len(rows) - len(pivots) == 1
        assert len(basis(a | (r << n_edges) for a, r in rows)) == len(rows)
        assert not any(contained(pivots, 1 << i) for i in range(n_edges))
        print("sites", len(incidence), "wide", wide, "pin", pinned,
              "size counts", sorted(sizes.items()), "one odd pair, no one-edge mismatch")


if __name__ == "__main__":
    partial()
    host()
