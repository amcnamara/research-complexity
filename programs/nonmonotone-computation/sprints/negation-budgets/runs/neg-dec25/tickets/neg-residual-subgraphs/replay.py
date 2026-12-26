"""Finite tests for positive subgraph repair. Python 3.12+, no dependencies."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt, lcm, log, prod

counts = Counter()


def bregman(allowed, n, avoid):
    # Clear every fractional exponent. A zero row permits no permutation.
    d = lcm(*range(1, n+1))
    assert avoid**d <= prod(factorial(r)**(d//r) if r else 0 for r in allowed)


def menus(n):
    N = n*n
    masks = [sum(1 << (n*i+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    pm = [any(x & p == p for p in masks) for x in range(1 << N)]
    for b in range(n+1):
        for x, answer in enumerate(pm):
            g = x.bit_count() >= b
            # At g=0 either illegal reply is possible.
            for fake in (False, True):
                assert (g and (answer if g else fake)) == answer
            counts["low threshold boards"] += 1
    for t in range(1, n+1):
        h = n//2
        low = (1 << h)-1
        family = [((1 << N)-1) ^ sum(low << (n*i+h*j) for i,j in enumerate(word))
                  for word in product(range(2), repeat=t)]
        assert len(family) == 2**t
        # t rows realize every w in [(t-1)h, th-1] in the high regime.
        for mask in family:
            assert mask.bit_count() == N-t*h
        for x, answer in enumerate(pm):
            assert any(pm[x & mask] for mask in family) == answer
            counts["mask menu boards"] += 1

    for holes in range(1 << N):
        dist = Counter((p & holes).bit_count() for p in masks)
        a = holes.bit_count()
        if dist[0]:
            assert log(dist[0]/factorial(n)) <= -a/(2*n)
        allowed = [n-((holes >> (i*n)) & ((1 << n)-1)).bit_count() for i in range(n)]
        bregman(allowed, n, dist[0])
        hist = [sum(freq for hits, freq in dist.items() if hits <= 2*j) for j in range(n+1)]
        for j in range(n):
            assert hist[j]*a <= hist[j+1]*2*n*(j+1)
            if a >= 2*n*(j+1):
                assert hist[0] * 2**j <= hist[j]
        counts["avoidance sets"] += 1


def holes(k, d):
    """Every completion on each of d+1 canonical pinned prefixes."""
    for p in range(max(0, k-7), min(d+1, k-3*d)):
        assert p + 3*d < k
        omega = [tuple(range(p)) + tail for tail in permutations(range(p, k))]
        successes = Counter()
        for i, first, seed in product(range(k), range(2), range(3)):
            def trace(q):
                seen = set()
                v, side = i, first
                for j in range(d):
                    # Every column question stays off the dummy k-1.
                    a = v % k if side else q.index(v % (k-1))
                    seen.add(a)
                    v = a + q[a] + 2*j + seed + 1
                    side = (q[a]+seed) % 2
                return seen

            bad = 0
            for q in omega:
                old = q.index(k-1)
                seen = trace(q)
                if old not in seen:
                    successes[q] += 1
                else:
                    bad += 1
                    for u in set(range(p, k))-seen:
                        r = list(q)
                        r[u], r[old] = r[old], r[u]
                        assert r[:p] == list(q[:p]) and r[u] == k-1
                        assert old in trace(r)
                        counts["hole transfers"] += 1
                counts["adaptive tree walks"] += 1
            assert bad*(k-p-d) <= d*len(omega)
        assert max(successes.values())*(k-p-d) >= 6*k*(k-p-2*d)
        counts["common completion tests"] += 1


def ends(p):
    return {i for i, _ in p}, {j for _, j in p}


def free_cells(D, P):
    rows, cols = ends(P)
    return frozenset((i,j) for i,j in D if i not in rows and j not in cols)


def exposure(n, k):
    """Check (6) by a second enumeration grouped by the revealed pairs."""
    ell = k+1
    f = 10
    v = 2
    m = n-k
    assert (f+v)*comb(m, 1) <= 2*f*comb(m-2, 1)
    board = list(product(range(n), repeat=2))

    @cache
    def D(p):
        # A different forbidden set for each witness. Keep the identity
        # always legal. Only some groups of rows give a witness.
        if not any(i < 2 for i, _ in p):
            return frozenset()
        free = free_cells(board, p)
        shift = sum(i*j+i+3*j for i, j in p) % (n*n)
        ranked = sorted((e for e in free if e[0] != e[1]),
                        key=lambda e: (e[0]*n+e[1]-shift) % (n*n))
        return frozenset(ranked[:f])

    @cache
    def selected(J):
        # Entirely a function of the exposed matching.
        choices = [free_cells(D(p), J) for p in combinations(J,k)]
        return max(choices, key=len)

    fibers = defaultdict(Counter)
    witnesses = 0
    existential = 0
    restricted_good = 0
    for word in permutations(range(n)):
        pi = tuple(enumerate(word))
        edges = frozenset(pi)
        # The assignment is empty at sizes other than k.
        masks = [D(p) for p in combinations(pi,k) if D(p)]
        universal = bool(masks) and all(not edges & mask for mask in masks)
        existential += any(not edges & mask for mask in masks)
        witnesses += universal
        reveals = 0
        for J in combinations(pi,ell):
            residual = selected(J)
            visible = len(residual) >= v
            avoids = not edges & residual
            tab = fibers[J]
            tab["all"] += 1
            tab["avoids"] += avoids
            if visible and universal:
                assert avoids
                tab["good"] += 1
                reveals += 1
        if universal:
            assert 2*reveals >= comb(m,ell-k)
            restricted_good += reveals

    assert 0 < witnesses < existential
    assert len(fibers) == comb(n,ell) * factorial(n)//factorial(n-ell)
    cap_num = 0
    for J, tab in fibers.items():
        assert tab["all"] == factorial(n-ell)
        residual = selected(J)
        if len(residual) >= v:
            rows, cols = ends(J)
            allowed = [sum((i,j) not in residual for j in range(n) if j not in cols)
                       for i in range(n) if i not in rows]
            bregman(allowed, n-ell, tab["avoids"])
            cap_num = max(cap_num, tab["avoids"])
        assert tab["good"] <= tab["avoids"]
    assert sum(tab["good"] for tab in fibers.values()) == restricted_good
    assert witnesses*comb(m,ell-k) <= 2*restricted_good <= 2*len(fibers)*cap_num
    counts["reveal fibers"] += len(fibers)
    counts["reveal pairs"] += factorial(n)*comb(n,ell)
    counts["universal witnesses"] += witnesses
    counts["existential only"] += existential-witnesses


def weak_controls():
    # Forbidden left half on each of three consecutive row pairs.
    # Some block can be avoided, but they cannot all be avoided.
    n = 6
    pairs = range(0, n, 2)
    flags = [[min(p[i:i+2]) >= n//2 for i in pairs] for p in permutations(range(n))]
    assert sum(map(any, flags)) == 432 and not any(map(all, flags))

    # A variable call cannot in general be replaced uniformly by z or 0.
    # y(x) retains all of x iff x_00 is present. z is the constant one.
    b = n*n - 3*n
    def star(x, pm):
        data = x if (0,0) in x else set()
        return len(data) >= b or bool(data and pm)
    pi = {(i,i) for i in range(n)}
    neg = set(product(range(1,n), range(n)))
    assert star(pi, True) and not star(neg, False)
    # At b=n the identity H_*(y,z)=z AND [y=pi] already fails with z=0.
    assert sum((len(pi) >= n, True, False)) >= 2

    # A single column shared by two rows cannot witness both row tests.
    assert all(sum(i in q for i in (0,1)) == 1 for q in ((0,), (1,)))


def parameters():
    # Test exact integer margins at n=2^b. Use 0.69 < ln 2 < 0.70.
    for b in (65536, 131072, 262144):
        n = 1 << b
        for t in (b, 1 << (b//32), (1 << (b//16))*isqrt(b)//16):
            M = min(t, 1 << (b//16))
            # A cap G <= n^3 exp(2t), so h >= 10+10 ln(G)/ln(n).
            h = 40+(30*t+b-1)//b
            d = 2*(h-1)
            k = isqrt(h*M-1)+1
            assert 3*d < k-1 and k**16 <= n
            assert (18*k**4)**10 <= n**3
            ell = isqrt((n*n*k-1)//t)+1
            assert k < ell < n
            delta = Fraction(d, k-2*d)
            s = int((1-delta)*n*t)
            f = s-2*k*n
            v = (n-k-4*ell)*s//(n-k)-2*k*n
            assert 0 < v < f
            assert (f+v)*(n-k)*(n-k-1) <= 2*f*(n-ell)*(n-ell-1)
            # For (1) use a distinct deficit at least 64kn ln n.
            r = 21*k*b//2
            assert r > 10*k*b and 2*n*(r+1) <= 32*k*n*b*69//100 - 2*k*n
            counts["large parameter tuples"] += 1


def path_count(F, n, k):
    """Records are partial matchings in a closed call label.
    Test all ties and all replies with the deliberately small cutoff h=2.
    Only a first singleton attempt can need replies.
    """
    full = set(range(n))

    @cache
    def choices(p):
        if p in F:
            return ()
        return tuple(q-p for q in F if p < q and all(q-{e} not in F for e in q-p))

    def walk(U, V, p=frozenset(), total=0):
        for a in choices(p):
            left, right = ends(a)
            if not (left <= U and right <= V):
                continue
            r, c = ends(p)
            assert not (left & r or right & c)
            if total + len(a) >= 2:
                yield len(r | left), len(c | right), total+len(a)
                continue
            assert len(a) == 1 and not p
            (i,j), = a
            for y in V:
                if y == j:
                    yield from walk(U, V, a, 1)
                else:
                    # Row i got y, so query the old proposed column j too.
                    for x in U-{i}:
                        yield from walk(U, V, frozenset({(i,y), (x,j)}), 1)

    direct = Counter()
    for rows in combinations(full,k):
        for cols in combinations(full,k-1):
            direct.update(walk(set(rows),set(cols)))
            counts["call tree restrictions"] += 1
    predicted = Counter()
    for a,b,j in walk(full,full):
        if a <= k and b <= k-1:
            ways = comb(n-a,k-a)*comb(n-b,k-1-b)
            predicted[a,b,j] += ways
            assert ways*n**(a+b) <= comb(n,k)*comb(n,k-1)*k**(a+b)
            assert a >= j and b >= j
    assert direct == predicted
    counts["call failure paths with ties"] += sum(direct.values())


def labels(sharp, eps_den):
    """Carry zero labels and actual permutation truth tables together.
    Force real closure updates with small-board tolerances.
    """
    n, k = 5, 3
    names = range(n)
    cells = list(product(names, repeat=2))
    perms = [frozenset(enumerate(p)) for p in permutations(names)]
    patterns = [frozenset(zip(x,y)) for j in range(k+1)
                for x in combinations(names,j) for y in permutations(names,j)]
    cylinder = {p:sum(1<<i for i,pi in enumerate(perms) if p <= pi) for p in patterns}
    supersets = defaultdict(set)
    for p in patterns:
        for j in range(len(p)+1):
            for sub in combinations(p,j):
                supersets[frozenset(sub)].add(p)
    full = (1 << len(perms))-1
    error = 0

    def mass(F):
        m = 0
        for p in F:
            m |= cylinder[p]
        return m

    def node(initial, ones):
        nonlocal error
        assert not (mass(initial) & ones & ~error)
        F = set(initial)
        orig = m = mass(F)
        while True:
            before = len(F)
            for p in patterns:
                if p in F:
                    continue
                c = cylinder[p]
                if (c & ~m).bit_count()*eps_den < c.bit_count():
                    m |= c
                    F.update(supersets[p])
                    counts["conditional insertions"] += 1
            if len(F) == before:
                break
        assert m == mass(F)
        error |= m & ~orig
        assert not (m & ones & ~error)
        for p in patterns:
            if p in F:
                assert supersets[p] <= F
            else:
                c = cylinder[p]
                assert (c & ~m).bit_count()*eps_den >= c.bit_count()
        counts["closed nodes"] += 1
        return F, ones

    def both(a,b):
        return node(a[0] | b[0], a[1] & b[1])

    def either(a,b):
        return node(a[0] & b[0], a[1] | b[1])

    def call(data,z):
        nonlocal error
        # Evaluate the gate independently from the labels.
        ones = z[1]
        for e in cells:
            need = cylinder[frozenset({e})]
            assert not (data[e][1] & ~need)
            ones &= data[e][1] | (full ^ need)
        initial = set(z[0])
        large = 0
        any_hit = 0
        for p in patterns:
            omitted = {e for e in cells if p in data[e][0]}
            if sharp:
                if len(omitted) >= 4:
                    initial.add(p)
                    large |= cylinder[p]
                for e in omitted:
                    any_hit |= cylinder[p] & cylinder[frozenset({e})]
            elif p & omitted:
                initial.add(p)
        if sharp:
            error |= large & ~any_hit
            counts["exception incidences"] += (large & ~any_hit).bit_count()
        out = node(initial, ones)
        assert 0 < ones.bit_count() < len(perms)
        counts["accepting call inputs"] += ones.bit_count()
        path_count(out[0], n, k)
        return out

    zero = node(patterns, 0)
    one = node(set(), full)
    x = {}
    for i,j in cells:
        F = {p for p in patterns if any(a == i and b != j for a,b in p)}
        x[i,j] = node(F, cylinder[frozenset({(i,j)})])
    first = call({e: (zero if e[0] == e[1] else x[e]) for e in cells}, one)
    gate = either(first, x[0,0])
    second = call({e: (both(x[e],gate) if e[0] in (0,1) else x[e])
                   for e in cells}, one)
    z = either(second,x[1,1])
    shared = either(first,x[2,2])
    third = call({e: (both(x[e],shared) if e[0] == e[1] else x[e])
                  for e in cells}, z)
    # The last two queries are genuinely different from the fixed first one.
    assert first[1] != second[1] and second[1] != third[1]
    assert not mass(third[0]) & third[1] & ~error
    counts["permutations off union of errors"] += (full & ~error).bit_count()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    weak_controls()
    parameters()
    for n in range(2,5):
        menus(n)
    for k in (7,8,9):
        holes(k,2)
    for n in (6,7):
        exposure(n,n-5)
    for sharp,eps in product((False, True), (8, 40, 5**30)):
        labels(sharp,eps)
    for name, count in sorted(counts.items()):
        print(f"{name}: {count:,}")
