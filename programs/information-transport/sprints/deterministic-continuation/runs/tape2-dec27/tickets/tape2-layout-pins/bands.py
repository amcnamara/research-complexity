"""Independent local choices at several cuts and the large-band margins."""
from itertools import product
from fractions import Fraction as F
from random import Random


def tile_run(word):
    # Three work cells. Each visit reads two letters locally. A boundary
    # crossing happens after both bits, before inspecting the next.
    order = (0, 1, 2, 1, 0, 1, 2)
    cells = [0, 0, 0]
    ports = []
    state = 0
    for j, i in enumerate(order):
        a, b = word[2*j:2*j+2]
        state ^= a ^ b
        cells[i] = 2*cells[i] + a
        ports.append(state)
    return tuple(ports), tuple(cells)


def transfers():
    # Static controller labels one public visit pattern in three regions.
    # Simultaneously select the two visits in each outside region, and
    # all three visits of the middle region from the same local donor.
    groups = {}
    for w in product((0, 1), repeat=14):
        ports, cells = tile_run(w)
        groups.setdefault(ports, {})[w] = cells
    checked = 0
    for ports, choices in groups.items():
        projections = [dict() for _ in range(3)]
        order = (0, 1, 2, 1, 0, 1, 2)
        for w, cells in choices.items():
            for i in range(3):
                local = tuple(x for k, x in enumerate(w) if order[k//2] == i)
                projections[i][local] = (w, cells[i])
        for row in product(*(a.values() for a in projections)):
            mixed = tuple(row[order[k//2]][0][k] for k in range(14))
            assert tile_run(mixed) == (ports, tuple(a[1] for a in row))
            checked += 1
    print("multi-region replays, port patterns", checked, len(groups))


def budget():
    rng = Random(9010)
    # Integer masses in units of M / (1024*128).
    total = 1024*128
    minimum = total
    for _ in range(250):
        heavy = rng.randrange(total//6+1)
        remaining = total-heavy
        full = current = 0
        while remaining:
            w = min(remaining, rng.randrange(1, 128))
            remaining -= w
            current += w
            if current >= 4*128:
                assert current < 5*128
                full += 1
                current = 0
        assert current < 4*128
        assert full >= 160
        minimum = min(full, minimum)
    assert F(51, 100)/256 > F(1, 512)
    assert 160*(F(99, 100) - F(51, 100))/64 == F(6, 5)
    assert F(7, 8)*(F(1, 6)-F(1, 8)) - F(1, 6)/64 > F(1, 32)
    print("mass partitions, least complete bands", 250, minimum)


if __name__ == "__main__":
    transfers()
    budget()
