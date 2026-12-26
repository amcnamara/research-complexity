"""Exact adverse controls for the one-output Hall density review."""
from itertools import combinations, permutations, product
from math import factorial


def unique_edge():
    """Plant containing (0,0), all subsets of columns as destinations of row 0."""
    events = 0
    for h in range(2, 6):
        r = 2*h-1
        hits = [0]*r
        for pi in permutations(range(r)):
            if sum(j < h for j in pi[:h]) == 1:
                hits[pi[0]] += 1
        assert sum(hits) == factorial(h)**2
        for mask in range(1 << r):
            inside = (mask & ((1 << h)-1)).bit_count()
            outside = mask.bit_count()-inside
            actual = sum(c for j, c in enumerate(hits) if mask >> j & 1)
            assert h*h*actual == (inside + h*outside)*sum(hits)
            events += 1
    return events


def all_event_pairs():
    """Compare every event on plants to every event on permutations at h=2."""
    h = 2
    sets = list(combinations(range(2*h-1), h))
    perms = list(permutations(range(2*h-1)))
    rows = [sum(1 << j for j, pi in enumerate(perms)
                if sum(pi[i] in c for i in r) == 1)
            for r, c in product(sets, repeat=2)]
    m, n, degree = len(rows), len(perms), factorial(h)**2
    assert all(row.bit_count() == degree for row in rows)
    count = 0
    for a in range(1 << m):
        chosen = [row for i, row in enumerate(rows) if a >> i & 1]
        s = len(chosen)
        for b in range(1 << n):
            t = b.bit_count()
            joint = sum((row & b).bit_count() for row in chosen)
            # The denominator of the joint probability is m*degree.
            assert h*(n*joint - degree*s*t)**2 <= degree**2*s*(m-s)*t*(n-t)
            count += 1
    return count


def split_padding():
    """h=3, core side 3, cell (0,0) outside. Same wire on both classes."""
    plant = set(product((2, 3), repeat=2))
    negative = {(i, j) for i, j in product(range(2, 5), repeat=2) if i != j}
    def wire(core, sigma):
        full = core | {(i, j) for i, j in product(range(5), repeat=2)
                       if (i < 2 or j < 2) and not (i < 2 and sigma[i] == j)}
        return int((0, 0) in full)
    pairs = [(wire(plant, s), wire(negative, s)) for s in permutations(range(2))]
    assert pairs == [(0, 0), (1, 1)]
    assert max(p-n for p, n in pairs) == 0
    assert max(p for p, _ in pairs)-min(n for _, n in pairs) == 1
    return pairs


def replacement():
    """Two letters, all indicators. Compare EE to RE to RR at kappa=1/8."""
    cells = list(product(range(4), repeat=2))
    # Observation mass over 256, then posterior probabilities over 32.
    erased = [(252, [8]*4)] + [
        (1, [32*int(i == j) for i in range(4)]) for j in range(4)]
    noisy = [(64, [7+4*int(i == j) for i in range(4)]) for j in range(4)]

    def table(a, b):
        return [(p*q, [x[i]*y[j] for i, j in cells])
                for (p, x), (q, y) in product(a, b)]

    ee, re, rr = (table(a, b) for a, b in
                  ((erased, erased), (noisy, erased), (noisy, noisy)))
    den = 256**2 * 1024**3
    iden = 16 * 256**2
    checks = 0
    for bits in range(1 << 16):
        active = [i for i in range(16) if bits >> i & 1]
        rows = [(bits >> (4*i) & 15).bit_count() for i in range(4)]
        cols = [(bits >> j & 0x1111).bit_count() for j in range(4)]

        def score(obs):
            return sum(weight * max(0, 256-sum(z[t] for t in active))**3
                       for weight, z in obs)

        # T has matrix (12 Id + J)/16. Center its tensor in each coordinate.
        first = second = 0
        for t, (i, j) in enumerate(cells):
            smooth = 144*((bits >> t) & 1) + 12*(rows[i]+cols[j]) + len(active)
            first += (smooth - 48*cols[j] - 4*len(active))**2
            second += (smooth - 48*rows[i] - 4*len(active))**2
        middle = score(re)
        for change, infl in ((score(ee)-middle, first), (middle-score(rr), second)):
            # Squared one-coordinate bound from (19). All arithmetic is integral.
            assert change**2 * iden**3 <= 4*infl**3 * den**2
            checks += 1
    return checks


if __name__ == "__main__":
    print("destination events:", unique_edge())
    print("all event pairs:", all_event_pairs())
    print("common padding outputs:", split_padding())
    print("cubic replacement steps:", replacement())
