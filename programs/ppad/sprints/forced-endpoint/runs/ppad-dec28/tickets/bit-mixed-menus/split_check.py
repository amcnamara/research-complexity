"""Test the two types of restrictions used in split.md, on finite examples."""
from functools import cache
from itertools import product

from flats import flats


def rank_pins():
    # All affine spaces on four bits and all noncontradictory conjunctions.
    # Test a pin density of 1/2 by direct counts over every set of pins.
    n = 4
    sets = tuple(range(1 << n))
    seen = possible = dependent = impossible = 0
    for dim, points in flats(n):
        seen += 1
        assert len(points) == 1 << dim
        for mask in sets:
            # Build a maximal independent list of coordinate restrictions.
            basis = 0
            for j in range(n):
                candidate = basis | ((1 << j) & mask)
                if len({x & candidate for x in points}) > 1 << basis.bit_count():
                    basis = candidate
            w = basis.bit_count()
            assert len({x & mask for x in points}) == 1 << w
            for value in sets:
                if value & ~mask:
                    continue
                hit = [x for x in points if x & mask == value]
                if not hit:
                    impossible += 1
                    continue
                assert len(hit) << w == len(points)
                possible += 1
                dependent += w < mask.bit_count()
                missed = 0
                for z, pins in product(points, sets):
                    escape = not ((z ^ value) & pins & basis)
                    missed += escape
                    if not escape:
                        assert not any(((x ^ z) & pins) == 0 for x in hit)
                # Exactly (1 - rho/2)^w, even with other dependent literals.
                assert missed * 4**w == len(points)*len(sets)*3**w
        # For each fixed set of pins, sampling a point selects fibres
        # with their right weights. Check all fibres for a concrete loss.
        loss = {x: ((x >> 2) & x).bit_count() % 2 for x in points}
        for pins in sets:
            fibres = {x & pins: [z for z in points if (z ^ x) & pins == 0] for x in points}
            assert sum(len(f) for f in fibres.values()) == len(points)
            assert sum(sum(loss[x] for x in f) for f in fibres.values()) == sum(loss.values())
    assert dependent and impossible
    print("affine spaces", seen, "feasible terms", possible, "dependent", dependent,
          "inconsistent", impossible)


# A requirement (j, allowed) admits the symbols named by the bits of allowed.
# One symbol encodes a complete pair and STAR is a block that remains free.
STAR = -1
ALPHABET = range(4)
BLOCKS = 4
FORMULAS = (
    (((0, 6), (2, 5)), ((1, 4), (0, 3)), ((2, 8), (3, 9))),
    (((1, 9), (3, 5)), ((0, 7), (1, 3), (2, 1)), ((0, 8), (3, 6))),
    (((2, 2), (0, 3), (3, 6)), ((2, 4), (1, 7)), ((0, 2), (2, 1))),
)


def set_values(rho, ids, values):
    z = list(rho)
    for j, a in zip(ids, values, strict=True):
        z[j] = a
    return tuple(z)


def first(i, rho, allow_live):
    return next((term for term in FORMULAS[i]
                 if all((allow_live if rho[j] == STAR else mask & (1 << rho[j]))
                        for j, mask in term)), ())


@cache
def depth(i, rho):
    if STAR not in rho:
        return 0, frozenset([bool(first(i, rho, False))])
    best = BLOCKS+1
    for j, v in enumerate(rho):
        if v != STAR:
            continue
        branches = [depth(i, set_values(rho, [j], [a])) for a in ALPHABET]
        outputs = frozenset.union(*(s for _, s in branches))
        if len(outputs) == 1:
            return 0, outputs
        best = min(best, 1+max(d for d, _ in branches))
    return best, outputs


@cache
def choose(i, rho, need):
    if need <= 0:
        return ()
    term = first(i, rho, True)
    positions = tuple(k for k, (j, _) in enumerate(term) if rho[j] == STAR)
    if not positions:
        return None
    names = [term[k][0] for k in positions]
    for answers in product(ALPHABET, repeat=len(names)):
        rest = choose(i, set_values(rho, names, answers), need-len(names))
        if rest is not None:
            return ((term, positions, answers),) + rest
    return None


def records(rho, threshold):
    i = next((f for f in range(len(FORMULAS)) if depth(f, rho)[0] >= threshold), None)
    if i is None:
        yield rho, ()
        return
    groups = choose(i, rho, threshold)
    assert groups
    names = [term[k][0] for term, positions, _ in groups for k in positions]
    marked = [next(a for a in ALPHABET if term[k][1] & (1 << a))
              for term, positions, _ in groups for k in positions]
    partial = tuple((pos, ans) for _, pos, ans in groups)
    assert threshold <= len(names) <= threshold+2
    assert len(names) == len(set(names))
    for actual in product(ALPHABET, repeat=len(names)):
        for later, tail in records(set_values(rho, names, actual), threshold):
            yield set_values(later, names, marked), ((i, partial, actual),) + tail


def recover(marked, record):
    rho, used = marked, []
    for i, partial, actual in record:
        names = []
        for positions, answers in partial:
            term = first(i, rho, False)
            batch = [term[k][0] for k in positions]
            names.extend(batch)
            rho = set_values(rho, batch, answers)
        rho = set_values(rho, names, actual)
        used.extend(names)
    assert len(used) == len(set(used))
    return set_values(rho, used, [STAR]*len(used))


def blocks(threshold):
    nonempty = multiple = different = 0
    for rho in product(range(-1, 4), repeat=BLOCKS):
        for marked, record in records(rho, threshold):
            assert recover(marked, record) == rho
            ids = [i for i, _, _ in record]
            assert ids == sorted(ids)
            total = sum(len(a) for _, _, a in record)
            assert len(FORMULAS)**len(ids) <= 2**total
            nonempty += bool(record)
            multiple += len(record) > 1
            different += any(tuple(v for _, b in partial for v in b) != a
                             for _, partial, a in record)
    assert different and nonempty
    print("threshold", threshold, "nonempty paths", nonempty, "several blocks", multiple,
          "different answers", different)


if __name__ == "__main__":
    rank_pins()
    for level in (2, 3, 4):
        blocks(level)
