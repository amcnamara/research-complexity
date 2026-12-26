"""Check the comparison on finite examples. Exact masses, floating logarithms."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, exp, floor, fsum, log


TOL = 1e-10


def near(x, y):
    assert abs(x-y) < TOL, (x, y)


@cache
def binom(s, t):
    return tuple(comb(s, y)*t**y*(1-t)**(s-y) for y in range(s+1))


@cache
def div(s, t, a, q):
    p0, p1 = binom(s, t), binom(s+a, q)
    return fsum(float(p) * log(p/p1[y]) for y, p in enumerate(p0))


def row_grid():
    count = 0
    for k in (2, 5, 12, 24):
        for r in sorted({1, 2, k//2, k}):
            rho = F(r, k)
            for s in range(k+1):
                mass = {a: F(comb(s, a)*comb(k-s, r-a), comb(k, r))
                        for a in range(min(r, s)+1)}
                assert sum(mass.values()) == 1
                assert sum(a*w for a, w in mass.items()) == s*rho
                assert sum((a-s*rho)**2*w for a, w in mass.items()) <= s*rho
                for t in (F(1, 10), F(1, 2), F(9, 10)):
                    q = t / (1+rho)
                    cost = 0
                    for a, w in mass.items():
                        d = div(s, t, a, q)
                        cost += float(w)*d
                        if s:
                            p = s*t/(s+a)
                            matched = div(s, t, a, p)
                            assert matched <= log((1-p)/(1-t)) + TOL
                            shift = float(p)*log(p/q) + float(1-p)*log((1-p)/(1-q))
                            near(d, matched+(s+a)*shift)
                            bound = t/(1-t) * (a+(a-rho*s)**2)/(s+a)
                            assert d <= float(bound) + TOL
                        count += 1
                    assert cost <= float(2*t*rho/(1-t)) + TOL
    centered = div(128, F(1, 2), 64, F(1, 3))
    plain = div(128, F(1, 2), 64, F(1, 2))
    assert centered < 1 < plain
    print(f"row checks={count} full mask centered={centered:.6f} unchanged={plain:.6f}")


# Four marks in three occupied cells, each of size two. Repeated sites are allowed.
CELLS = (0, 0, 1, 2)
X = tuple(product(range(2), repeat=len(CELLS)))
ALL = set(product(range(3), range(2)))


def mask(h):
    if not h:
        return {(0, 0), (1, 0), (2, 0)}
    if len(h) == 1:
        if h[0] == 0:
            return {(0, 0), (0, 1), (1, 1)}
        if h[0] == 1:
            return {(0, 1), (1, 0), (2, 1)}
        if h[0] == 2:
            return ALL
    if len(h) == 2 and h[-1] == 0:
        return {(0, 1), (2, 1)}
    return None


@cache
def leaves(sites, theta):
    """Recompute the whole stopped record distribution for either channel."""
    out = {}

    def visit(h, prob):
        pool = mask(h)
        if pool is None:
            out[h] = prob
            return
        for y, a in enumerate(binom(sum(z in pool for z in sites), theta)):
            visit(h+(y,), prob*a)

    visit((), F(1))
    assert sum(out.values()) == 1
    return out


def compare(t, r):
    k = len(CELLS)
    rho = F(r, k)
    q = t/(1+rho)
    choices = tuple(combinations(range(k), r))
    sites = {x: tuple(zip(CELLS, x)) for x in X}
    law = {x: leaves(sites[x], t) for x in X}
    mix = defaultdict(F)
    for dist in law.values():
        for h, mass in dist.items():
            mix[h] += mass / len(X)
    assert {len(h) for h in mix} == {1, 2, 3}
    rows = sum(len(h)*m for h, m in mix.items())
    joint = addr = full_info = likelihood = aligned = 0.0
    normalized = F(0)
    for h, pz in mix.items():
        post = {x: d[h]/(len(X)*pz) for x, d in law.items() if h in d}
        assert sum(post.values()) == 1
        full_info += fsum(float(pz*u)*log(u*len(X)) for u in post.values())
        for j in choices:
            lab = tuple(CELLS[i] for i in j)
            sub = defaultdict(F)
            for x, u in post.items():
                sub[tuple(x[i] for i in j)] += u
            for x, u in post.items():
                pxjz = pz*u/len(choices)
                original = law[x][h]
                same = tuple(sites[x][i] for i in j)
                aligned += float(pxjz)*log(original/leaves(sites[x]+same, q)[h])
                for w, v in sub.items():
                    other = leaves(sites[x]+tuple(zip(lab, w)), q)[h]
                    capital_p = pxjz*v
                    capital_q = other/(len(X)*len(choices)*2**r)
                    normalized += capital_p
                    joint += float(capital_p)*log(capital_p/capital_q)
                    addr += float(capital_p)*log(v*2**r)
                    likelihood += float(capital_p)*log(original/other)
    assert normalized == 1
    near(joint, addr+likelihood)
    assert addr <= float(rho)*full_info + TOL
    assert likelihood <= aligned + TOL
    assert aligned <= float(2*t*rho*rows/(1-t)) + TOL
    upper = float(rho*rows/(1-t))*(1-log(1-t)+2*float(t))
    assert joint <= upper + TOL
    print(f"theta={t} r={r} leaves={len(mix)} EN={float(rows):.5f} "
          f"KL={joint:.6f} address={addr:.6f} path={likelihood:.6f} "
          f"aligned={aligned:.6f}")


def promoted_sets():
    """Enumerate cell labels only. No physical layout needed for this symmetry."""
    labels = tuple(range(10))
    trials = events = pairs = 0
    for r in (1, 2, 3):
        records = defaultdict(Counter)
        for double in labels:
            for singles in combinations([i for i in labels if i != double], 3):
                original = (double, double) + singles
                for j in combinations(range(5), r):
                    added = tuple(original[i] for i in j)
                    d = frozenset(i for i in added if i != double)
                    aug = Counter(original+added)
                    hist = tuple(aug[i] for i in labels)
                    records[hist, len(d)][d] += 1
                    trials += 1
        good = total = 0
        for (hist, u), dist in records.items():
            eligible = {i for i, a in enumerate(hist) if a == 2}
            assert all(d <= eligible for d in dist)
            assert len(dist) == comb(len(eligible), u)
            assert len(set(dist.values())) == 1
            events += 1
            total += sum(dist.values())
            if 3*u >= r:
                good += sum(dist.values())
            for d in dist:
                for alt in dist:
                    # On the union d minus alt, promoted singles differ by one each.
                    assert sum((hist[i]-(i in alt)) - (hist[i]-(i in d))
                               for i in d-alt) == len(d-alt)
                    pairs += 1
        assert F(good, total) >= F(2, 5)
    print(f"label choices={trials} conditional classes={events} promoted pairs={pairs}")


def pilot_grid():
    """Evaluate the pilot conditioning and integer tails with the exact channel."""
    checks = 0
    for t in (F(1, 4), F(1, 2), F(3, 4)):
        for s in range(7):
            for length in (1, 2, 4, 8):
                bad = F(0)
                for hits, prob in enumerate(binom(s*length, t)):
                    reps = length+hits
                    assert length <= reps <= (s+1)*length
                    errors = Counter()
                    for y, p in enumerate(binom(s*reps, t)):
                        z = floor(y/(t*reps) + F(1, 2))
                        errors[abs(z-s)] += p
                    assert sum(errors.values()) == 1
                    if s == 0:
                        assert errors == {0: 1}
                    elif hits < t*s*length/2:
                        bad += prob
                        assert max(errors) <= 1+s/t
                    else:
                        tail = F(0)
                        for j in range(max(errors), 0, -1):
                            tail += errors[j]
                            bound = 2*exp(-float(t*t*reps*j*j/(2*s)))
                            assert float(tail) <= bound + TOL
                            assert bound <= 2*exp(-float(t**3*length*j*j/4)) + TOL
                            checks += 1
                assert float(bad) <= exp(-float(t*s*length/8)) + TOL
    print(f"fresh integer tail checks={checks}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    row_grid()
    for theta in (F(1, 5), F(1, 2), F(4, 5)):
        for size in (1, 2, 3):
            compare(theta, size)
    promoted_sets()
    pilot_grid()
