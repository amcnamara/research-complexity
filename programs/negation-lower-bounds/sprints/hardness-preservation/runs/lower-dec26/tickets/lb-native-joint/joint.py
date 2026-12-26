"""Finite checks at the level of the bank and address relations in the proof."""

from itertools import product


def word(m, z):
    return tuple((z & t).bit_count() % 2 for t in range(m))


def encode(m, z):
    return tuple(b for bit in word(m, z) for b in (bit,) * m)


def decode(m, bits):
    assert len(bits) == m*m
    estimates = [int(2*sum(bits[i:i+m]) > m) for i in range(0, m*m, m)]
    hits = [z for z in range(m)
            if 4*sum(x != y for x, y in zip(estimates, word(m, z))) < m]
    assert len(hits) <= 1
    return hits[0] if hits else 0


def check_address():
    m = 2
    d = m*m
    table = {}
    for bits in product((0, 1), repeat=d):
        table[bits] = decode(m, bits)
    addresses = set()
    for w in product(table, repeat=4):
        r, s, t, u = map(table.get, w)
        addresses.add((r*m+s, t*m+u))
    assert len(addresses) == d*d
    checks = 0
    for m in (2, 4, 8, 16, 32):
        d = m*m
        for z in range(m):
            rec = list(encode(m, z))
            assert decode(m, rec) == z
            # Concentrate the entire error allowance into consecutive runs.
            for start in range(0, d, max(1, d // 16)):
                bad = rec.copy()
                for i in range(start, start + d//64):
                    bad[i % d] ^= 1
                assert decode(m, bad) == z
                checks += 1
    print("four-array words", len(table)**4, "addresses", len(addresses),
          "perturbed half-address comparisons", checks)


def requests(d, b, a, j, matching):
    # Each ordered pair identifies a physical wire. Cycle flags are common
    # to all forms at a given word. Their feasibility is accounted separately.
    mandatory = {("S", b, "w", c) for c in range(d)}
    core = {("S", b, "x", i) for i in matching}
    other = {("T", b, "w", c) for c in range(d)}
    y = {("L", j, "R", b ^ j)} if j in matching else set()
    yield mandatory | core | other | y
    if a != b and j in matching:
        base = mandatory | {("T", a, "w", b)}
        yield base | core
        yield base | (core - {("S", b, "x", j)}) | y


def logical(edge):
    kind, row, name, j = edge
    if kind == "L":
        return row ^ j, "x", row
    return row, name, j


def bank_table(d, matchings):
    rows = {}
    flags = set().union(*matchings)
    wires = set()
    count = 0
    for b, a, j in product(range(d), repeat=3):
        rows[b, a, j] = []
        for m in matchings:
            expected = {(b, "x", i) for i in m} | {(b, "w", c) for c in range(d)}
            for mode, term in enumerate(requests(d, b, a, j, m)):
                wires.update(term)
                read = set(map(logical, term))
                assert expected <= read
                if mode == 0:
                    assert expected == read
                else:
                    assert read - expected == {(a, "w", b)}
                rows[b, a, j].append(term)
                count += 1
    assert len(wires) == d*(2*len(flags) + 2*d)
    for b in range(d):
        matching = [wire for wire in wires if wire[0] == "L" and logical(wire)[0] == b]
        assert len({e[1] for e in matching}) == len({e[3] for e in matching}) == len(flags)
    return rows, count


def check_joint():
    # All 16 dispersed bits vary in parallel. The toy core is a four-cycle
    # on flags 0,1,2,3, used to exercise alternative matchings.
    d = 4
    matchings = [{0, 3}, {1, 2}]
    rows, count = bank_table(d, matchings)
    patterns = 1 << (d*d)
    all_masks = (1 << patterns) - 1
    true_at = []
    for k in range(d*d):
        # Runs of 2^k zeros and 2^k ones across the assignments.
        n = 1 << k
        true_at.append((all_masks // ((1 << n) + 1)) << n)

    def passes(active, high, fixed_zero=frozenset(), fixed_one=frozenset()):
        # active maps owners with feasible cycles to their forced (a,j).
        result = 0
        for b, (a, j) in active.items():
            for term in rows[b, a, j]:
                yes = all_masks
                for edge in term:
                    if edge in fixed_zero:
                        yes = 0
                    elif edge not in fixed_one:
                        owner, kind, index = logical(edge)
                        if edge[0] == "L":
                            yes &= true_at[d*owner+index]
                        elif (owner, kind, index) not in high:
                            yes = 0
                result |= yes
        return result

    cases = 0
    for b, a, j in product(range(d), repeat=3):
        if b == a:
            continue
        selected = next(m for m in matchings if j in m)
        mandatory = {(b, "w", c) for c in range(d)}
        helper = {(a, "w", b)}
        active = {b: (a, j)}
        assert not passes({}, helper)
        for y in (0, 1):
            relevant = true_at[d*b+j] if y else all_masks ^ true_at[d*b+j]
            core = {(b, "x", i) for i in selected if i != j or not y}
            high = mandatory | core
            assert not passes(active, high) & relevant
            assert passes(active, high | helper) & relevant == relevant
            for read in mandatory:
                assert not passes(active, (high | helper) - {read}) & relevant
            # A permanently enabled helper invalidates this particular split.
            pin = {("T", a, "w", b)}
            assert passes(active, high, fixed_one=pin) & relevant == relevant
            cases += relevant.bit_count()
        # Delete one incident edge from each perfect matching. Only a
        # bypass using a dispersed one can now win for this address.
        gone = {("S", b, "x", j),
                ("S", b, "x", next(iter(set(range(4)) - selected)))}
        high = mandatory | {(b, "x", i) for i in selected}
        assert not passes(active, high, fixed_zero=gone)
        assert passes(active, high | helper, fixed_zero=gone) == true_at[d*b+j]
    print("cyclic core certificate supports", count, "joint splits", cases,
          "dispersed assignments", patterns)

    # A different toy with one unused index: fix that address. The resulting
    # function per block must be exactly all three core flags AND all w.
    rows, count = bank_table(d, [{0, 1, 2}])
    active = {b: ((b+1) % d, 3) for b in range(d)}
    assert all(len(rows[b, a, j]) == 1 for b, (a, j) in active.items())
    for b in range(d):
        labels = [(b, "x", j) for j in range(3)] + [(b, "w", j) for j in range(d)]
        for mask in range(128):
            high = {u for j, u in enumerate(labels) if mask >> j & 1}
            assert passes(active, high) == (all_masks if mask == 127 else 0)
    print("three-edge certificate supports", count, "repair slice rows", 4*128)


if __name__ == "__main__":
    check_address()
    check_joint()
