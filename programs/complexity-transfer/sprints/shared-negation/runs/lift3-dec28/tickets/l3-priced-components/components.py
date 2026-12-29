"""Test projection, component arithmetic and binary terminal decisions."""

from itertools import product


def span(cols):
    out = {0}
    for a in cols:
        out |= {x ^ a for x in out}
    return out


def rank(cols):
    return len(span(cols)).bit_length()-1


def components(vertices, edges):
    sets = [{i} for i in vertices]
    for i, j in edges:
        if i in vertices and j in vertices:
            a = next(s for s in sets if i in s)
            b = next(s for s in sets if j in s)
            if a != b:
                sets.remove(b)
                a.update(b)
    return sets


def quotient(cols, base):
    sub = span(cols[i] for i in base)
    return lambda x: min(x ^ v for v in sub)


def basic(cols, indices):
    # Store the representation of each spanned vector by basis indices.
    reps = {0: 0}
    pivots = set()
    for i in indices:
        if cols[i] not in reps:
            reps.update({x ^ cols[i]: s | (1 << i) for x, s in reps.items()})
            pivots.add(i)
    edges = [(i, j) for i in indices for j in pivots if reps[cols[i]] >> j & 1]
    return pivots, reps, components(set(indices), edges)


def terminal(cols, allowed, pivots, reps, blocks, target):
    if target not in reps:
        return False
    for block in blocks:
        wanted = reps[target] & sum(1 << i for i in block & pivots)
        possible = span(reps[cols[i]] for i in (block-pivots) & allowed)
        permitted = sum(1 << i for i in block & pivots & allowed)
        if not any((wanted ^ s) & ~permitted == 0 for s in possible):
            return False
    return True


def check():
    cuts = pieces = tests = 0
    # B, A, C, D have respectively 2, 1, 2, 2 positions.
    for a, d, e in product(range(4), range(16), range(16)):
        m = [1, 2, a, 4, 8, d, e]
        active = {0, 1, 2}
        full = span(m[i] for i in active)
        edges = [(i, j) for i in (0, 1) for j in (5, 6) if m[j] >> i & 1]
        if a == 3:
            edges.append((0, 1))
        if d & e & 12:
            edges.append((5, 6))
        for mask in range(128):
            erased = {i for i in range(7) if mask >> i & 1}
            core = erased & {0, 1, 5, 6}
            largest = max((len(s) for s in components(core, edges)), default=0)
            proj = quotient(m, active-erased)
            c = list(map(proj, m))
            cuts += 1
            for order in (sorted(erased), sorted(erased, reverse=True)):
                piv, coords, blocks = basic(c, order)
                for block in blocks:
                    assert rank(c[i] for i in block-piv) <= 2*largest
                    pieces += 1
                if (17*mask+a+d+3*e) % 127 == 0:
                    for t in range(16):
                        assert terminal(c, active, piv, coords, blocks, proj(t)) == (t in full)
                        tests += 1
    print(cuts, "mixed restrictions,", pieces, "components,", tests, "target tests")


if __name__ == "__main__":
    check()
