"""Independent finite controls for the comparison only. Run without -O."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def bits(vs):
    return sum(1 << i for i in set(vs))


def count(G, E):
    return sum(E & e == e for e in G)


def seed(m, k, c):
    out = set()
    for coeff in product(range(m), repeat=c):
        E = bits(sum(a*i**d for d, a in enumerate(coeff)) % m for i in range(1, k+1))
        if E.bit_count() >= (k+1)//2:
            out.add(E)
    return {e for e in out if not any(s != e and s & e == s for s in out)}


def cube():
    # Each slot other than the last is a quota-one complete triple star.
    # The last mixes edges of sizes 2, 3 and 4, including nested ones.
    m, k = 17, 6
    terms = seed(m, k, 2)
    target = (1 << k) - 1
    assert len(terms) == 136 and target in terms
    words = range(1 << m)

    def table(minima):
        T = bytearray(1 << m)
        for v in minima:
            T[v] = 1
        for j in range(m):
            v = 1 << j
            for E in words:
                if E & v:
                    T[E] |= T[E ^ v]
        return T

    h, g = table(terms), table(terms - {target})
    assert all(g[E] <= h[E] for E in words)
    P = [E for E in words if h[E] and not g[E]]
    N = [E for E in words if not h[E]]
    assert (len(P), len(N)) == (140, 69582)
    answers = {10: [], 11: []}
    for j in range(3):
        pair = {2*j, 2*j+1}
        core = bits(pair)
        visible = 31 & ~core
        # 11 edges on the target. Another ten avoid point five,
        # and the final pair uses five and six.
        G = {core | bits(s) for d in range(3)
             for s in combinations(set(range(k)) - pair, d)}
        G |= {64 | bits(s) for d in (1, 2) for s in combinations(range(4), d)}
        G.add(96)
        assert len(G) == 22 and count(G, target) == 11
        assert {e.bit_count() for e in G} == {2, 3, 4}

        def accepts(E, quota):
            raw = E & ~core if E.bit_count() >= 3 else 0
            return h[raw] or (raw & visible == visible and count(G, E) >= quota)

        for b in answers:
            assert all(accepts(E, b) for E in P)
            answers[b].append({E for E in N if accepts(E, b)})
    for b, sets in answers.items():
        common = set.intersection(*sets)
        assert all(sets)
        assert all(E & 127 == 95 for E in common)
        assert len(common) == (111 if b == 10 else 0)
        print("cube", b, len(P), len(N), [len(v) for v in sets], len(common))


def matching():
    # Vertices are paired uniformly, leaving one unmatched. Each pair
    # is a separate slot, completed to triples by every outside vertex.
    m, k = 101, 10
    first = Fraction(comb(k, 2), m)
    second = first + Fraction(6*comb(k, 4), m*(m-2))
    coupled_lower = first**2/second
    independent_upper = first*2*k/m
    assert independent_upper < coupled_lower
    print("matching over random pairings", independent_upper, coupled_lower)

    # A fixed matching from consecutive squares of the nonzero residues
    # on the first half, followed by the remaining points in order.
    points = [i*i % m for i in range(1, (m+1)//2)]
    points += sorted(set(range(m))-set(points))
    assert len(set(points)) == len(points) == m
    mate = {x: y for a, b in zip(points[::2], points[1::2])
            for x, y in ((a, b), (b, a))}
    top = comb(m, k)
    independent = coupled = 0
    for a in range(1, m):
        for b in range(m):
            W = {(a*i+b) % m for i in range(k)}
            danger = sum(mate.get(x) in W for x in W)
            assert danger % 2 == 0
            independent += top - comb(m-danger, k)
            coupled += bool(danger)
    independent = Fraction(independent, m*(m-1)*top)
    coupled = Fraction(coupled, m*(m-1))
    assert independent <= independent_upper < coupled
    print("fixed matching", independent, coupled)


def steps(G, m, r, D):
    # Miniature scale only. Stop once at most D^r edges remain or no core qualifies.
    H = set(G)
    trace = []
    while len(H) > D**r:
        heavy = []
        for size in reversed(range(1, r)):
            for s in combinations(range(m), size):
                core = bits(s)
                link = {e ^ core for e in H if e & core == core}
                if len(link)*D**size > len(H):
                    heavy.append((len(link), -core, link))
            if heavy:
                break
        if not heavy:
            break
        d, neg, link = max(heavy)
        core = -neg
        assert all(D*sum((e >> v) & 1 for e in link) < d for v in range(m))
        assert len(link) == sum(e & core == core for e in H)
        trace.append((core, H, link))
        H = {e for e in H if e & core != core}
    return trace, H


def conditional():
    # Check the exact mean in (8) and the squared influence budget
    # on every exposure of a mixed family avoiding the last point.
    m, r, D = 11, 4, 2
    F = {1 | bits(s) for d in (1, 2, 3) for s in combinations(range(1, 10), d)
         if d < 3 or 1 in s}
    Q = len(F)
    degrees = [sum((e >> i) & 1 for e in F) for i in range(m)]
    A = bits(i for i, d in enumerate(degrees) if D*d > Q)
    assert 0 < A.bit_count() <= r*D and A < 1 << (m-1)
    assert D*sum(d*d for d in degrees if D*d <= Q) <= r*Q*Q
    groups = defaultdict(list)
    for R in range(1 << m):
        groups[R & A].append(count(F, R))
    # u = 1/2. Compute the expectation with denominator 2^r.
    success = tail = 0
    b = (Q-1)//(4 << r)
    assert b > 0
    for S, counts in groups.items():
        mu = sum(1 << (r - (e & ~A).bit_count()) for e in F if (e & A) & ~S == 0)
        assert mu*len(counts) == (sum(counts) << r)
        if 2*mu >= Q:
            success += 1
            for c in counts:
                if (c << (r+2)) < 4*mu-Q:
                    tail += 1
                else:
                    assert c >= b
    assert (success << (r+1)) >= len(groups)
    print("exposure", Q, A.bit_count(), success, len(groups), b, tail)

def adaptive():
    from functools import lru_cache
    m = 11
    Y = bits((i-3)**2 % m for i in range(1, 7))
    # Y has repetitions. Permit every minimal qualifying image plus Y.
    terms = seed(m, 6, 3)
    assert Y.bit_count() == 4 and len(terms) == 110
    rows = [(R, [W for W in terms | {Y} if not W & ~(R | Y) and W & ~R])
            for R in range(1 << m)]
    maps = []
    for a in range(1, m):
        for b in range(m):
            table = [0]*(1 << m)
            for v in range(1, 1 << m):
                bit = v & -v
                table[v] = table[v ^ bit] | 1 << ((a*(bit.bit_length()-1)+b) % m)
            maps.append(table)

    def pair(a, b):
        return {bits((a, b, i)) for i in range(m)}

    def star(p):
        return {bits((p, a, b)) for a, b in combinations([2, 3, 5, 6, 7, 8, 9, 10], 2)}

    def counts(G):
        return [count(G, E) for E in range(1 << m)]

    families = {
        "matching": pair(0, 1) | pair(2, 3) | pair(4, 5),
        "hub": pair(0, 1) | pair(0, 2) | pair(0, 3),
        "chain": pair(0, 1) | pair(1, 2) | pair(2, 3),
        "inside": pair(0, 1) | star(1),
        "outside": pair(0, 1) | star(4),
    }
    for name, G in families.items():
        tr, T = steps(G, m, 3, 2)
        assert len(T) <= 8
        # Use the integer consequences of (7) with u = 9/10.
        # Exhaust all backgrounds as inputs, without probability weights.
        stages = [(s, counts(H), counts(L), 729*len(L)//2000) for s, H, L in tr]
        groups = [s for s, *_ in stages if s.bit_count() >= 2]
        singles = [(s, level) for s, _, _, level in stages if s.bit_count() == 1]
        first, quota = singles[0] if singles else (0, 0)
        assert bool(singles) == (name in ("inside", "outside"))
        if singles:
            assert len(tr) == 2 and tr[0][0] == 3 and tr[1][0] == first
            assert all(e & first for e in tr[1][1]) and not T
            # The outside point still occurs as one of the nine leaves.
            assert sum(not (e & first) for e in G) == (0 if name == "inside" else 9)
        off = counts([e for e in G if not e & first])
        end = counts(T)
        active = bits(i for i in range(m) if any((1 << i) & e for e in T))
        region = active
        for s in groups:
            region |= s
        hits = counts(G)
        local = reserved = falls = unguarded = 0

        @lru_cache(None)
        def check(E, R):
            nonlocal local, reserved, falls, unguarded
            if not hits[E]:
                return 0
            ok = all(pre[E] <= lev <= pay[R] for _, pre, pay, lev in stages)
            score = 0
            holes = E & ~R
            while holes:
                x = holes & -holes
                holes ^= x
                n = hits[R | (E ^ x)]
                score += max(0, hits[E]-n)
                if not ok:
                    continue
                collision = any(E & s == s and x & s for s in groups) or (x & active and end[E])
                if collision:
                    assert x & region and (E & region).bit_count() >= 2
                for b in range(1, hits[E]+1):
                    if x != first and off[E] < b <= quota:
                        reserved += 1
                        assert n >= b
                    force = first == x and b <= quota
                    if force and off[R] < b:
                        continue
                    if not collision:
                        local += 1
                        assert n >= b
                    if n < b:
                        falls += 1
                        assert collision
                    if first and x != first and b <= quota and n < b:
                        # A residual-only rule would wrongly discard past groups.
                        unguarded += 1
                        assert off[E] >= b
            return score

        fixed = best = 0
        for R, allowed in rows:
            peak = 0
            for W in allowed:
                score = sum(check(phi[W], phi[R]) for phi in maps)
                if W == Y:
                    fixed += score
                peak = max(peak, score)
            best += peak
        # The local statistics count distinct (E, R, deletion, quota)
        # tuples. The scores above count with full map multiplicities.
        print(name, fixed, best, local, reserved, falls, unguarded)
        assert best >= fixed > 0 and local > 0
        if name == "inside":
            assert reserved > 0 and falls == unguarded == 0
        elif name == "outside":
            assert reserved > 0 and falls >= unguarded > 0
        else:
            assert falls > 0
        check.cache_clear()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are needed for this replay")
    cube()
    matching()
    conditional()
    adaptive()
