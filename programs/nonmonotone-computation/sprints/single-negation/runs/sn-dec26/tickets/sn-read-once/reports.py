"""Finite tests for report groups, sparse conflict selections and marker supply."""
from itertools import product


def parts(word):
    while word:
        yield word
        word = (word - 1) & word
    yield 0


def groups():
    # Two endpoints. A role mask 1/2/3 means inside, outside, both.
    # Each member has a consistent bit on the edge before splicing.
    rows = list(product(range(2), (1, 2, 3), (1, 2, 3)))
    blocked = {k: [] for k in ("switch", "bank", "sparse", "relaxed")}
    for a, i, j in rows:
        masks = {k: 0 for k in blocked}
        for idx, (b, u, v) in enumerate(rows):
            # Splice the first row's interior with the second row's exterior.
            vacant = not (i & 1 or u & 2) or not (j & 1 or v & 2)
            cross = a != b and ((i & 1 and v & 2) or (j & 1 and u & 2))
            either = a != b and (i & 1 or j & 1) and (u & 2 or v & 2)
            selected = ((not a and b and i & 1 and v & 2)
                        or (a and not b and j & 1 and u & 2))
            for k, bad in (("switch", vacant or cross), ("bank", either),
                           ("sparse", vacant or selected), ("relaxed", cross)):
                if bad:
                    masks[k] |= 1 << idx
        for k in blocked:
            blocked[k].append(masks[k])
    for k, masks in blocked.items():
        count = crossing = changed = rich = 0
        for group in range(1, 1 << len(rows)):
            selected = []
            left = group
            while left:
                t = (left & -left).bit_length() - 1
                if masks[t] & group:
                    break
                selected.append(rows[t])
                left &= left - 1
            if left:
                continue
            count += 1
            both = len({a for a, _, _ in selected}) == 2
            rich += both
            if any(i & 1 and j & 2 for _, i, j in selected):
                crossing += 1
                changed += both
            if k in ("switch", "sparse"):
                sides = [[s for s in (1, 2) if all(r[pos] & s for r in selected)]
                         for pos in (1, 2)]
                assert all(sides)
                if both:
                    for x, y in product(*sides):
                        assert x == y
                        # x=0 report at first vertex, y=1 report at second.
                        for bit, i, j in selected:
                            assert (j if bit else i) == x
        if k in ("switch", "bank"):
            assert not changed
        if k == "relaxed":
            assert changed
        print(k, "groups", count, "both words", rich, "cut witnesses", crossing,
              "changed across cut", changed)


def triangle():
    # Vertices 0,1,2 with two-bit labels. The first bit at v is for
    # v -> v+1, the second for v-1 -> v, with indices modulo 3.
    ports = [[1 << (4*v+i) for i in range(4)] for v in range(3)]
    choices = []
    for v in range(3):
        nxt = (v + 1) % 3
        choices.append([0] + [p | q for i, p in enumerate(ports[v])
                              for j, q in enumerate(ports[nxt])
                              if i & 1 != j >> 1])
    assert all(len(c) == 9 for c in choices)
    pairs = [e for opt in choices for e in opt if e]
    # Include same-vertex comparisons in the presence of an extra pair.
    same = [p | q for vertex in ports for p in vertex for q in vertex if p < q]
    replies = 0
    for chosen in product(*choices):
        retained = {e for e in chosen if e} | set(same[::2])
        extra = [0] + [e for e in pairs + same if e not in retained]
        tables = {s: {} for s in (1, 2, 4, 3, 7)}
        for labels in product(*ports):
            occupied = sum(labels)
            banned = [e & ~occupied for e in retained]
            if 0 in banned:
                continue
            # Bit j of the response is the verdict after adding extra[j].
            response = sum(1 << j for j, x in enumerate(extra)
                           if not any(r & x == r for r in banned))
            for inside, table in tables.items():
                crossing = set()
                for v, e in enumerate(chosen):
                    u = (v + 1) % 3
                    if e and (inside >> v ^ inside >> u) & 1:
                        crossing.add(v if inside >> v & 1 else u)
                state = tuple(labels[i] for i in sorted(crossing))
                exterior = sum(p for i, p in enumerate(labels) if not (inside >> i & 1))
                # Responses can depend on row feasibility against the fixed
                # extra ports. Compare only when they are compatible inside.
                interior = occupied ^ exterior
                live = [e & ~interior for e in retained]
                key = state, exterior
                old, seen = table.get(key, (0, 0))
                valid = sum(1 << j for j, x in enumerate(extra)
                            if not any(r & x == r for r in live))
                assert (response ^ old) & valid & seen == 0
                table[key] = old | response, seen | valid
                replies += valid.bit_count()
    print("triangle choices", 9**3, "feasible boundary replies", replies)


def markers():
    # Edges of K4, one bank bit per direction. A bit in positions
    # 2e+i is omitted just when the two reports are i and 1-i.
    count = conflicts = 0
    for labels in range(1 << 12):
        supplied, expected = 0, 0
        for e in range(6):
            a = labels >> (2*e) & 1
            b = labels >> (2*e+1) & 1
            supplied |= (1 << (2*e+1-a)) | (1 << (2*e+b))
            if a != b:
                expected |= 1 << (2*e+a)
        assert supplied ^ 4095 == expected
        for choice in range(64):
            assigned = sum(3 << (2*e) for e in range(6) if choice >> e & 1)
            present = supplied | (4095 ^ assigned)
            assert (not expected or present != 4095) == (
                not (expected & ~assigned) or bool(expected & assigned))
            count += 1
            conflicts += bool(expected & assigned) and bool(expected & ~assigned)
    print("directed allocations", count, "mixed conflicts", conflicts)


if __name__ == "__main__":
    groups()
    triangle()
    markers()
