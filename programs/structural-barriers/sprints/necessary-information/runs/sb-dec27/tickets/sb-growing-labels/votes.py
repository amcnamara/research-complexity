"""Finite checks for the list test, hash repair and projected answers."""

from itertools import combinations, product

from check import height


def dot(x, z):
    return (x & z).bit_count() % 2


def check_gates():
    # Every system on 4 suppliers meeting condition (3) at eta=1.
    # Use the exact uniform list. Give the observer all 4 possible labels.
    valid = cases = repairs = checks = 0
    pos = [0b0001, 0b0010, 0b0100, 0b1000]
    cols = [m for m in range(1, 16) if m.bit_count() >= 2]
    # If suppliers U all miss E, then E lies inside their common complement.
    systems = []
    for mask in range(1, 1 << len(cols)):
        fam = [s for j, s in enumerate(cols) if (mask >> j) & 1]
        if all(u.bit_count() * 2**height([s for s in fam if not s & u]) <= 4
               for u in range(1, 16)):
            systems.append(fam)
    tables = list(product(range(2), repeat=4))
    by_label = []
    for h in product(range(4), repeat=4):
        vote = {}
        for s in cols:
            legal = []
            for t in tables:
                bits = [t[l] for l in h]
                values = {a for a, p in zip(bits, pos) if p & s}
                if len(values) == 1:
                    legal.append((t, values.pop(), 1 <= sum(bits) <= 3))
            vote[s] = legal
        by_label.append((h, vote))
    for fam in systems:
        valid += 1
        # Use the first admissible position for the public block.
        blocks = {s: (s & -s).bit_length() - 1 for s in fam}
        for h, vote in by_label:
            cases += 1
            bad = [s for s in fam if any(v[2] for v in vote[s])]
            active = sorted({blocks[s] for s in bad})
            assert len(active) <= height(bad)
            # Enumerate a hash with the smallest possible range on this input.
            width = max(1, len(active))
            f = next(f for f in product(range(width), repeat=4)
                     if len({f[j] for j in active}) == len(active))
            code = [0] * width
            for j in active:
                code[f[j]] = h[j]
            for s in fam:
                for t, truth, repair in vote[s]:
                    if repair:
                        out = t[code[f[blocks[s]]]]
                        repairs += 1
                    else:
                        out = int(sum(t[l] for l in h) > 3)
                    assert out == truth
                    checks += 1
    print(f"votes: {valid} systems, {cases} labelings, {checks} answers, {repairs} repairs")


def check_projection():
    # n=3. Use all projected patterns instead of sampling 8r of them.
    # The test reader tries every coefficient and is never told the basis.
    forms = range(1, 8)
    vecs = range(8)
    supports = {z: [x for x in vecs if dot(x, z)] for z in forms}
    assert all(set(supports[z]) & set(supports[w]) for z in forms for w in forms)
    checks = repairs = 0
    tables = list(product((0, 1), repeat=4))
    for h in product(range(4), repeat=8):
        for t in tables:
            vals = tuple(t[l] for l in h)
            constant = {z: vals[u[0]] for z, u in supports.items()
                        if all(vals[x] == vals[u[0]] for x in u)}
            if 2 <= sum(vals) <= 6:
                assert len(set(constant.values())) <= 1
                out = next(iter(constant.values()), 0)
                repairs += len(constant)
            else:
                out = int(sum(vals) > 6)
            assert all(out == truth for truth in constant.values())
            checks += len(constant)
    print(f"projected reader: {checks} answers, {repairs} undecided by votes")


def check_lower():
    # n=3, p=1, d=2, K=16. Greedy packing and all first maps.
    sets = []
    for s in combinations(range(16), 4):
        if all(len(set(s).intersection(t)) < 2 for t in sets):
            sets.append(s)
    maps = checks = 0
    for a in product((0, 1), repeat=8):
        majority = int(sum(a) > 4)
        cell = [x for x in range(8) if a[x] == majority]
        for i, j in combinations(range(1, 8), 2):
            v = [dot(i, x) + 2*dot(j, x) for x in range(8)]
            if all(any(dot(c, v[x]) for x in cell) for c in (1, 2, 3)):
                break
        else:
            raise AssertionError("no projection for the largest class")
        maps += 1
        for s, t in combinations(sets, 2):
            assert any(not {s[u] for u in v if dot(c, u)}.intersection(t)
                       for c in (1, 2, 3))
            checks += 1
    print(f"packing: {maps} first maps, {len(sets)} sets, {checks} disjoint-image pairs")


if __name__ == "__main__":
    check_gates()
    check_projection()
    check_lower()
