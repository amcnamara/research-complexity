"""Small structural checks for one-label observations on the ordered split host."""
from itertools import combinations, product


def connected(vertices, edges):
    remaining = set(vertices)
    known = {remaining.pop()}
    while True:
        add = {a for a, b in edges if a in remaining and b in known}
        add |= {b for a, b in edges if a in known and b in remaining}
        if not add:
            return not remaining
        known.update(add)
        remaining.difference_update(add)


def cycles():
    cases = 0
    for m in range(4, 17, 2):
        for links in range(7):
            n = links + m
            ring = [(i, (i + 1) % n) for i in range(n)]
            chords = [(i, i + m//2) for i in range(m//2)]
            for removed in [None] + [e for e in ring + chords if max(e) < m]:
                for gone in [None] + list(range(m)):
                    vertices = set(range(n)) - {gone}
                    edges = [e for e in ring + chords if e != removed and gone not in e]
                    assert connected(vertices, edges)
                    cases += 1
    return cases


def guests():
    cases = 0
    # Every original noncore vertex has four incidences. Give each missing
    # incidence its own core position. Collapse the surviving core to -1.
    for n in range(1, 5):
        pairs = list(combinations(range(n), 2))
        for bits in product(range(2), repeat=len(pairs)):
            inner = [e for e, b in zip(pairs, bits) if b]
            outside = [(i, n+j) for j, i in enumerate(
                i for i in range(n) for _ in range(4 - sum(i in e for e in inner)))]
            edges = inner + outside
            near = [{i} | {j for e in inner if i in e for j in e} for i in range(n)]
            def legal(deleted):
                for e, f in combinations(deleted, 2):
                    if any(near[x] & near[y] for x in e if x < n for y in f if y < n):
                        return False
                return True
            for k in range(n+1):
                for deleted in combinations(edges, k):
                    if not legal(deleted):
                        continue
                    for gone in [None] + list(range(n + len(outside))):
                        live = [(a, b if b < n else -1) for a, b in edges
                                if (a, b) not in deleted and gone not in (a, b)]
                        assert connected(set(range(-1, n)) - {gone}, live)
                        cases += 1
    return cases


def forced():
    # K5 with zero or one slope missing. Exhaust every odd right side.
    edges = list(combinations(range(5), 2))
    cases = 0
    for omit in [None] + edges:
        possible = set()
        for assignment in product(range(2), repeat=len(edges)):
            row = [tuple(a for a, e in zip(assignment, edges) if i in e) for i in range(5)]
            rhs = [sum(a for a, e in zip(assignment, edges) if i in e and e != omit) % 2
                   for i in range(5)]
            for i in range(5):
                flipped = rhs.copy()
                flipped[i] ^= 1
                possible.add((i, row[i], tuple(flipped)))
        for rhs in product(range(2), repeat=5):
            if sum(rhs) % 2:
                for i in range(5):
                    for a in product(range(2), repeat=4):
                        s = [e != omit for e in edges if i in e]
                        violation = sum(x*y for x, y in zip(a, s)) % 2 != rhs[i]
                        assert ((i, a, rhs) in possible) == violation
                        cases += 1
    return cases


if __name__ == "__main__":
    print("cycle, guest and forced-entry cases", cycles(), guests(), forced())
