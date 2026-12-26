"""Independent finite controls for the pinning and local partition lemmas."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import gcd


def rank(rows):
    """Binary rank, with edge subsets encoded as masks."""
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length()
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    return len(basis)


def blocks(cycle):
    """Three labelled K3,3 copies, with two or three pairs of rows pooled.

    Left ports have one free flag each to the specified original column
    and two incident pins. The private right vertices have only pins.
    Test all possible free parts by a direct enumeration of completions
    inside each pinned component. The full host is simple and cubic.
    """
    pairs = [(0, 3), (4, 6)] + ([(7, 1)] if cycle else [])
    groups = pairs + [(r,) for r in range(9) if all(r not in pair for pair in pairs)]
    tables = []
    for group in groups:
        ports = [3*r + c for r in group for c in range(3)]
        # K3,2 for one row. For two, the six ports are the edges of K4,
        # and the private right neighbors of a port are its two ends.
        right = range(2 * len(group))
        allowed = dict(zip(ports, combinations(right, 2))) if len(group) == 2 else {
            v: (0, 1) for v in ports
        }
        assert all(sum(r in ns for ns in allowed.values()) == 3 for r in right)
        live = defaultdict(set)
        counts = Counter()
        for receivers in permutations(ports, len(right)):
            if all(r in allowed[v] for r, v in enumerate(receivers)):
                free = set(ports).difference(receivers)
                key = sum(1 << v for v in free)
                counts[key] += 1
                live[key].update(enumerate(receivers))
        tables.append((sum(1 << v for v in ports), counts, live))
    # Each of nine original columns takes exactly one free port.
    accepted, witnesses, logical = [], 0, set()
    used = set()
    for rows in product(range(3), repeat=9):
        mask = sum(1 << (9*i + 3*rows[3*i+j] + j) for i in range(3) for j in range(3))
        ways = 1
        for ports, counts, _ in tables:
            ways *= counts[mask & ports]
        if all(len(set(rows[i:i+3])) == 3 for i in (0, 3, 6)):
            logical.add(mask)
        if ways:
            accepted.append(mask)
            witnesses += ways
            for ports, _, live in tables:
                used.update(live[mask & ports])
    assert len(used) == 2 * 27
    assert len(logical) == 6**3 and logical <= set(accepted)
    assert (logical == set(accepted)) == (not cycle)
    dimension = rank(x ^ accepted[0] for x in accepted)
    assert dimension == 12 + int(cycle)
    print("cycle, free minima, excess, completions, binary dimension",
          cycle, len(accepted), len(accepted) - len(logical), witnesses, dimension)


# Integer affine maps written by rows with a translation in the final column.
ID = (1, 0, 0, 0, 1, 0)
MOVES = [(1, s, s*c, 0, 1, 0) for s in (-1, 1) for c in (0, 1)]
MOVES += [(1, 0, 0, s, 1, s*c) for s in (-1, 1) for c in (0, 1)]


def after(f, g):
    a, b, c, d, e, h = f
    i, j, k, p, q, r = g
    return (a*i+b*p, a*j+b*q, a*k+b*r+c, d*i+e*p, d*j+e*q, d*k+e*r+h)


def evaluate(f, x, y, R):
    a, b, c, d, e, h = f
    return ((a*x + b*y + c) % R, (d*x + e*y + h) % R)


def coincidences(R):
    # Force a short radius independently of the asymptotic cutoff.
    maps = {ID, *MOVES, *(after(f, g) for f in MOVES for g in MOVES)}
    assert len(maps) < 1 + 8 + 64
    pairs = Counter()
    exceptional = 0
    for x, y in product(range(R), repeat=2):
        classes = defaultdict(list)
        for f in maps:
            classes[evaluate(f, x, y, R)].append(f)
        exceptional += len(classes) < len(maps)
        for group in classes.values():
            pairs.update(combinations(group, 2))
    for (f, g), count in pairs.items():
        diff = [a-b for a, b in zip(f, g)]
        row = diff[:3] if any(diff[:3]) else diff[3:]
        a, b, _ = row
        assert a or b
        assert count <= R * gcd(R, a or b) <= R * 2 * 3**2
    assert 0 < exceptional < R**2
    # The unshifted positive and negative horizontal shears agree at 2y=0.
    same = sum(evaluate(MOVES[0], x, y, R) == evaluate(MOVES[2], x, y, R)
               for x, y in product(range(R), repeat=2))
    assert same == gcd(R, 2) * R
    print("side, distinct maps, exceptional roots, largest coincidence, shear pair",
          R, len(maps), exceptional, max(pairs.values()), same)


if __name__ == "__main__":
    blocks(False)
    blocks(True)
    for side in (60, 64, 101):
        coincidences(side)
