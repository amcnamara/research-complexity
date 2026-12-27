"""Evaluate the compiled unary sets, including deliberate failures on labelled graphs."""
from collections import Counter
from compiler import PowerSentence, stationary, moving
from fixtures import build
from tiles import Tiles


def verdict(p, edges, v):
    # Construction keys and intended counts are unavailable to the reader.
    values = p.m.read(edges, v)
    root = bool(values[p.root])
    assert values[p.root] in (0, 1 << v)
    fixed = bool(values[p.fixed] >> v & 1)
    parse = bool(values[p.parse])
    cert, bare, unique = False, False, False
    if parse and not fixed:
        certified = True
        for s, (_, one, local, grid, end) in enumerate(p.steps, 1):
            if not values[one]:
                break
            certified = certified and bool(values[local] and values[grid])
            if values[end]:
                for z in p.matches[:p.layout.allowance[s]]:
                    if values[z] >> v & 1:
                        bare, unique, cert = True, values[z].bit_count() == 1, certified
                        break
                break
    # Relax one test at a time, using the very same generated subformulas.
    bonus = parse and fixed
    assert root == (bonus or (bare and unique and cert))
    return root, bonus or (bare and unique), bonus or (bare and cert)


def clone(edges, v):
    z = len(edges)
    edges.append(edges[v].copy())
    for w in edges[z]:
        edges[w].add(z)
    return z


def flip(edges, idx, u, v):
    x, y = idx[u], idx[v]
    assert x != y
    edges[x] ^= {y}
    edges[y] ^= {x}


def census():
    p = PowerSentence(2, 2, stationary())
    edges, idx = build(p.layout, 2, seed=31)
    assert len(edges) == 1023
    votes = Counter()
    for key, v in idx.items():
        actual = verdict(p, edges, v)
        expected = False
        if key[0] == "pad" and key[1] < 64:
            expected = True
            group = "fixed"
        elif key[0] in p.layout.spare:
            role, j, z = key
            if (j, z) in ((1, 1), (2, 2), (2, 3)):
                expected = int(role[1:]) < (2 if z == 3 else 17)
                group = "support-"+str(z)
        assert actual == (expected,)*3, (key, actual, expected)
        if actual[0]:
            votes[group] += 1
    assert votes == {"fixed": 64, "support-1": 17, "support-2": 17, "support-3": 2}
    print("all", len(edges), "starts", dict(votes), "true", sum(votes.values()), flush=True)
    clone(edges, idx["A", 2, 0])
    for x in [("W0", 1, 1), ("W0", 2, 3)]:
        assert verdict(p, edges, idx[x])[0]
    assert len(edges).bit_length()**2 == 121
    print("surplus zero copy raises threshold to 121", flush=True)


def attack(reject=False):
    # A rejecting loop has no success even at an earlier horizon.
    machine = Tiles(0, "R", "A", [0], [("R", 0, 0, 0, "R")]) if reject else stationary()
    p = PowerSentence(2, 2, machine)
    print("acceptance reachable", not reject, "tiles", len(machine.tiles), flush=True)
    edges, idx = build(p.layout, 3, seed=173)
    # Every potentially eligible role is included. Other roles cannot vote
    # by the common parse. The last selector has the wrong final axis.
    possible = [v for key, v in idx.items() if key[0] in p.layout.spare[:17]
                or (key[0] == "pad" and key[1] < 64)]

    def counts(pop):
        out = [0, 0, 0]
        for v in pop:
            for j, b in enumerate(verdict(p, edges, v)):
                out[j] += b
        return tuple(out)

    assert len(edges) == 2047 and len(possible) == 302
    before = counts(possible)
    assert before == (100, 121, 100)
    print("odd levels, full / skip certification / skip uniqueness", before, flush=True)
    v = idx["W0", 1, 1]
    for _ in range(44):
        possible.append(clone(edges, v))
    assert len(edges) == 2091 and len(possible) == 346
    after = counts(possible)
    assert after == (99, 120, 144)
    assert len(edges).bit_length()**2 == 144
    print("44 repeated addresses, same three counts", after, flush=True)


def damage():
    p = PowerSentence(2, 2, stationary())
    edges, idx = build(p.layout, 2, seed=81)
    v = idx["W0", 2, 3]
    # Equal column sets break peeling. A one-element support can peel but
    # its selector must still compare strictly with the other selector.
    flip(edges, idx, ("I", 2), ("R", 2))
    assert not verdict(p, edges, v)[0]
    assert not verdict(p, edges, idx["W0", 1, 1])[0]
    flip(edges, idx, ("I", 2), ("R", 2))
    # A second marker makes the trailing copy a rival for the same support.
    flip(edges, idx, ("W0", 2, 1), ("M", 1))
    assert not verdict(p, edges, idx["W0", 1, 1])[0]
    flip(edges, idx, ("W0", 2, 1), ("M", 1))
    assert verdict(p, edges, v)[0]
    # Lose a required filler code by changing its common attachment.
    flip(edges, idx, ("pad", 0), ("arm", 3, 1))
    assert not verdict(p, edges, idx["pad", 1])[0]
    print("tied rows, second marker and broken filler rejected", flush=True)

    edges, idx = build(p.layout, 4, seed=229)
    # Fail level two. Support {1,4} remains legal, unlike {1,2} and {2,4}.
    flip(edges, idx, ("I", 2), ("M", 2))
    v = idx["W0", 4, 9]
    assert verdict(p, edges, v)[0]
    assert not verdict(p, edges, idx["W0", 2, 3])[0]
    assert not verdict(p, edges, idx["W0", 4, 10])[0]
    for z in (8, 10, 12):
        flip(edges, idx, ("A", 1, 0), ("B", 4, z))
    assert verdict(p, edges, v)[0]
    flip(edges, idx, ("A", 1, 0), ("B", 4, 14))
    assert not verdict(p, edges, v)[0]
    print("extension over a failed selector needed its last witness", flush=True)


def branches():
    for r in (3, 4):
        p = PowerSentence(2, r, stationary())
        edges, idx = build(p.layout, 2, seed=419)
        assert verdict(p, edges, idx["W0", 1, 1])[0]
        assert verdict(p, edges, idx["W0", 2, r+1])[0]
        assert not verdict(p, edges, idx["W0", 1, r-1])[0]
    print("ternary and quaternary high bits excluded", flush=True)
    p = PowerSentence(2, 2, moving())
    # The accepting branch needs two transitions. Two rows permit only one.
    for levels in (2, 4):
        for choice in (0, 1):
            edges, idx = build(p.layout, levels, {0: choice}, seed=525+choice)
            top = 1 << (levels-1)
            keys = (("W0", 1, 1), ("W0", levels, top), ("W0", levels, top+1))
            answers = [verdict(p, edges, idx[x])[0] for x in keys]
            accepts = choice == 0 and 2**(levels//2)-1 >= 2
            assert answers == [True, accepts, accepts]
            print("levels, branch, first / last / both", levels, choice, answers, flush=True)


if __name__ == "__main__":
    census()
    attack()
    attack(reject=True)
    damage()
    branches()
