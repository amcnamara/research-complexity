"""Exact guarded disjunction with physical repeats, on K4 and two isolates."""

from itertools import combinations, product

pairs = list(combinations(range(4), 2))
triangles = [
    sum(1 << pairs.index(edge) for edge in combinations(t, 2))
    for t in combinations(range(4), 3)
]
# Edge values 0, 1, 2, 3 mean absent, constant, X, Y respectively.
# Four rows ordered by the two low bits of the row number.
column = [0, 15, 10, 12]


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def guard(mask, wires):
    rows = 15
    for edge in bits(mask):
        rows &= column[wires[edge]]
    return rows


def accepted(terms, wires):
    yes = 0
    for term in terms:
        yes |= guard(term, wires)
    return yes


def compare():
    instances = repeated = broken = split = 0
    for wires in product(range(4), repeat=6):
        absent = sum(1 << i for i, x in enumerate(wires) if x == 0)
        variable = sum(1 << i for i, x in enumerate(wires) if x >= 2)
        terms = [t & variable for t in triangles if not t & absent]
        expected = accepted(triangles, wires)
        assert expected == accepted(terms, wires)
        if expected in (0, 15):
            continue
        for hubs in range(16):
            outside = sum(1 << i for i in bits(variable)
                          if all(not hubs >> x & 1 for x in pairs[i]))
            limit = max((t & outside).bit_count() for t in terms)
            guarded = unguarded = 0
            # Independently clamp every physical occurrence off the hubs.
            for chosen in range(64):
                if chosen & ~outside or chosen.bit_count() > limit:
                    continue
                clamped = tuple(int(bool(chosen >> i & 1)) if outside >> i & 1 else w
                                for i, w in enumerate(wires))
                yes = accepted(triangles, clamped)
                guarded |= guard(chosen, wires) & yes
                unguarded |= yes
            assert guarded == expected
            instances += 1
            repeated += any(wires.count(label) > 1 for label in (2, 3))
            broken += unguarded != expected
            split += bool({wires[i] for i in bits(outside)} &
                          {wires[i] for i in bits(variable ^ outside)})
    assert repeated and broken and split
    print("guarded comparisons", instances, "with repeats", repeated,
          "with labels crossing the cut", split, "unguarded errors", broken)


if __name__ == "__main__":
    compare()
