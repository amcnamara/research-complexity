"""Finite checks for the two-interval converse. Run with python3 -B check.py."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import isqrt, prod
from random import Random


def bit(n, k):
    return (n >> k) & 1


def adaptive():
    """Six-bit messages and tables, two variable reads of at most two bits."""
    n = 6
    seen = {}
    multiplicity = Counter()
    choices = defaultdict(set)
    classes = tests = 0
    for m in range(1 << n):
        by_key = defaultdict(list)
        for t in range(1 << n):
            # Two-bit cells. Index 3 denotes a missing read.
            first = t % n
            length = 1 + (first + 1 < n and bit(t, 3))
            x = (m >> first) & ((1 << length) - 1)
            second = (t // 2 + x) % (n + 1)
            other = 0 if second == n else 1 + (second + 1 < n and bit(t, 4))
            y = (m >> second) & ((1 << other) - 1)
            choices[t].add(second)
            report = bit(t, (x + y) % n) ^ (x & 1)
            by_key[first // 2, second // 2, report].append(t)

        for key, tables in by_key.items():
            a, b, report = key
            # A replay with the same two whole windows must give the same
            # class as every completion of the rest of the message.
            u = (m >> (2 * a)) & 15
            v = (m >> (2 * b)) & 15
            assert seen.setdefault((key, u, v), tables) == tables
            multiplicity[key, u, v] += 1
            classes += 1
            for t, t1 in product(tables, repeat=2):
                for x, y in product(range(n), repeat=2):
                    # A joint reader using the whole ordered pair.
                    pair = report ^ (x % 2), report ^ ((x + y) % 2)
                    miss = bit(t ^ t1, x) + bit(t ^ t1, y)
                    err = sum((bit(s, x) ^ pair[0]) + (bit(s, y) ^ pair[1])
                              for s in (t, t1))
                    assert miss <= err
                    tests += 1
    for ((a, b, _), _, _), copies in multiplicity.items():
        union = {i for j in (a, b) for i in range(2*j, min(2*j+4, n))}
        assert copies == 1 << (n-len(union))
    assert all(len(s) >= 2 for s in choices.values())
    print("Adaptive classes, ordered draw and letter checks", classes, tests)


def assignments():
    rng = Random(314159)
    count = exceptional = 0
    for d in (5, 7, 13, 29, 101):
        points = list(product(range(d), repeat=2))
        for j, k in ((1, 2), (1, 3), (2, 3)):
            assert len({((y-j*x) % d, (y-k*x) % d) for x, y in points}) == d*d
        slopes = (1, 2, 3)

        def strip(v, j):
            return j, (v[1] - j*v[0]) % d

        for scheme in range(7):
            pairs = {}
            for v in points:
                if scheme in (0, 1):
                    # Merge two strips of different directions, making one
                    # vertical with no available slope at their intersection.
                    a = (1, 0) if strip(v, 3)[1] == 0 else strip(v, 1)
                    e = {a, strip(v, 2)}
                elif scheme == 2:
                    e = {"global", strip(v, 2)}
                elif scheme == 3:
                    e = {strip(v, 1), strip(v, 2)}
                else:
                    e = {rng.randrange(1 + d // (scheme - 3)) for _ in range(2)}
                pairs[v] = e
            delta = Q(1, 2) if scheme != 1 else Q(1, 3)
            eps = Q(2, d)
            total = Counter(a for e in pairs.values() for a in e)
            light = {v: {a for a in e if total[a] <= eps*d*d} for v, e in pairs.items()}
            freq = Counter((strip(v, j), a) for v in points for j in slopes for a in light[v])
            chosen = Counter()
            bad = 0
            for v in points:
                for j in slopes:
                    if all(freq[strip(v, j), a] <= delta*d for a in light[v]):
                        chosen.update((strip(v, j), a) for a in light[v])
                        break
                else:
                    assert any(sum(freq[strip(v, j), a] > delta*d for j in slopes) >= 2
                               for a in light[v])
                    bad += 1
            assert max(chosen.values(), default=0) <= delta*d
            rhs = 3 * sum((n/(delta*d))**2 for n in total.values() if n <= eps*d*d)
            assert bad <= rhs <= 6*eps*d*d/delta**2
            if scheme == 0:
                assert bad == 1
                if d == 101:
                    assert 6*eps*d*d/delta**2 < d*d
            count += d*d
            exceptional += bad
    for j, a, e in product(range(4), range(2), range(2)):
        w = 2 if j == 3 and a and not e else Q(3, 2) if j == 2 and a else int(j+a > 0)
        assert j+2*a <= 1+2*(w+e)
    print("Vertical assignments, exceptions", count, exceptional)

def energy():
    """All sampled subsets, five overlapping windows and a correlated law."""
    # Hidden states have positive, unequal integer weights.
    states = tuple(x for x in range(64) if x.bit_count() % 2 == 0)
    mu = {x: 1 + (x % 3) for x in states}
    norm = sum(mu.values())
    windows = range(5)
    subsets = range(32)
    layers = (0, 1, 8)
    # Each window occurs at most twice in eight sets. Here p=1/2.
    edges = (3, 3, 12, 20, 8, 16, 0, 0)
    # Keep the two overlapping, unequal pairs and one repeated pair.
    assert all(e.bit_count() <= 2 for e in edges)
    assert all(sum(bit(e, j) for e in edges) <= 2 for j in windows)
    d = len(edges)

    def view(x, mask):
        return x & (mask | (mask << 1))

    # Inclusion weights indexed by the sampled subset.
    weights = {s: [int(e & s == e) << e.bit_count() for e in edges] for s in subsets}
    for j, e in enumerate(edges):
        assert sum(weights[s][j] for s in subsets) == len(subsets)
        for k, e1 in enumerate(edges):
            assert sum(weights[s][j]*weights[s][k] for s in subsets) == (
                len(subsets) << (e & e1).bit_count())

    target = {x: bit(x, 0) ^ (bit(x, 2) & bit(x, 3)) for x in states}

    @cache
    def groups(mask):
        cells = defaultdict(list)
        for x in states:
            cells[view(x, mask)].append(x)
        return tuple(cells.values())

    @cache
    def predict(mask):
        ans = {}
        for cell in groups(mask):
            g = Q(sum(mu[x]*target[x] for x in cell), sum(mu[x] for x in cell))
            ans.update((x, g) for x in cell)
        return ans

    @cache
    def step(mask, extra):
        before = predict(mask | extra)
        signs = {}
        absolute = 0
        for cell in groups(mask | extra):
            row = []
            for j, e in enumerate(edges):
                c = sum(mu[x]*(target[x]-before[x])*outputs[x][j] for x in cell)
                absolute += abs(c)
                row.append((c > 0) - (c < 0))
            signs.update((x, row) for x in cell)
        absolute /= norm*d
        increment = covariance = second = layer_move = Q(0)
        for layer in layers:
            middle = predict(mask | extra | layer)
            layer_move += sum(mu[x]*(middle[x]-before[x])**2 for x in states)
            for s in subsets:
                after = predict(mask | extra | layer | s)
                for x in states:
                    w = sum(c*r*f for c, r, f in zip(signs[x], weights[s], outputs[x]))
                    diff = after[x]-before[x]
                    covariance += mu[x]*w*diff
                    second += mu[x]*w*w
                    increment += mu[x]*diff**2
        mass = norm*len(layers)*len(subsets)
        assert covariance/(mass*d) == absolute
        assert second/(mass*d*d) <= 3
        assert absolute**2 <= second/(mass*d*d) * increment/mass
        assert layer_move/(norm*len(layers)) <= increment/mass
        return absolute, increment/mass, layer_move/(norm*len(layers))

    rounds = 5
    for extra in (0, 8):
        # With extra information the zero-edge functions need not be constant.
        outputs = {x: tuple((view(x, e | extra).bit_count() + j) % 2
                            for j, e in enumerate(edges)) for x in states}
        dist = {0: Q(1)}
        total = gain = drift = Q(0)
        for _ in range(rounds):
            following = defaultdict(Q)
            for mask, prob in dist.items():
                a, b, c = step(mask, extra)
                total += prob*a
                gain += prob*b
                drift += prob*c
                for layer, s in product(layers, subsets):
                    following[mask | layer | s] += prob/(len(layers)*len(subsets))
            assert sum(following.values()) == 1
            dist = following
        last = sum(prob*sum(mu[x]*predict(mask | extra)[x]**2 for x in states)
                   for mask, prob in dist.items())/norm
        first = sum(mu[x]*predict(extra)[x]**2 for x in states)/norm
        assert gain == last-first
        assert 0 < drift <= gain <= 1 and total > 0
        assert (total/rounds)**2 <= 3*gain/rounds
        print("Extra mask, mean absolute covariance, total gain", extra, total/rounds, gain)
    print("Exact conditional sampling cases",
          step.cache_info().currsize*len(states)*len(subsets)*len(layers))

def triangles():
    """All pairs of equal-size strata with three equiprobable atoms each."""
    scale = 10**10

    @cache
    def lower(q):
        return Q(isqrt((q.numerator*scale**2)//q.denominator), scale)

    def stats(outcomes):
        return tuple(Q(sum(x & mask == mask for x in outcomes), 3)
                     for mask in (1, 2, 4, 6, 7))

    strata = [stats(t) for t in combinations_with_replacement(range(8), 3)]
    count = fail = 0
    for a, b in product(strata, repeat=2):
        v, f, g, _, hit = ((x+y)/2 for x, y in zip(a, b))
        err = Q(0)
        for w, j, k, c, r in (a, b):
            assert r*r <= w*c
            err += (lower(abs(w-v)) + lower(abs(c-j*k)))/2
        if hit**2 > v*f*g:
            assert hit <= lower(v*f*g) + err
            fail += 1
        count += 1
    assert 0 < fail < count
    print("Conditional triangles, failures with no error terms", count, fail)


@cache
def powers(p, twice_w):
    """Enclose p^(1/w) by rationals. Covers w=2 and w=3/2."""
    q = p**2
    scale = 10**12
    lo, hi = 0, scale
    while hi-lo > 1:
        mid = (lo+hi)//2
        if Q(mid, scale)**twice_w <= q:
            lo = mid
        else:
            hi = mid
    return Q(lo, scale), Q(hi, scale)


def entropy():
    # The intersection of two or three lists of size two on four
    # letters may be any one- or two-element set. Use three messages.
    options = [u for u in range(1, 16) if u.bit_count() <= 2]
    tested = omitted = 0
    for sets in product(options, repeat=3):
        # Strictly positive counts on the indicated support.
        cells = {(i, m): 1+(i+2*m) % 3 for i, m in product(range(4), range(3))
                 if bit(sets[m], i)}
        size = sum(cells.values())
        rows = Counter()
        cols = Counter()
        for (i, m), c in cells.items():
            rows[i] += c
            cols[m] += c
        p = {i: Q(sum(cols[m] for m in range(3) if bit(sets[m], i)), size)
             for i in range(4)}
        # Exponentiate after multiplying by the total mass.
        info = prod(Q(c*size, rows[i]*cols[m])**c for (i, m), c in cells.items())
        bias = prod(Q(4*c, size)**c for c in rows.values())
        support = prod(p[i]**(-c) for i, c in rows.items())
        assert info >= support >= 1
        for a in (3, 4):
            lo, hi = (sum(powers(v, a)[k] for v in p.values())/4 for k in (0, 1))
            # If the normalized powered law is exactly the observed
            # letter distribution, log-sum is equality. Detect it without roots.
            ratios = {Q(c, size)**a / p[i]**2 for i, c in rows.items()}
            if len(ratios) != 1:
                assert support**2 * bias**a * lo**(a*size) >= 1
            assert info**2 * bias**a * hi**(a*size) >= 1
            if info**2 * hi**(a*size) < 1:
                omitted += 1
            tested += 1
    assert 0 < omitted < tested
    print("Entropy cases, failures if bias is omitted", tested, omitted)


if __name__ == "__main__":
    adaptive()
    assignments()
    energy()
    triangles()
    entropy()
