"""Small finite checks of the structural identities. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, perm


def sets(n, a):
    return list(map(frozenset, combinations(range(n), a)))


def placements(z, n, a, s, t):
    m = n-a
    r, f = s*t, m-s*t
    c0, c1 = z-r+f*r, a+(z-a-r)*z
    windows = 0
    for u in range(z*z+1):
        for v in range(u, z*z+1):
            fits = [c for c in range(c0, c1+1) if u <= c+r and c+r*m <= v]
            criterion = v-u >= r*(m-1) and v >= z+f*r+r*(m-1) and u <= a+r+(z-a-r)*z
            assert bool(fits) == criterion
            if fits:
                assert fits[0] == max(c0, u-r)
                windows += 1
            if z == n and v-u >= 3*n*(a+r+1):
                assert fits
    # Rows 0..a-1 anchored, then r active rows, f reserve rows and z-n final rows.
    base = {(i, i) for i in range(a)} | {(i, i) for i in range(n, z)}
    base.update((a+r+i, a+j) for i in range(f) for j in range(i, i+r+1))
    extra = {(i, j) for i in range(a+r, z) for j in range(z)} - base
    assert len(base) == c0 and len(base)+len(extra) == c1
    # A single canonical completion uses only the fixed base at every filler count.
    injections = negatives = 0
    for image in permutations(range(a, n), r):
        endpoints = list(range(a))+list(image)+sorted(set(range(a, n))-set(image))+list(range(n, z))
        assert set(endpoints) == set(range(z))
        witness = set(enumerate(endpoints))
        dense = {(i, j) for i in range(a, a+r) for j in range(a, n)}
        assert witness <= base | dense
        for b in range(t):
            offset = b*s
            free = set(range(a, n)) - set(image[:offset])
            panel = range(a+offset, a+offset+s)
            new = set(zip(panel, image[offset:offset+s]))
            before = dense.copy()
            dense = {edge for edge in before if edge[0] not in panel} | new
            test = dense.copy()
            dense = {(i, j) for i, j in dense if i < a+offset+s or j not in image[:offset+s]}
            assert dense <= test <= before and witness <= base | dense
            assert r <= len(dense) <= len(test) <= r*m
            injections += 1
            # At the same history confine two panel rows to a single column.
            for pair in combinations(panel, 2):
                for column in free:
                    negative = {(i, j) for i, j in before if i not in pair or j == column}
                    assert r <= len(negative) <= r*m
                    big = negative | base | extra
                    restricted = set(pair) | set(range(a))
                    neighbors = {j for i, j in big if i in restricted}
                    assert len(neighbors)+1 == len(restricted)
                    negatives += 1
    return windows, injections, negatives


def long_intervals():
    # Use a side at which (15) is nonvacuous.
    z, a, r = 16, 2, 2
    m, f = z-a, z-a-r
    c0, c1 = z-r+f*r, a+(z-a-r)*z
    count = 0
    for u in range(z*z+1):
        for v in range(u+3*z*(a+r+1), z*z+1):
            c = max(c0, u-r)
            assert c0 <= c <= c1 and u <= c+r and c+r*m <= v
            count += 1
    assert count > 0
    return count


def scattered():
    # Enumerate every g-separated descending list of length 2t in I_t.
    z, n, a, s, t, h = 15, 8, 2, 2, 2, 2
    m, r, g = n-a, s*t, 2*s*n
    f = m-r
    c0, c1 = z-r+f*r, a+(z-a-r)*z
    low, high = c0+r*m, c1+r
    slack = high-low-(2*t-1)*g
    assert slack >= 1
    base = {(i, i) for i in range(a)} | {(i, i) for i in range(n, z)}
    base.update((a+r+i, a+j) for i in range(f) for j in range(i, i+r+1))
    extra = sorted({(i, j) for i in range(a+r, z) for j in range(z)} - base)
    exterior = {c: base | set(extra[:c-c0]) for c in range(c0, c1+1)}
    assert all(len(es) == c for c, es in exterior.items())
    chains = injections = negatives = 0
    for off in combinations_with_replacement(range(slack+1), 2*t):
        w = [high-j*g-b for j, b in enumerate(off)]
        assert low <= w[-1] and all(x-y >= g for x, y in zip(w, w[1:]))
        chains += 1
        for image in permutations(range(a, n), r):
            cols = set(range(a, n))
            witness = set(enumerate(list(range(a))+list(image)+sorted(cols-set(image))
                                    +list(range(n, z))))
            active = {(i, j) for i in range(a, a+r) for j in cols}
            d = c1
            for i in range(t):
                p = i*s
                panel = range(a+p, a+p+s)
                free = cols-set(image[:p])
                count = p+(r-p)*(m-p)
                bad = count-h*(m-p-h+1)
                new_count = p+s+(r-p-s)*(m-p-s)
                assert count == len(active) and count >= bad >= new_count
                assert count-new_count <= g
                e = w[2*i]-bad
                next_d = w[2*i+1]-new_count
                assert c0 <= next_d <= e <= d <= c1
                current = active | exterior[d]
                for col in free:
                    negative = {(x, y) for x, y in active if x not in panel or y == col}
                    board = negative | exterior[e]
                    assert board <= current and len(board) == w[2*i]
                    assert {y for x, y in board if x in panel} == {col}
                    negatives += 1
                trial = {(x, y) for x, y in active if x not in panel}
                trial.update(zip(panel, image[p:p+s]))
                active = {(x, y) for x, y in trial if x < a+p+s or y not in image[:p+s]}
                d = next_d
                after = active | exterior[d]
                assert witness <= after <= (trial | exterior[e]) <= current
                assert len(after) == w[2*i+1] and len(active) == new_count
                injections += 1
    return chains, injections, negatives


def completion():
    # Aggregate partial and full completions, with the deficient rows restricted.
    m, s, h = 6, 4, 3
    histogram = Counter()
    for u in sets(s, h):
        for v in sets(m, h-1):
            for skipped in u:
                rows = sorted(u-{skipped})
                other = sorted(set(range(m))-set(rows))
                for first in permutations(v):
                    for last in permutations(set(range(m))-v):
                        mapping = dict(zip(rows, first)) | dict(zip(other, last))
                        histogram[tuple(mapping[i] for i in range(m))] += 1
    assert len(histogram) == factorial(m)
    assert set(histogram.values()) == {len(sets(s, h))*h}
    return len(histogram), sum(histogram.values())


def law_checks():
    # Asymmetric dependent law on pairs. Compute every prescription mass.
    m, h, s = 6, 3, 4
    rows, cols = sets(m, h), sets(m, h-1)
    pairs = [(u, v) for u in rows for v in cols if
             (3*sum(u)+sum(v)+len(u & v)) % 5 < 3]
    panels = sets(m, s)
    masses, ratios = {}, {}
    for a, b in product(range(h+1), range(h)):
        for u, v in product(sets(m, a), sets(m, b)):
            prob = Fraction(sum(u <= i and v <= j for i, j in pairs), len(pairs))
            masses[u, v] = prob
            ratios[u, v] = prob / Fraction(perm(h, a)*perm(h-1, b), perm(m, a)*perm(m, b))
    for (u, v), ratio in ratios.items():
        d = max(len(u), len(v))
        if d < h:
            extensions = [r for (i, j), r in ratios.items() if u <= i and v <= j
                          and len(i) == len(j) == d]
            assert sum(extensions)/len(extensions) == ratio
    tau = next(Fraction(j, 100) for j in range(101)
               if all(mass <= Fraction(j, 100)**(len(u)+len(v))
                      for (u, v), mass in masses.items()))
    checks = 0
    p = Fraction(s, m)
    for (u, v), mass in masses.items():
        a = len(u)
        if len(v) != a:
            continue
        random_mass = [Fraction(sum(u <= i <= panel and v <= j for i, j in pairs),
                                len(pairs)) for panel in panels]
        assert sum(random_mass)/len(panels) == mass*Fraction(perm(s, h), perm(m, h))
        for r in (1, 2, 5, 100):
            actual = sum(z**r for z in random_mass)/len(panels)
            bound = (p**(h-a)*tau**(2*a)*(1+(1/p-1)*tau)**(r*h))**r
            assert actual <= bound
            checks += 1
    return len(pairs), len(masses), checks


def cuts():
    # NOT inputs can use earlier signs, and a single sign can feed many gates.
    def run(x, frozen=None):
        a, b, c, d = x
        wires = []
        def record(v):
            wires.append(v)
            return 1-(v if frozen is None else frozen[len(wires)-1])
        u = record(a & b)
        v = record((u | d) & c)
        w = record((u & v) | b)
        return tuple(wires), (u & c) | (a & v) | (w & d)

    words = list(product(range(2), repeat=4))
    count = 0
    for bits in product(range(2), repeat=3):
        for odd in (False, True):
            values = {}
            for x in words:
                truth, y = run(x)
                frozen, low = run(x, bits)
                answer = low if odd else 1
                for bit, wire in reversed(list(zip(bits, frozen))):
                    answer = (wire & answer) if bit else (wire | answer)
                assert answer == (truth > bits or (truth == bits and (not odd or y)))
                values[x] = answer
                count += 1
            for x, z in product(words, repeat=2):
                if all(i <= j for i, j in zip(x, z)):
                    assert values[x] <= values[z]
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("full permutations and partial histories", completion())
    print("shore pairs, prescriptions, moments", law_checks())
    print("frozen comparisons", cuts())
    print("long intervals", long_intervals())
    print("scattered lists, injected steps, negatives", scattered())
    for z in (8, 9, 11):
        print("side, intervals, injected steps, negatives", z, placements(z, 8, 2, 2, 2))
