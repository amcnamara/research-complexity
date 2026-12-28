"""Finite affine projection with repeated ports and a bypass in each copy.

Both permissions use a majority of three. A selector for a pair of voters
can equal one only when both its leaves permit one. This is a small
alternative to the polynomial construction, useful for testing the map.
"""
from itertools import combinations, product

pairs = list(combinations(range(3), 2))
bits = (0, 1)
copies = groups = (0, 1)  # Group 0 ordinary, 1 bypass.


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def node(c, g, i):
    return 22 * c + 11 * g + i


vertices = range(44)
incident = {v: [] for v in vertices}
used = set()
parity = {}
leaves = {}
selectors = {}


def wire(u, v, active=True):
    e = edge(u, v)
    assert e not in incident[u]
    incident[u].append(e)
    incident[v].append(e)
    if active:
        used.add(e)
    return e


bridge = {}
for c in copies:
    bridge[c] = wire(node(c, 0, 0), node(c, 1, 0))
    for g in groups:
        a = node(c, g, 0)
        parity[a] = 1 - g
        parity[a + 1] = 0
        branch = wire(a, a + 1)
        for i, pair in enumerate(pairs):
            center = a + 2 + i
            root = wire(a + int(i != 0), center)
            demands = []
            for j, voter in enumerate(pair):
                leaf = a + 5 + 2 * i + j
                leaves[leaf] = 6 * c + 3 * g + voter
                demands.append(wire(center, leaf))
            selectors[c, g, i] = (root, branch if i else None, demands)

# Complete to degree four with edges across the copies, fixed to zero.
sources = [v for v in range(22) if v in leaves]
for i, v in enumerate(sources):
    for shift in (0, 1, 2):
        wire(v, 22 + sources[(i + shift) % len(sources)], False)
for v in range(22):
    if v not in leaves:
        wire(v, 22 + v, False)
assert all(len(set(es)) == len(es) == 4 for es in incident.values())
assert len(used) == 42 and len(leaves) == 24
charge = node(1, 1, 0)


def ports(v):
    # Key each allowed address by its active one-edges, value by its label.
    # Absent -> constant zero. None -> constant one. Otherwise a single voter.
    ans = {}
    for x in product(bits, repeat=4):
        ones = frozenset(e for e, t in zip(incident[v], x) if t)
        if not ones <= used:
            continue
        if v in parity:
            if len(ones) % 2 != parity[v]:
                continue
        elif v not in leaves and len(ones) not in (0, 3):
            continue
        ans[ones] = leaves[v] if v in leaves and ones else None
    return ans


labels = {v: ports(v) for v in vertices}


def witnesses(x, c):
    for g in groups:
        for i, (u, v) in enumerate(pairs):
            start = 6 * c + 3 * g
            if x[start + u] and x[start + v]:
                root, branch, demands = selectors[c, g, i]
                yield {root, *demands} | ({branch} if branch else set()) | (
                    {bridge[c]} if g else set())


def bob(x, c):
    # Sum all four parities and, per selector, follow one disabled leaf.
    slopes = {bridge[c]}
    for g in groups:
        for i, pair in enumerate(pairs):
            root, branch, demands = selectors[c, g, i]
            slopes.add(root)
            if branch:
                slopes.add(branch)
            j = next(j for j, v in enumerate(pair) if not x[6*c + 3*g + v])
            slopes.add(demands[j])
    offsets = {bridge[1]}
    if c == 0:
        # The path crosses copies on a padded edge at the ordinary roots.
        offsets.add(edge(0, 22))
    entries = {e: tuple(int(e in offsets) ^ (t * int(e in slopes)) for t in bits)
               for es in incident.values() for e in es}
    for v, es in incident.items():
        for ones, label in labels[v].items():
            if label is None or x[label]:
                assert sum(entries[e][int(e in ones)] for e in es) % 2 == (v == charge)


def check():
    yes = no = rows = covers = 0
    for x in product(bits, repeat=12):
        options = [list(witnesses(x, c)) for c in copies]
        for c in copies:
            assert bool(options[c]) == any(
                sum(x[i:i+3]) >= 2 for i in (6*c, 6*c+3))
        if all(options):
            yes += 1
            for left, right in product(*options):
                active = left | right
                for v, es in incident.items():
                    label = labels[v][frozenset(active.intersection(es))]
                    assert label is None or x[label]
                rows += 1
        else:
            no += 1
            for c in copies:
                if not options[c]:
                    bob(x, c)
                    covers += 1
    assert (yes, no, covers) == (2304, 1792, 2048)
    print("yes, no, coherent rows and common table covers", yes, no, rows, covers)


if __name__ == "__main__":
    check()
