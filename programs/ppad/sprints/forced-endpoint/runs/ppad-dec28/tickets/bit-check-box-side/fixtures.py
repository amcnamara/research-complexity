"""Finite adversarial fixtures for the four box-side cases, with no input interface."""
from collections import Counter, defaultdict
from itertools import product

S, TILES = 36, 2
W = S * TILES
BOXES = tuple(product(range(2 * TILES), range(TILES)))
BASE = {(W - 1, 0): 0, (W, 0): 1}
# Include both an edge ending at the four-box junction and one on a horizontal cut.
CUTS = [((W, y), (W, y + 1)) for y in (2, 6, 35, 38)]
CUTS.append(((W + 4, S), (W + 5, S)))
PATCHES = [((x, 16), (x + 1, 17)) for x in (W - 16, W + 16, W + S + 16)]


def rim(box):
    x, y = (S * j for j in box)
    p = [(x + k, y) for k in range(S)] + [(x + S, y + k) for k in range(S)]
    p += [(x + S - k, y + S) for k in range(S)] + [(x, y + S - k) for k in range(S)]
    return list(zip(p, p[1:] + p[:1]))


def incident():
    # All other cells have only label 2, independently of the fixture.
    possible = set(BASE).union(*CUTS, *PATCHES)
    for x, y in product(range(2 * W), range(W)):
        sw, se, ne, nw = (x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)
        if possible.intersection([sw, se, ne, nw]):
            yield (x // S, y // S), (sw, se, ne)
            yield (x // S, y // S), (sw, ne, nw)


TRIANGLES = tuple(incident())
RIMS = {box: rim(box) for box in BOXES}
CAP = 1 << (len(BOXES) * 4 * S).bit_length()


def audit_ports(colors, charge):
    # Match edges by physical coordinates, including the one exterior edge.
    f = list(range(CAP))
    g = f.copy()

    def join(u, v):
        assert u != v and f[u] == u and g[v] == v
        f[u], g[v] = v, u

    arcs = defaultdict(dict)
    port = {}
    for j, box in enumerate(BOXES):
        ins, outs = [], []
        for k, (p, q) in enumerate(RIMS[box]):
            if (colors.get(p), colors.get(q)) not in ((0, 1), (1, 0)):
                continue
            u = 1 + j * 4 * S + k
            sign = 1 - 2 * colors[p]
            port[u] = (box, sign)
            (ins if sign > 0 else outs).append(u)
            edge = tuple(sorted((p, q)))
            assert sign not in arcs[edge]
            arcs[edge][sign] = u
        assert len(ins) - len(outs) == charge[box]
        for u, v in zip(ins, outs):
            join(u, v)
    for edge, ends in arcs.items():
        if edge == tuple(BASE):
            assert set(ends) == {1}
            join(0, ends[1])
        else:
            join(ends[-1], ends[1])
    assert g[0] == g[f[0]] == 0 and f[0] != 0
    actual = Counter(port[u] for u in range(1, CAP)
                     if (g[f[u]] == u) != (f[g[u]] == u))
    assert actual == Counter({(b, 1 if z > 0 else -1): abs(z)
                              for b, z in charge.items() if z})
    return actual


def audit():
    stats = Counter()
    seen = set()
    for cuts, patches in product(product((0, 1, 2), repeat=5), product((0, 1), repeat=3)):
        colors = BASE.copy()
        for (p, q), a in zip(CUTS, cuts):
            if a < 2:
                colors[p], colors[q] = a, 1 - a
        for (p, q), bit in zip(PATCHES, patches):
            if bit:
                colors[p], colors[q] = 0, 1

        faces = []
        z = Counter()
        for box, tri in TRIANGLES:
            a, b, c = (colors.get(v, 2) for v in tri)
            sign = (b - a) * (c - a) * (c - b) // 2
            if sign:
                faces.append((box, sign))
                z[box] += sign
        assert sum(z.values()) == 1
        actual = audit_ports(colors, z)
        d = sum(z[b] for b in BOXES if b[0] >= TILES)
        bit = d > 0
        margin_slack = 2 * abs(2 * d - 1) - len(faces)
        assert margin_slack % 2 == 1
        stats["fixtures"] += 1
        signs = [{z[b] > 0 for b in BOXES if z[b] and (b[0] >= TILES) == h}
                 for h in (False, True)]
        if any(len(s) == 2 for s in signs):
            assert len({(b[0] >= TILES) ^ (sg < 0) for b, sg in actual}) == 2
            stats["mixed half"] += 1
            continue
        assert actual.total() == abs(2 * d - 1)
        assert {(b[0] >= TILES) ^ (sg < 0) for b, sg in actual} == {bit}
        for radius in (0, 1):
            if any(not (z[b] if not radius else signs[b[0] >= TILES]) for b, _ in faces):
                continue
            if margin_slack in (-1, 1):
                seen.add((radius, bit, margin_slack))
            if margin_slack < 0:
                continue
            stats["promised", radius, bit] += 1
            for b, sg in faces:
                stats["addresses", radius] += 1
                if radius == 0:
                    assert z[b] and ((b[0] >= TILES) ^ (z[b] < 0)) == bit
                    if sg * z[b] < 0:
                        seen.add(("wrong", bit))
                        stats["wrong individual sign"] += 1
                elif z[b] == 0:
                    seen.add(("neutral", bit))
                    stats["neutral addresses"] += 1
    assert set(product((0, 1), (False, True), (-1, 1))) <= seen
    assert set(product(("wrong", "neutral"), (False, True))) <= seen
    print(dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    audit()
