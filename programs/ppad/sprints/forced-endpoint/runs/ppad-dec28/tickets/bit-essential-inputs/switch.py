"""All active/idle combinations on two arms with the same essential tables."""
from itertools import product
from template import (t, q, b, r, ordinary, sbank, pbank, width, bits, row,
                      NOR, AND, build, delta, graph, start, path, proposal)


def zero_half(i):
    return 8 if i < 16 else 24


def opposite(i):
    return 32-zero_half(i)


def assigned(halves):
    """Give four distinct ordinary indices the prescribed halves."""
    below, above = iter((6, 7)), iter(range(16, 24))
    i, j, u, v = [next((below, above)[a]) for a in halves]
    return ((i, j), (u, v))


def fallback(pairs, sides):
    required = {(0, i) for i, j in pairs} | {(1, j) for i, j in pairs}
    required.update((1, i) for (i, j), side in zip(pairs, sides) if side)
    return {p: (p[0], p[0]) for p in product((0, 1), ordinary) if p not in required}


def arm_print(pairs, sides, modes, banks):
    S, P = build(free=True)
    for i in ordinary:
        S[i], P[i] = row(12, 28, NOR), row(8, 24, AND)
    shared = 0
    for (i, j), side, mode in zip(pairs, sides, modes):
        if side:
            A, B = opposite(j), opposite(i)+mode
            P[i] = row(12, 28, AND)
            shared |= 1 << i
        else:
            A, B = opposite(j)+4+mode, opposite(i)+4
        S[i], P[j] = row(j, A, NOR), row(i, B, AND)

    labels = [0, 0]
    for (d, i), (a, c) in banks.items():
        base = (sbank, pbank)[d]
        (S, P)[d][i] = row(base+a, base+width+c, (NOR, AND)[d])
        x, y = a.bit_count() % 2, c.bit_count() % 2
        labels[d] |= ((not (x or y)) if d == 0 else (x and y)) << i
    found = graph((S, P), tuple(j for i, j in pairs))
    expected = start()
    for value in (0, 1):
        if all(mode == 0 or (mode != 1) == value for mode in modes):
            expected |= path(value, shared, labels[1], labels[0])
    assert found == expected
    return (S, P), found


def checks():
    tests = [0, 0, 0]
    moves = [0, 0]
    both = 0
    for halves in product((0, 1), repeat=4):
        if halves.count(0) > 2:
            continue
        pairs = assigned(halves)
        for sides in product((0, 1), repeat=2):
            for banks in ({}, fallback(pairs, sides)):
                settings = {}
                for modes in product(range(4), repeat=2):
                    maps, edges = arm_print(pairs, sides, modes, banks)
                    settings[modes] = maps, edges
                    tests[(len(edges)-1)//2] += 1
                    flips = {(d, ij[d], 1-ij[1-d]//16, k)
                             for ij, d, v in zip(pairs, sides, modes)
                             for k in (0, 1) if v >> k & 1}
                    assert delta(settings[0, 0][0], maps) == flips

                for value in (1, 3):
                    maps, edges = settings[value, value]
                    assert len(edges) == 3
                    for h, d in enumerate(sides):
                        ij = pairs[h]
                        change = (4-value, value) if h == 0 else (value, 4-value)
                        other, smaller = settings[change]
                        assert smaller == start()
                        assert delta(maps, other) == {(d, ij[d], 1-ij[1-d]//16, 1)}
                        # Each detached incidence now fails in exactly the changed proposal.
                        for edge in edges - start():
                            arg = edge[d]
                            assert proposal(maps[d], arg) ^ proposal(other[d], arg) == 1 << ij[d]
                        moves[d] += 1

            # Change one ineligible name in each direction, keeping the two arms.
            banks = fallback(pairs, sides)
            first, full = arm_print(pairs, sides, (1, 1), banks)
            middle = next(y for x, y in full if y & 1)
            for d in (0, 1):
                pos = next(key for key in banks if key[0] == d)
                changed = dict(banks)
                changed[pos] = (d ^ 1, d)
                second, after = arm_print(pairs, sides, (1, 1), changed)
                assert len(delta(first, second)) == 1
                assert len(full ^ after) == 2
                assert proposal(first[d], middle) ^ proposal(second[d], middle) == 1 << pos[1]
                both += 1
    print("arm prints by edge count (1,3,5)", tests,
          "active moves by map", moves, "extra independent moves", both)


if __name__ == '__main__':
    checks()
