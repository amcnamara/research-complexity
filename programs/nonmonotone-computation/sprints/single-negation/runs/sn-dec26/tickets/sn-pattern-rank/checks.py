"""Finite combinatorial checks for the mark rank proof, using only Python 3."""
from collections import Counter
from itertools import combinations, product


def subsets(xs):
    xs = tuple(xs)
    for size in range(len(xs) + 1):
        for sub in combinations(xs, size):
            yield frozenset(sub)


def apart(E, e, f):
    return (e[0], f[1]) not in E and (f[0], e[1]) not in E


def packing(E, edges):
    return all(apart(E, e, f) for e, f in combinations(edges, 2))


def color_edges(E):
    result = {}
    for e in sorted(E):
        blocked = {c for f, c in result.items() if not apart(E, e, f)}
        result[e] = next(c for c in range(len(E)) if c not in blocked)
    degree = max(Counter(e[j] for e in E).most_common(1)[0][1] for j in (0, 1))
    assert max(result.values()) < 2 * degree**2
    return result


def observations(E, colors, D, extra=None):
    # Store the a bit at the low position. Right vertices have offset 3.
    v = [0] * 6
    for i, j in D:
        mask = 2 << colors[i, j]
        v[i] |= mask
        v[3+j] |= mask
    if extra is not None:
        i, j = extra
        v[i] |= 1
        v[3+j] |= 1

    def abg(w):
        a, g = w & 1, int(w >= 2)
        return (a & g, a | g, g)

    obs = [w >> 1 for w in v] + [b for w in v for b in abg(w)]
    guard, high = set(), set()
    u = out = 0
    for i, j in sorted(E):
        meet = v[i] & v[3+j]
        join = v[i] | v[3+j]
        a, b, g = abg(meet)
        obs.extend((a, b, g))
        obs.extend(abg(join))
        f = a | (b & (1-g))
        assert f == meet & 1
        u |= abg(join)[0]
        out |= f
        if g:
            guard.add((i, j))
        if b:
            high.add((i, j))
    target = D if extra is None else D | {extra}
    assert (u, guard, high, out) == (0, D, target, int(extra is not None))
    return obs, v


def ballot_chains():
    patterns = projections = chains = 0
    for E in subsets(product(range(3), repeat=2)):
        if not E:
            continue
        patterns += 1
        colors = color_edges(E)
        base = {D: observations(E, colors, D) for D in subsets(E)}
        projections += len(base)
        for D, (low, _) in base.items():
            for e in E - D:
                high, high_raw = base[D | {e}]
                assert all((x & y) == x for x, y in zip(low, high))
                if all(apart(E, e, f) for f in D):
                    mid, mid_raw = observations(E, colors, D, e)
                    assert all((x & y) == x and (y & z) == y
                               for x, y, z in zip(low, mid, high))
                    assert any((x & y) != x for x, y in zip(mid_raw, high_raw))
                    chains += 1
    print("patterns, rejecting projections, three-point chains:", patterns, projections, chains)


def compare(x, y, q):
    # Evaluate the two-list flag circuit including all physical gates.
    active = [True]
    gates = 0
    for k in reversed(range(q)):
        terms = [flag and x >= (2*j+1) * (1 << k) for j, flag in enumerate(active)]
        goes_right = any(terms)
        goes_left = not goes_right
        gates += len(active) + len(active)-1 + 1 + 2*len(active)
        active = [flag and sign for flag in active for sign in (goes_left, goes_right)]
    last = [flag and y >= j+1 for j, flag in enumerate(active)]
    gates += 2*len(active)
    assert sum(active) == 1 and active[x] and any(last) == (x < y)
    assert gates <= 6*(1 << q) + q
    return any(last)


def all_ranks():
    # Exhaust every table, including jumps and nonzero starts.
    distinct = set()
    counts = Counter()
    for E in subsets(product(range(3), repeat=2)):
        if not 1 <= len(E) <= 3:
            continue
        es = sorted(E)
        rel = tuple(tuple(apart(E, e, f) for f in es) for e in es)
        if rel in distinct:
            continue
        distinct.add(rel)
        sets = list(subsets(es))
        packs = [W for W in sets if packing(E, W)]
        r = max(map(len, packs))
        q = r.bit_length()
        cap = (1 << q) - 1
        steps = [(D, D | {e}, int(all(apart(E, e, f) for f in D)))
                 for D in sets for e in E - D]
        lower = {D: max(len(W) for W in packs if W <= D) for D in sets}
        upper = {D: cap - max(len(W) for W in packs
                              if all(apart(E, e, f) for e in W for f in D)) for D in sets}
        for table in product(range(cap+1), repeat=len(sets)):
            R = dict(zip(sets, table))
            if any(R[D] + delta > R[F] for D, F, delta in steps):
                continue
            counts[cap-r] += 1
            for D in sets:
                assert lower[D] <= R[D] <= upper[D]
                for C in sets:
                    if all(apart(E, e, f) for e in C-D for f in D):
                        assert compare(R[D], R[D | C], q) == bool(C-D)
    assert counts[0] and counts[1]
    print("distinct apart tables, rank counts by slack:", len(distinct), dict(counts))


def double_cover(atoms, conflicts, d):
    private = {((u, i), (u, i)) for u in atoms for i in range(d)}
    return private | {((u, i), (v, j)) for u, v in conflicts
                      for i in range(d) for j in range(d)}


def label_tests():
    cases = pairs = 0
    atoms = range(4)
    for links in subsets(combinations(atoms, 2)):
        both = links | {(v, u) for u, v in links}
        colors = next(c for c in product(range(4), repeat=4)
                      if all(c[i] != c[j] for i, j in both))
        d = max(colors)+1
        E = double_cover(atoms, both, d)

        def label(e):
            return e[0][1] if e[0] == e[1] else colors[e[0][0]]

        for e, f in combinations(E, 2):
            if apart(E, e, f) and label(e) == label(f):
                u, v = e[0][0], f[0][0]
                assert u != v and (u, v) not in both
                pairs += 1
        for S in subsets(atoms):
            copies = {e for e in E if e[0] == e[1] and e[0][0] in S}
            assert len(copies) == d*len(S)
            assert packing(E, copies) == both.isdisjoint(product(S, repeat=2))
        cases += 1
    # Without sufficient copies the crosses really can win.
    F = {(u, v) for u in range(6) for v in range(6) if u != v and
         (u//3 == v//3 or u % 3 == v % 3)}
    assert max(len(S) for S in subsets(range(6)) if F.isdisjoint(product(S, repeat=2))) == 2
    unblown = double_cover(range(6), F, 1)
    cross = {((i, 0), (i+3, 0)) for i in range(3)}
    assert cross <= unblown and packing(unblown, cross)
    print("conflict graphs, same-label apart pairs, one-copy adverse packing:", cases, pairs, len(cross))


def replica_tests():
    cases = 0
    for a, b in product((1, 2, 7, 1024), repeat=2):
        for k in (1, 2, 5, 32, 256, (1 << 127)-1):
            h = 32*k
            alpha = h*(a+b-1)
            for t0 in (alpha+h, 31*alpha+5, 256*alpha):
                for slack in (0, 1, 16*k, h-2):
                    q = max(t0, alpha+slack+1).bit_length()
                    M = (1 << q)-1
                    p = M-alpha-slack
                    assert p > 0 and t0+p <= 2*M
                    assert (alpha+p).bit_length() == q
                    assert M - h*b - p == h*a - h + slack
                    assert M - h*b - p + 1 < h*a <= M
                    cases += 1
    print("replica and slack checks:", cases)


def verifiers():
    # Y checks x0 OR x1, Z checks its complement. Both use an output pin.
    def side(sign):
        return [[{0: 0}, {0: 1}], [{1: 0}, {1: 1}],
                [{0: i, 1: j, 2: int((i | j) == sign)}
                 for i, j in product(range(2), repeat=2)], [{2: 1}]]

    groups = side(1)+side(0)
    atoms = [(i, j) for i, opts in enumerate(groups) for j in range(len(opts))]

    def conflict(u, v):
        i, j = u
        k, l = v
        if (i < 4) != (k < 4):
            return (i < 2 and i+4 == k and j == 1 and l == 0) or (
                k < 2 and k+4 == i and l == 1 and j == 0)
        s, t = groups[i][j], groups[k][l]
        return u != v and (i == k or any(s[b] != t[b] for b in s.keys() & t.keys()))

    F = {(u, v) for u, v in product(atoms, repeat=2) if conflict(u, v)}
    choices = [[None]+[(i, j) for j in range(len(opts))] for i, opts in enumerate(groups)]
    selections = [set(c) - {None} for c in product(*choices)]
    independent = [c for c in selections if F.isdisjoint(product(c, repeat=2))]
    alpha = max(map(len, independent))
    assert alpha == 7 and max(Counter(e[0] for e in F).values()) <= 28
    checks = 0
    for x in product(range(2), repeat=2):
        S = {u for u in atoms if u[0] < 4 and (u[0] >= 2 or u[1] == 0 or x[u[0]])}
        below = max(len(c) for c in independent if c <= S)
        above = max(len(c) for c in independent if c.isdisjoint(S)
                    and F.isdisjoint(product(c, S)))
        assert (below >= 4 if any(x) else above >= 4)
        for d in (32, 33, 64):
            t0 = len(atoms)*d + len(F)*d*d
            for slack in range(d):
                q = max(t0, d*alpha+slack+1).bit_length()
                M = (1 << q)-1
                pads = M - d*alpha-slack
                assert pads >= 1 and (d*alpha+pads).bit_length() == q
                assert t0+pads < 1 << (q+1)
                for extra in range(min(2, d-slack)):
                    lo = d*below + extra
                    hi = M - d*above - (pads-extra)
                    assert lo <= hi
                    assert (lo >= 4*d if any(x) else hi <= 3*d+slack+extra)
                    assert (lo >= 4*d) == (hi >= 4*d) == bool(any(x))
                    checks += 1
    print("two-verifier selections, independent, projected intervals:", len(selections),
          len(independent), checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    label_tests()
    replica_tests()
    verifiers()
    all_ranks()
    ballot_chains()
