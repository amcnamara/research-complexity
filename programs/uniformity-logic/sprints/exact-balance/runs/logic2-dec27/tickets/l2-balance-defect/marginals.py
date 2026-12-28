"""Check the full system of small parity marginals and their signed extension."""
from collections import defaultdict
from itertools import combinations
from math import comb
from stream import edges


def subsets(mask):
    i = mask
    while i:
        yield i
        i = (i-1) & mask
    yield 0


def check(q):
    # A bit of a mask represents an edge. Bit positions in 'vertices' are
    # instead L_0,...,L_(Q-1),R_0,...,R_(Q-1).
    Q, h = q*q, 2*q//3
    pairs = [(u, v+Q) for u, v, _ in edges(q)]
    m = len(pairs)
    stars = [0]*(2*Q)
    for i, (u, v) in enumerate(pairs):
        stars[u] |= 1 << i
        stars[v] |= 1 << i
    all_left = (1 << Q)-1
    unit = 1 << h
    laws = {}
    giants = {}
    total = 0
    # On a fixed F the parity equations outside the giant characterize
    # precisely the extendible restrictions, with equal counts of completions.
    for size in range(h+1):
        for items in combinations(range(m), size):
            F = sum(1 << i for i in items)
            vertices = (1 << (2*Q))-1
            giant = 0
            small = []
            while vertices:
                todo = vertices & -vertices
                component = 0
                incident = 0
                while todo:
                    bit = todo & -todo
                    todo ^= bit
                    if component & bit:
                        continue
                    component |= bit
                    star = stars[bit.bit_length()-1]
                    incident ^= star
                    nxt = star & ~F
                    while nxt:
                        label = nxt & -nxt
                        nxt ^= label
                        u, v = pairs[label.bit_length()-1]
                        todo |= ((1 << u) | (1 << v)) & ~component
                vertices &= ~component
                assert incident & ~F == 0
                if 2*(component & all_left).bit_count() > Q:
                    assert not giant
                    giant = component
                else:
                    small.append((incident, component & 1))
            assert giant
            giants[F] = giant
            legal = [x for x in subsets(F) if all((x & cut).bit_count() % 2 == need
                                                for cut, need in small)]
            assert legal and unit % len(legal) == 0
            law = laws[F] = {x: unit//len(legal) for x in legal}
            for i in items:
                U = F ^ (1 << i)
                assert not giant & ~giants[U]
                restricted = defaultdict(int)
                for x, weight in law.items():
                    restricted[x & U] += weight
                assert restricted == laws[U]
                total += 1
    checked = 0
    for v, F in enumerate(stars):
        if F in laws:
            assert all(x.bit_count() % 2 == int(v == 0) for x in laws[F])
            checked += 1

    # All signed masses and all subset moments in multiples of 1/unit.
    full = defaultdict(int)
    for F in laws:
        for U in subsets(F):
            sign = (-1)**((F ^ U).bit_count())
            for z, mass in laws[U].items():
                full[z] += sign*mass
    assert sum(full.values()) == unit and min(full.values()) < 0
    norm = sum(abs(x) for x in full.values())
    cap = sum(comb(m, t)*(1 << t) for t in range(h+1))
    assert norm <= unit*cap
    ones = defaultdict(int)
    for mask, mass in full.items():
        for U in subsets(mask):
            ones[U] += mass
    for F, law in laws.items():
        for z in subsets(F):
            # Ones on z, and use inclusion-exclusion for all zeros in F-z.
            mass = sum((-1)**U.bit_count()*ones[z | U] for U in subsets(F ^ z))
            assert mass == law.get(z, 0)
    print("q", q, "edges", m, "law tables", len(laws), "deletions", total,
          "stars", checked, "signed variation", norm, "/", unit, "cap", cap)


if __name__ == "__main__":
    for side in (2, 3, 4, 5):
        check(side)
