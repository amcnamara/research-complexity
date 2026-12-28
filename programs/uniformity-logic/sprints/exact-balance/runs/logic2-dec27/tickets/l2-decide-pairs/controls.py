"""Structural tests on finite label sets, integer fields and supplied samples."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, isqrt


def subsets(n, cap):
    for size in range(cap+1):
        for indices in combinations(range(n), size):
            yield set(indices)


def affine(i, x, q):
    return (i % q + (i // q)*x) % q


def populations(S, maps):
    return [{j for j in S if any(k != j and f[j] == f[k] for k in S)}
            for f in maps]


def singleton(S, f, bits):
    """Make both signs of every signature bit and read occupied singles."""
    answer = set()
    for bucket in set(f):
        occupied = [[any(f[i] == bucket and (i >> j) & 1 == bit for i in S)
                     for bit in (0, 1)] for j in range(bits)]
        if all(sum(pair) == 1 for pair in occupied):
            answer.add(sum(pair[1] << j for j, pair in enumerate(occupied)))
    return answer


def trials(q, m, W, N):
    b = (q+m-1)//m
    repeats = W//(q*b)
    assert q*q >= N and repeats
    for i in range(N):
        entry = []
        for j, x in product(range(repeats), range(q)):
            y = affine(i, x, q)
            z = (j*q+x)*b + y//m
            c = y % m
            assert z < W and c < m
            assert divmod(z//b, q) == (j, x) and (z % b)*m + c == y
            P = {k for k in range(N) if affine(k, x, q) == y}
            entry.append((z, c, P))
        assert len({z for z, _, _ in entry}) == len(entry)
        yield entry


def booleans():
    # Each map gets two tables. Ten trials per label, one bad common
    # position. Every outsider in a light map survives at most 4+1 hits.
    N, h, d, q, cap, E = 12, 3, 4, 5, 2, 1
    maps = [[affine(i, x, q) for i in range(N)] for x in range(h)]
    pools = list(trials(q, 2, 32, N))
    totals = Counter()
    overloads = Counter()
    for S in subsets(N, d):
        Y = populations(S, maps)
        A = [singleton(S, f, 4) for f in maps]
        assert A == [S-y for y in Y]
        chosen = max(range(h), key=lambda j: len(A[j]))
        assert len(Y[chosen]) == min(map(len, Y)) <= cap
        totals["caps"] += len(Y[chosen]) == cap
        totals["hidden"] += bool(set.intersection(*Y))
        global_upper = set(range(N))
        for g, y in enumerate(Y):
            lower, upper = set(), set()
            for i, cells in enumerate(pools):
                hits = sum(bool(P & y) for _, _, P in cells)
                if 2*(hits-E) > len(cells):
                    lower.add(i)
                if 2*(hits+E) > len(cells):
                    upper.add(i)
            assert y <= lower <= upper
            if len(y) <= cap:
                assert y == upper
            overloads[g] += len(lower-y)
            global_upper &= A[g] | upper
        assert global_upper == S
        totals["supports"] += 1
    assert all(overloads[g] > 0 for g in range(h))
    print("Boolean supports, cap attained, hidden, forced local extras per map",
          totals["supports"], totals["caps"], totals["hidden"], list(overloads.values()))


def mixed():
    # The clean replies can choose all intermediate values against the
    # label under test. With N=14 the sharp finite calculation fits at
    # equality in the outsider vote threshold even though (11) is loose.
    N, h, d, q, E = 14, 4, 5, 7, 1
    maps = [[affine(i, x, q) for i in range(N)] for x in range(h)]
    pools = list(trials(q, 3, 48, N))
    totals = Counter()
    for S in subsets(N, d):
        Y = populations(S, maps)
        H = set.intersection(*Y)
        C = sum(map(len, Y))
        totals["supports"] += 1
        totals["hidden"] += bool(H)
        for i, cells in enumerate(pools):
            V = [sum(bool(P & y) for y in Y) for _, _, P in cells]
            totals["middle"] += sum(h < 4*v and v < h for v in V)
            totals["quarter"] += V.count(1)
            if i in H:
                assert min(V) == h and 2*(len(V)-E) > len(V)
            if i in S:
                continue
            # Maximize positives at every non-forced cell. Charging the
            # worst E positions is exact by injectivity of the offsets.
            potential = sum(4*v > h for v in V)
            assert sum(V) <= 2*C
            assert 2*(potential+E) <= len(V)
            totals["ties"] += 2*(potential+E) == len(V)
            totals["plain"] += 2*sum(bool(P & S) for _, _, P in cells) > len(V)
    assert all(totals[key] for key in ("hidden", "middle", "quarter", "ties", "plain"))
    print("mixed supports, hidden, free incidences, quarter, ties, plain majorities",
          *(totals[k] for k in ("supports", "hidden", "middle", "quarter", "ties", "plain")))

    # Concentrate all allowed edits in a common set of offsets. Take an
    # absent column, one positive slope and three repetitions of their
    # unique collision. Overwrite every report at all three of its hits.
    q, M, W = 29, 6, 448
    columns = list(trials(q, M, W, 2*q))
    bad = {z for z, _, P in columns[0] if q in P}
    assert len(bad) == 3
    losses = [sum(z in bad for z, _, _ in cells) for cells in columns]
    assert max(losses) == 3 and sum(losses) > 3
    assert min(len(cells) for cells in columns) >= 8*len(bad)
    print("overwritten positions, affected incidences, maximum per label",
          len(bad), sum(losses), max(losses))
    # Give the hidden label q a different partner on every map.
    # Turn every residual reply to zero, then to one at the three
    # positions where the absent 0 and q agree. On singleton reports
    # flip every bit at those very same positions in all tables.
    maps = [[affine(i, y, q) for i in range(2*q)] for y in range(1, 5)]
    S = {q, 1, 2, 3, 4}
    Y = populations(S, maps)
    assert Y == [{q, y} for y in range(1, 5)]
    T = 8
    A, ordinal, flips = set(), 0, 0
    for f in maps:
        for bucket in range(q):
            sides = []
            for j in range(6):
                answer = []
                for bit in (0, 1):
                    clean = any(f[i] == bucket and (i >> j) & 1 == bit for i in S)
                    table, offset = divmod(ordinal, W//T)
                    assert table < 26
                    edited = sum(z in bad for z in range(T*offset, T*offset+T))
                    flips += edited
                    answer.append(2*(T-edited if clean else edited) > T)
                    assert answer[-1] == clean
                    ordinal += 1
                sides.append(answer)
            if all(sum(pair) == 1 for pair in sides):
                A.add(sum(pair[1] << j for j, pair in enumerate(sides)))
    assert A == S-{q} and flips >= 24*len(bad)
    cases = 0
    for edited, free in product((False, True), repeat=2):
        Z = set()
        for i, cells in enumerate(columns):
            yes = 0
            for z, _, P in cells:
                V = sum(bool(P & y) for y in Y)
                yes += edited if z in bad else (V == h or (4*V > h and free))
            if 2*yes > len(cells):
                Z.add(i)
        assert q in Z and A | Z == S
        cases += 1
    print("singleton cells changed and joint decodings", flips, cases)


def event_checks():
    # There is no two-label positive certificate for the returned bit
    # with a lone center and a different possible partner in each map.
    G = [[0 if i == partner else i for i in range(5)] for partner in range(1, 5)]
    def votes(S):
        return sum(0 in y for y in populations(S, G))
    assert votes(set(range(5))) == 4
    assert max(votes(S) for S in subsets(5, 2)) == 1
    # Shared sample indices. Two high labels can occupy different sets
    # of 8 out of 12 indices, with only four indices in common.
    before = set(range(8))
    after = set(range(4, 12))
    low = set(range(4))
    assert len(before) == len(after) == 8 and len(low) == 4
    assert len(before & after) < 7 <= min(len(before), len(after))
    assert len(low) < 7
    # Exhaust all 32 supports on 4 map indices x 60 equally weighted
    # seeds. Each label can flip on one of the 60 seeds (1/(12N)).
    # Compare the entire existential event for every subset of first labels.
    cases = boundary = 0
    universe = list(subsets(5, 5))
    for S in universe:
        ideal = populations(S, G)
        for P in universe:
            full = sum(bool(P & y) for y in ideal)
            changed = 0
            for j in range(5):
                changed += sum(bool(P & y) for y in populations(S ^ {j}, G))
            observed = 55*full + changed
            assert abs(observed-60*full) <= 20
            if full <= 1:
                assert 3*observed <= 240
            if full == 4:
                assert 3*observed >= 480
            cases += 1
            boundary += full == 1
    # At 1/4 ideal mass, a full extra 1/12 can put the actual
    # fraction exactly on the forced low endpoint.
    assert 3*(60+20) == 240
    print("common-seed perturbations, ideal quarter", cases, boundary)


def product_mod(x, y, F, p):
    """Dense arithmetic with tiny polynomials in ascending order."""
    r = len(x)
    z = [0]*(2*r-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            z[i+j] += a*b
    for j in reversed(range(r, 2*r-1)):
        for i, c in enumerate(F):
            z[j-r+i] -= c*z[j]
    return tuple(a % p for a in z[:r])


def at(poly, x, p):
    return sum(c*x**i for i, c in enumerate(poly)) % p


def maps():
    # The first monic irreducible in degree 3 has no field root.
    p, h, r, J, L = 17, 16, 3, 2, 2
    F = next(a + (1,) for a in product(range(p), repeat=r)
             if all(at(a + (1,), x, p) for x in range(p)))
    # Include low and quadratic terms, and both signs on some lines.
    labels = [(a, b, c) for c in (0, 1) for b in (0, 1, 2) for a in (0, 1, 2)]
    remainders = [(f, product_mod(f, f, F, p)) for f in labels]
    family = [[tuple(at(poly, x, p) for poly in pair) for pair in remainders]
              for x in range(h)]
    # Check that powering before evaluation is affected by reduction.
    assert any(b != a*a % p for table in family for a, b in table)
    assert all(sum(f[i] == f[j] for f in family) < r
               for i, j in combinations(range(len(labels)), 2))
    delta = (r-1)*(J-1)*L
    tests = maxloss = maxload = 0
    for S in subsets(len(labels), J**L):
        loss = h*len(S) - sum(len({f[i] for i in S}) for f in family)
        load = sum(map(len, populations(S, family)))
        assert load <= 2*loss <= 2*delta*len(S)
        maxloss, maxload = max(maxloss, loss), max(maxload, load)
        tests += 1
    assert maxloss
    print("cubic field, sets, maximum repeats and load", F, tests, maxloss, maxload)


def width_test():
    # An explicit family with one distinct partner at each map through
    # each chosen center. We use simple private buckets to test the last
    # certificate-union argument independently of the polynomial estimates.
    h, E, r = 16, 2, 2
    N = (E+1)*(h+1)
    centers = [i*(h+1) for i in range(E+1)]
    G = [list(range(N)) for _ in range(h)]
    for i in centers:
        for y, f in enumerate(G):
            f[i+1+y] = i
    stars = [set(range(i, i+h+1)) for i in centers]
    assert all(sum(f[i] == f[j] for f in G) <= r-1
               for i, j in combinations(range(N), 2))
    for i, S in zip(centers, stars):
        assert all(i in y for y in populations(S, G))
    # Use E+1 different positions for each center, so even discarding
    # E per input leaves a fresh one; the pools are singletons.
    for j in range(E+1):
        positions = set(range(j*(E+1), (j+1)*(E+1)))
        assert all(positions - set(bad) for bad in combinations(range((E+1)**2), E))
    certs = [[{i, j} for j in S-{i}] for i, S in zip(centers, stars)]
    cases = 0
    for selected in product(*certs):
        T = set.union(*selected)
        assert len(T) == 2*(E+1)
        Y = populations(T, G)
        assert all(4*sum(i in y for y in Y) <= h for i in centers)
        cases += 1
    # Count the global heavy incidences directly and by chunk charges
    # on an unbalanced example at a smaller numerical cutoff.
    cap, threshold = 9, 12
    unbalanced = [list(G[0]), list(G[1]), list(G[2])]
    for t, f in enumerate(unbalanced):
        for j in range(6+3*t, 24+4*t):
            f[j] = 0
    cost = sum(sum(n for n in Counter(f).values() if n > threshold)
               for f in unbalanced)
    chunks = [set(range(i, min(i+cap, N))) for i in range(0, N, cap)]
    singles = sum(sum(n > threshold for n in Counter(f).values())
                  for f in unbalanced)*len(chunks)
    load = sum(sum(map(len, populations(S, unbalanced))) for S in chunks)
    assert 0 < cost <= singles+load
    print("unions of positive pairs, heavy incidences and upper charge", cases, cost,
          singles+load)


def first_prime(lower):
    return next(x for x in range(lower+1, 2*lower+1)
                if all(x % t for t in range(2, isqrt(x)+1)))


def singles():
    # A cell has three label events and one constant event. Its answer
    # before errors is the gap bit for the mass of the occupied union.
    for w in (3, 4):
        cells = conflicts = ties = strict_misses = weak_misses = 0
        for base, *events in product(range(1 << w), repeat=4):
            X = [base | a for a in events]
            strict = {i for i, a in enumerate(X) if 3*a.bit_count() > w}
            weak = {i for i, a in enumerate(X) if 3*a.bit_count() >= w}
            names = [X.index(a) for a in X]
            sides = [{i for i in weak if (names[i] >> j) & 1 == b}
                     for j in range(2) for b in (0, 1)]
            cells += 1
            for B in subsets(3, 2):
                union = base
                for j in B:
                    union |= X[j]
                if 3*union.bit_count() > w:
                    continue
                for i in set(range(3))-B:
                    if 3*(union | X[i]).bit_count() < 2*w:
                        continue
                    conflicts += 1
                    ties += 3*X[i].bit_count() == w
                    strict_misses += not (i in strict and not B & strict)
                    weak_misses += not (i in weak and not B & weak)
                    assert any(i in P and not B & P for P in sides)
        assert conflicts and ((not (ties or strict_misses or weak_misses)) if w == 4
                              else (ties and strict_misses and weak_misses))
        print("population, cells, conflicts, ties, strict and weak misses",
              w, cells, conflicts, ties, strict_misses, weak_misses)
    # Label 0 as a color means a small event. Relabeling covers arbitrary
    # orders, since we take every assignment of colors to the five places.
    tests = twice = pairs = 0
    for color in product(range(4), repeat=5):
        def available(i, B):
            seen = {color[j] for j in B if color[j]}
            return color[i] != 0 and color[i] not in seen and len(seen) <= 1
        charges = sum(available(i, range(i)) for i in range(5))
        assert charges <= 2
        twice += charges == 2
        assert sum(available(i, set(range(5))-{i}) for i in range(5)) <= 2
        for B in subsets(5, 4):
            for i in set(range(5))-B:
                tests += 1
                if not available(i, B) and available(i, []):
                    if all(available(i, [j]) for j in B):
                        assert any(not available(i, z) for z in combinations(B, 2))
                        pairs += 1
    assert pairs and twice
    for d in range(1, 251):
        assert sum(i//2 for i in range(d)) == (d-1)**2//4
    print("color tests, twice charged orders, two required blockers", tests, twice, pairs)


def parameters():
    gamma, sigma, eta = Q(49, 100), Q(1, 8), Q(1, 2)
    a, L, u, beta = Q(3, 125), 24, Q(13, 25), Q(1, 32)
    chi = (1+sigma)/2
    kappa = Q(5627, 10000)
    v = Q(5624, 10000)
    assert 1-2*gamma < sigma < 1-gamma
    assert chi/L < a < min(sigma, Q(1, 2), (sigma+gamma)/(L+1))
    assert chi == Q(9, 16) and chi < kappa < (chi+a)*L/(L+1) == Q(3519, 6250)
    assert max(sigma, kappa+kappa/L-a, 1-gamma+a) < v < chi
    assert 1-gamma < u < 1+sigma-(L+1)*a
    assert sigma+beta+a < 2*eta/5 and eta+gamma < 1
    # (7) for one possible separate-layout proof at the same kappa.
    finite_a = Q(1, 100)
    assert kappa+2*finite_a < sigma+gamma and 2*kappa-finite_a < 1+sigma
    D, r = ceil(1/v), ceil(1/a)
    for n in (8, 13, 17, 21, 25, 29):
        h = 2**ceil(a*n)
        q = first_prime(2**ceil(v*n))
        p = first_prime(h)
        assert q**D >= 2**n and p**r >= 2**n
        assert q <= 2**(ceil(v*n)+1) and h < p <= 2*h
    # At larger scales use only integer powers and rigorous worst endpoints
    # of the prime intervals. No gigantic array or search for large primes.
    failures = []
    for n in (100, 1000, 10000, 100000, 250000):
        h = 2**ceil(a*n)
        J = 2**ceil(kappa*n/L)
        top = 2**(ceil(v*n)+1)
        W, M = 8*2**n, 2**(ceil(sigma*n)-1)
        T, E = 2**int(u*n), 2**ceil((1-gamma)*(n+3))
        delta, d = (r-1)*(J-1)*L, 2**ceil(kappa*n)
        checks = (
            T > 2*E and 2*n*h*(2*h)**L*T <= M*W,
            2*top**2 <= M*W and M*W >= 32*top*E,
            64*D*d*delta <= h*(top//2),
            128*delta <= h and (E+1)*h < min(top//2, d//2),
        )
        failures.append((n, sum(not b for b in checks)))
    assert failures[0][1] and not failures[-1][1]
    print("failed sufficient arithmetic checks by block exponent", failures)
    for f, g in ((1, 2), (1, 8), (3, 5)):
        for i in range(4096):
            x = (i+1)**(f+g)
            H = 2**((x.bit_length()-1)//g)
            assert H**g <= x < (2*H)**g
    for c in (1, 3, 11):
        easy = {2*c*(t+1)**2 for t in range(256)}
        for n in range(65536):
            u, rem = divmod(n, 2*c)
            assert (n in easy) == (rem == 0 and u > 0 and isqrt(u)**2 == u)


if __name__ == "__main__":
    booleans()
    mixed()
    event_checks()
    maps()
    width_test()
    singles()
    parameters()
