"""End-to-end tests at factorial capacities. Run python3 -B checks.py."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

from cuts import free_orbit
from exact import path, queries, relabel, write_word
from fidelity import certificate, dimensions, fidelity, digits, choice, spread, evaluate_path
from amplify import seed_perm


def relative(hits, N, M, t, s):
    if s == 0 or s == t:
        assert hits == 0
        return Q(0)
    return Q(hits*N*t, M*2*s*(t-s))-1


def all_local(u):
    plan = fidelity(u)
    v, N, M, _, _, _ = dimensions(u)
    counts = Counter()
    for z, tail in enumerate(permutations(range(3, v+1))):
        w = (1, 2)+tail
        got = queries(v, path(w), fidelity)
        assert got == (u, *plan.pair(z))
        assert queries(v, path((2, 1)+tail), fidelity) is None
        counts[got[1:]] += 1
    unseen = set(range(N))
    assignments = 0
    worst = Q(0)
    while unseen:
        first = min(unseen)
        orbit = {relabel(u, first, p) for p in permutations(range(u))}
        unseen -= orbit
        local = [(x, y, m) for (x, y), m in counts.items() if x in orbit]
        assert all(y in orbit for x, y, _ in local)
        for mask in range(1 << len(orbit)):
            ones = {g for i, g in enumerate(sorted(orbit)) if (mask >> i) & 1}
            hits = sum(m for x, y, m in local if (x in ones) != (y in ones))
            err = relative(hits, N, M, len(orbit), len(ones))
            worst = max(worst, abs(err))
            assignments += 1
    assert worst == certificate(u) < 1
    print(f"u={u}, {M} suffixes and mates, {assignments} orbit tables, worst {worst}")


def free_checks(u):
    plan = fidelity(u)
    v, N, M, full, rest, last = dimensions(u)
    assert not full
    orbit = free_orbit(u)
    t = len(orbit)
    ix = {g: i for i, g in enumerate(orbit)}
    assert len(ix) == t
    edges = []
    for block in range(rest):
        for g in orbit:
            x, y = plan.pair(block*N+g)
            assert x == g
            edges.append((ix[x], ix[y]))
    degrees = Counter(z for x, y in edges if x != y for z in (x, y))
    assert min(degrees.values()) == max(degrees.values()) and len(degrees) == t
    adjacent = {y for x, y in edges if x == 0 and y}
    distant = set(range(1, t))-adjacent-{x for x, y in edges if y == 0}
    balanced = {i for i, p in enumerate(permutations(range(u)))
                if p.index(0) < p.index(1)}
    assert len(balanced) == t//2
    errors = []
    for chosen in ({0}, {0, min(adjacent)}, {0, min(distant)}, balanced):
        hits = sum((x in chosen) != (y in chosen) for x, y in edges)
        err = relative(hits, N, M, t, len(chosen))
        assert 0 < hits and abs(err) <= certificate(u)
        errors.append(float(err))
    print(f"u={u}, t={t}, r={M/N:.6f}, singleton, two pairs, balanced:",
          " ".join(f"{e:+.6f}" for e in errors))


def one_loop(u):
    """Complete truth table test on an orbit with a large stabilizer."""
    layout = fidelity(u)
    _, N, M, full, rest, _ = dimensions(u)
    assert not full and not choice(u, rest)[0]
    orbit = [1 << (u*u-1-i*(u+1)) for i in range(u)]
    weights, plain = Counter(), Counter()
    block = 0
    for q in digits(rest):
        for seed in range(1 << q):
            p = seed_perm(u, q, seed)
            new = spread(u, q, seed)
            for i, g in enumerate(orbit):
                x, y = layout.pair(block*N+g)
                assert x == g and y == relabel(u, g, new)
                weights[i, orbit.index(y)] += 1
                plain[i, p.index(i)] += 1
            block += 1

    def worst(counts):
        err = Q(0)
        for mask in range(1 << u):
            cut = sum(m for (i, j), m in counts.items() if ((mask >> i) ^ (mask >> j)) & 1)
            err = max(err, abs(relative(cut, N, M, u, mask.bit_count())))
        return err

    a, b = worst(plain), worst(weights)
    assert max(a, b) <= certificate(u) < 1
    print(f"u={u}, {1 << u} single-loop tables, plain {float(a):.6f}, spread {float(b):.6f}")


def free_balance(u):
    """Compare the two new labels at the first two positions on the free path orbit."""
    _, N, M, full, rest, _ = dimensions(u)
    assert not full
    # A fixed relabelling reverses the order on inv(p)/binom(u,2) of all pairs.
    def inversions(p):
        return sum(x > y for i, x in enumerate(p) for y in p[i+1:])
    total = sum(inversions(seed_perm(u, q, z)) for q in digits(rest) for z in range(1 << q))
    direct = Q(4*N*total, M*u*(u-1))-1
    twisted = sum(inversions(spread(u, q, z)) for q in digits(rest) for z in range(1 << q))
    twist = Q(4*N*twisted, M*u*(u-1))-1
    if not choice(u, rest)[0]:
        assert max(abs(direct), abs(twist)) <= certificate(u)
    print(f"u={u}, free balanced, plain {float(direct):+.6f}, spread {float(twist):+.6f}")


def boundaries(u):
    plan = fidelity(u)
    v, N, M, full, rest, last = dimensions(u)
    starts = [0, full*N]
    for q in digits(rest):
        starts.append(starts[-1]+(N << q))
    assert starts[-1]+last == M
    for z in {r+o for r in starts+[M] for o in (-1, 0, 1) if 0 <= r+o < M}:
        w = write_word(v, z)
        assert queries(v, path(w), fidelity) == (u, *plan.pair(z))
        assert queries(v, path((2, 1)+w[2:]), fidelity) is None
        if M-last <= z:
            g, h = plan.pair(z)
            assert g == h


def bad_remainder():
    # Illustrative nonfactorial M. All graphs in a loopless orbit have leading bit 0.
    u = 3
    N, t = 1 << (u*u), factorial(u)
    slots = N*t
    M = 3*slots//2
    perms = list(permutations(range(u)))
    selected = free_orbit(u)[0]
    hits = 0
    for rank in range(M):
        g, j = divmod(rank % slots, t)
        hits += (g == selected) != (relabel(u, g, perms[j]) == selected)
    assert relative(hits, N, M, t, 1) == Q(1, 3)


def all_orders():
    v = fidelity(2).vertices
    def flip(u, g):
        assert u == 2
        return g == 1
    accepted = changes = 0
    for w in permutations(range(1, v+1)):
        swap = tuple(3-x if x <= 2 else x for x in w)
        a = evaluate_path(v, path(w), flip)
        b = evaluate_path(v, path(swap), flip)
        if w[:2] != (1, 2):
            assert not a
        accepted += a
        changes += a != b
    assert accepted == 7 and changes == 14
    print(f"u=2 single flip, prefix {accepted}/{factorial(v-2)}, all orders "
          f"accept {accepted}/{factorial(v)}, change {changes}/{factorial(v)}")


def main():
    sizes = [2]
    for u in range(2, 65):
        v, N, M, full, rest, last = dimensions(u)
        assert v > sizes[-1] and 0 < certificate(u) < 1
        assert N*(full+rest)+last == M == factorial(v-2)
        sizes.append(v)
    for v in range(24):
        present = queries(v, path(range(1, v+1)), fidelity) is not None
        assert present == (v in sizes[1:])
    for arcs in ([(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 7)],
                 [(1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (7, 4)],
                 [(i, i+1) for i in range(1, 7)]+[(7, 7)]):
        assert queries(7, arcs, fidelity) is None
    for u in range(2, 16):
        boundaries(u)
    for u in (2, 3):
        all_local(u)
    all_orders()
    bad_remainder()
    for u in (5, 6):
        free_checks(u)
    for u in range(4, 8):
        assert choice(u, dimensions(u)[4])[0]
        print(f"u={u}, all-table bound {float(certificate(u)):.8f}")
    for u in (8, 9, 10, 11):
        one_loop(u)
    for u in (5, 6, 8, 9, 10, 11):
        free_balance(u)


if __name__ == "__main__":
    main()
