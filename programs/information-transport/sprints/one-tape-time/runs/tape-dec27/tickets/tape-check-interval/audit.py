"""Finite checks of the two interval arguments. Run with assertions enabled."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import ceil

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def restrict(law, sites):
    return {a: v for a, v in law.items() if a[0] in sites and v}


def mass(law, sites):
    return sum(restrict(law, sites).values(), Q(0))


def error(u, v):
    # All single-atom indicators on the line times {0,1}, constant 1,
    # and a fractional test depending on both position and outcome.
    diff = {a: u.get(a, 0) - v.get(a, 0) for a in u.keys() | v.keys()}
    test = sum(d * Q(1 + ((2*x + o) % 5), 6) for (x, o), d in diff.items())
    return max(abs(test), abs(sum(diff.values())), max(map(abs, diff.values()), default=0))


def coefficients_check(line, labels, mu, coeff):
    """Check both far-side identities on atoms and count domination failures."""
    failures = set()
    for x in line:
        for q in labels:
            law = mu[x, q]
            assert all(y in line and o in (0, 1) and v > 0 for (y, o), v in law.items())
            assert mass(law, line) <= 1
            for z in line:
                if x == z:
                    continue
                weights = coeff(x, q, z)
                assert len(weights) == len(labels) and min(weights) >= 0 and sum(weights) <= 1
                for y in line:
                    for o in (0, 1):
                        rhs = sum(w * mu[z, j].get((y, o), 0) for j, w in enumerate(weights))
                        lhs = law.get((y, o), 0)
                        if (y >= z if x < z else y <= z):
                            assert lhs == rhs
                        if lhs < rhs:
                            failures.add((x, q, z, y, o))
    return failures


def counts(I, labels, mu, eta, directional):
    return [sum(mass(mu[z, j], side if directional else I) > eta
                for z, side in ((I[i-1], I[:i]), (I[i], I[i:])) for j in labels)
            for i in range(1, len(I))]


def split(layer, witness, unit, hull):
    """Quantile marks for a hull layer, greedy packing for a sweep block."""
    pieces, buf, total = [], (), Q(0)
    for y in layer:
        val = mass(witness, (y,))
        mark = (total + val) // unit > total // unit if hull else val > unit
        if buf and (mark or (not hull and total + val > unit)):
            pieces.append(buf)
            buf = ()
            if not hull:
                total = Q(0)
        if mark:
            pieces.append((y,))
        else:
            buf += (y,)
        if hull or not mark:
            total += val
    if buf:
        pieces.append(buf)
    assert sum(pieces, ()) == layer
    assert all(len(J) == 1 or mass(witness, J) <= unit for J in pieces)
    assert len(pieces) <= 2 + ceil(2 / unit)
    return pieces


def regions(I, P, t, labels, mu, eta, hull):
    """Return piece horizons and the destinations to approximate for each."""
    spans = []
    for k, x in enumerate(I):
        for q in labels:
            law = mu[x, q]
            for l, y in enumerate(I):
                if x != y and mass(law, I[l:] if x < y else I[:l+1]) > 2 * eta:
                    spans.append((x, y, law))
    if hull:
        root, = P
        layers = [((root,), {}, 0)]
        H = [(root,)]
        for i in range(t):
            for right in (False, True):
                old = H[i][-1 if right else 0]
                candidates = [(y, law) for x, y, law in spans
                              if x in H[i] and (y > old if right else y < old)]
                if candidates:
                    y, law = (max if right else min)(candidates, key=lambda pair: pair[0])
                    layer = range(old+1, y+1) if right else range(y, old)
                    layers.append((tuple(layer), law, i+1))
            H.append(tuple(sorted(y for L, _, _ in layers for y in L)))
        birth = {J: i for L, law, i in layers for J in split(L, law, eta**2, True)}
        ports = {}
        for J, i in birth.items():
            ports[J] = []
            if i < t:
                left = tuple(y for y in H[i+1] if y < J[0])
                right = tuple(y for y in H[i+1] if y > J[-1])
                if left:
                    ports[J].append((left[-1], left))
                if right:
                    ports[J].append((right[0], right))
        return {J: t-i for J, i in birth.items()}, ports

    blocks, rest = [], I
    while rest:
        a = rest[0]
        choices = [(max(x, y), law) for x, y, law in spans if min(x, y) <= a <= max(x, y)]
        b, witness = max(choices, default=(a, {}), key=lambda pair: pair[0])
        n = b - a + 1
        blocks.append((rest[:n], witness))
        rest = rest[n:]
    index = {y: i for i, (block, _) in enumerate(blocks) for y in block}
    assert all(abs(index[x] - index[y]) <= 1 for x, y, _ in spans)
    steps = {i: min(abs(i-index[x]) for x in P) for i in range(len(blocks))}
    block_id = {J: i for i, (L, law) in enumerate(blocks) if steps[i] <= t
                for J in split(L, law, eta**2, False)}
    ports = {J: [(K[0] if J[-1] < K[0] else K[-1], K)
                 for K, k in block_id.items() if J != K and abs(i-k) <= 1]
             for J, i in block_id.items()}
    return {J: t-steps[i] for J, i in block_id.items()}, ports


def replay(line, labels, mu, coeff, eta, interval, seeds, horizon, hull):
    def cap(I):
        return max(counts(I, labels, mu, eta, hull), default=0)

    with localcontext() as ctx:
        ctx.prec = 50
        test_count = 2 * len(line) + 2 if line else 1
        size = Decimal(4 * test_count).ln() * eta.denominator**2 / (2 * eta.numerator**2)
        assert abs(size - round(size)) > Decimal("1e-12")
        m = ceil(size)

    stats = Counter()

    def empirical(law):
        M = sum(law.values(), Q(0))
        if not M:
            return {}
        # Floor successive cumulative counts and check the resulting list.
        # The proof uses probabilistic existence, not this rounding rule.
        result, prefix, n = {}, Q(0), 0
        for a, v in sorted(law.items()):
            prefix += v
            end = (m * prefix) // M
            if end > n:
                result[a] = M * Q(end-n, m)
            n = end
        assert n == m and sum(result.values()) == M
        assert error(result, law) <= eta * M
        stats["lists"] += 1
        stats["rounded"] += result != law
        return result

    def visit(I, P, t, r):
        assert P <= set(I) and cap(I) <= r
        A = 1 + (2*t+1) * (2+ceil(2/eta**2)) * 2*len(labels)*m
        h, nu = {}, {}
        if not P or not t or not r or len(I) == 1:
            h = dict.fromkeys(P, t)
            if t:
                nu = {(x, q): restrict(mu[x, q], (x,)) for x in P for q in labels}
        elif hull and len(P) > 1:
            for p in sorted(P):
                sub, laws = visit(I, {p}, t, r)
                for x, rank in sub.items():
                    stats["overlap"] += x in h
                    if h.get(x, -1) < rank:
                        h[x] = rank
                        if rank:
                            for q in labels:
                                nu[x, q] = laws[x, q]
        else:
            levels, ports = regions(I, P, t, labels, mu, eta, hull)
            sites = set().union(*levels)
            assert len(sites) == sum(map(len, levels)) and P <= sites <= set(I)
            Qsites, lists = set(P), {}
            targets = {pair for links in ports.values() for pair in links} if hull else {
                (z, J) for J in levels for z in (J[0], J[-1])}
            for z, D in targets:
                for j in labels:
                    law = empirical(restrict(mu[z, j], D))
                    lists[z, D, j] = law
                    for y, _ in law:
                        stats["repeat"] += y in Qsites
                        Qsites.add(y)
            assert Qsites <= sites and len(Qsites) <= len(P)*A
            for J, level in levels.items():
                assert cap(J) < r
                stats["long"] += len(J) > 1
                sub, laws = visit(J, Qsites.intersection(J), level, r-1)
                h.update(sub)
                nu.update(laws)
            for J, links in ports.items():
                for x in set(J).intersection(h):
                    if not h[x]:
                        continue
                    for q in labels:
                        covered, outer = set(J), {}
                        for z, D in links:
                            assert not covered.intersection(D)
                            covered.update(D)
                            for j, w in enumerate(coeff(x, q, z)):
                                if w:
                                    for a, val in lists[z, D, j].items():
                                        outer[a] = outer.get(a, 0) + w * val
                        law = mu[x, q]
                        other = restrict(law, covered.difference(J))
                        assert sum(outer.values()) == sum(other.values())
                        assert error(outer, other) <= eta * sum(other.values())
                        outside = set(I) - covered
                        assert mass(law, {y for y in outside if y < x}) <= 2 * eta
                        assert mass(law, {y for y in outside if y > x}) <= 2 * eta
                        stats["tail"] += mass(law, outside) > 0
                        assert not outer.keys() & nu[x, q].keys()
                        nu[x, q] = nu[x, q] | outer

        assert P <= h.keys() <= set(I) and len(h) <= len(P) * A**r
        assert all(h[x] == t for x in P)
        for x, rank in h.items():
            assert 0 <= rank <= t
            if rank:
                for q in labels:
                    out = nu[x, q]
                    ref = restrict(mu[x, q], I)
                    assert all(v > 0 and (y, o) in ref and h[y] >= rank-1
                               for (y, o), v in out.items())
                    assert sum(out.values()) <= sum(ref.values()) <= 1
                    assert error(out, ref) <= (2+5*r) * eta
                    stats["rows"] += 1
        return h, nu

    ranks, _ = visit(interval, seeds, horizon, cap(interval))
    return stats, len(ranks)


def walk(n, mode):
    # Stop with probability 1/3, move each way with probability 1/3,
    # and be killed upon leaving the line. Check the first-step equations.
    D = [1, 3]
    for _ in range(2, n+1):
        D.append(3 * D[-1] - D[-2])
    G = {(x, y): Q(D[min(x, y)] * D[n-1-max(x, y)], D[n])
         for x in range(n) for y in range(n)}
    for (x, y), v in G.items():
        assert 3*v == int(x == y) + G.get((x-1, y), 0) + G.get((x+1, y), 0)

    def coeff(x, q, z):
        hit = Q(D[x], D[z]) if x < z else Q(D[n-1-x], D[n-1-z])
        if mode == "refresh":
            return (hit/2, hit/2)
        return (0, hit) if q else (1, 0)

    mu = {}
    for x in range(n):
        if mode == "refresh":
            # A move refreshes the label uniformly. Immediate stops retain it.
            for q in (0, 1):
                mu[x, q] = {(y, o): G[x, y]/2 + (x == y)*Q(1 if o == q else -1, 6)
                            for y in range(n) for o in (0, 1)}
        else:
            # A second law with disjoint outcomes has heavy endpoints and tiny interior atoms.
            mu[x, 0] = {(y, 0): Q(2, 5) if y in (0, n-1) else Q(1, 10000)
                        for y in range(n)}
            mu[x, 1] = {(y, 1): G[x, y] for y in range(n)}
    return mu, coeff


def control():
    # One right-going label with a return atom and one stationary label.
    line, labels, eta = tuple(range(5)), range(2), Q(1, 8)
    mu = {}
    for x in line:
        mu[x, 0] = {(4, 0): Q(1, 2)}
        if x >= 2:
            mu[x, 0][x-1, 0] = Q(1, 2)
        mu[x, 1] = {(x, 0): Q(1)}

    def coeff(x, q, z):
        if q:
            return (0, 0)
        if x < z:
            return (1, 0)
        return (0, Q(1, 2) if x == z+1 and x >= 2 else 0)

    assert (0, 0, 3, 2, 0) in coefficients_check(line, labels, mu, coeff)
    J = (1, 2, 3)
    assert mass(mu[0, 0], J) == 0
    for directional, before, after in [(False, [4]*4, [3, 4]), (True, [3, 3, 4, 4], [2, 3])]:
        assert counts(line, labels, mu, eta, directional) == before
        assert counts(J, labels, mu, eta, directional) == after
    # The greedy partition can actually produce the larger piece (0,1,2,3).
    sweep, _ = regions(line, {0}, 3, labels, mu, eta, False)
    K = (0, 1, 2, 3)
    assert K in sweep and mass(mu[0, 0], K) == 0
    assert counts(K, labels, mu, eta, False) == [2, 3, 4]
    assert counts(K, labels, mu, eta, True) == [2, 2, 3]
    replay(line, labels, mu, coeff, eta, line, {0}, 3, True)
    print("Control outside domination: whole counts 2,3,4 and directional counts 2,2,3 on K")


def main():
    totals = {False: Counter(), True: Counter()}

    def check(name, n, W, mu, coeff, eta, I, P, t):
        line, labels = tuple(range(n)), range(W)
        assert not coefficients_check(line, labels, mu, coeff)
        sizes = []
        for hull in totals:
            stats, size = replay(line, labels, mu, coeff, eta, I, P, t, hull)
            sizes.append(size)
            totals[hull].update(stats)
        print(name, "retained (sweep, hull)", *sizes, "of", len(I))

    check("empty", 0, 1, {}, None, Q(1, 8), (), set(), 1)
    check("singleton", 1, 1, {(0, 0): {(0, 0): Q(1)}}, None, Q(1, 9), (0,), {0}, 3)
    line = tuple(range(9))
    for name, weights, P, t in [
        ("zero", [0]*9, {2, 4}, 2),
        ("eta", [1]*8+[0], {0, 2}, 3),
        ("twice eta", [0, 1, 1]+[0]*4+[7]*2, {0}, 2),
        ("quantile ties", [9, 1, 0, 1, 2, 0, 1, 0, 21], {0, 8}, 3),
        ("no seeds", [3]*9, set(), 4),
        ("no steps", [3]*9, {2, 7}, 0),
    ]:
        law = {(y, y % 2): Q(w, 64) for y, w in enumerate(weights) if w}
        check(name, 9, 1, {(x, 0): law for x in line}, lambda x, q, z: (1,),
              Q(1, 8), line, P, t)
    check("refreshed walk", 15, 2, *walk(15, "refresh"), Q(1, 24),
          tuple(range(1, 14)), {5, 8}, 2)
    check("nested", 13, 2, *walk(13, "nested"), Q(1, 24),
          tuple(range(13)), {0, 12}, 3)
    for hull, stats in totals.items():
        assert all(stats[k] for k in ("rows", "tail", "long", "rounded", "repeat"))
        if hull:
            assert stats["overlap"]
        print("hull" if hull else "sweep", sorted(stats.items()))
    control()


if __name__ == "__main__":
    main()
