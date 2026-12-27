"""Small wiring controls and pin accounting for the mixing CHECK.

No circuit minimization or gate implementation. All examples below use
finite sets of words or just integer dimensions. Run with python3 -B.
"""
from collections import defaultdict
from itertools import combinations, product
from math import comb, log2


def crossings():
    # The six recorded candidates read adjacent pairs of bits in three
    # separate words. A gate after each use combines past answers
    # for the next gate. These extra gates never read raw bits.
    pins = [(b, mask) for mask in (3, 12) for b in range(3)]

    def run(x):
        out = []
        prev = 0
        for i, (b, m) in enumerate(pins):
            value = (x[b] & m).bit_count() % 2
            out.append(value ^ prev)
            prev = out[-1] | (out[0] & (i % 2))
            out.append(prev)
        return tuple(out)

    samples = mixes = off = 0
    for k in range(len(pins) + 1):
        for T in combinations(range(len(pins)), k):
            support = 15
            for g, (_, m) in enumerate(pins):
                if g not in T:
                    support &= ~m
            groups = defaultdict(list)
            for w in range(16):
                if w & ~support:
                    continue
                y = run((w,) * 3)
                groups[tuple(y[2*g] for g in T)].append(w)
            for group in groups.values():
                answer = run((group[0],) * 3)
                for x in product(group, repeat=3):
                    assert run(x) == answer
                    mixes += 1
                    off += len(set(x)) > 1
            samples += 1
    assert off > 0
    # Removing nonadjacency invalidates recombination, even for one bit.
    def joint(x):
        return x[0] == x[1]

    assert joint((0, 0, 0)) == joint((1, 1, 1)) != joint((1, 0, 1))
    print("gate samples, mixed triples, off-diagonal", samples, mixes, off)


def fixed_samples():
    # Count coverage at every light degree including zero. Each raw
    # neighborhood enters as a set, even if some pins are repeated.
    tests = 0
    for a in range(1, 15):
        for k in range(1, a + 1):
            for d in range(k // 2 + 1):
                seen = sum(set(range(d)) <= set(t) for t in combinations(range(a), k))
                assert seen == comb(a - d, k - d)
                assert seen * (2*a)**d >= comb(a, k) * k**d
                tests += 1
    print("fixed-size coverage tests", tests)


def small_routes():
    # Eight blocks are cube vertices. A bucket fixes one bit of the name.
    # Every block has three candidate buckets, each of capacity four.
    names = range(8)
    buckets = [tuple(i for i in names if (i >> bit) & 1 == value)
               for bit in range(3) for value in (0, 1)]
    neighbors = {i: tuple(u for u, b in enumerate(buckets) if i in b) for i in names}
    # A live word uses one free position per consecutive pair. Start
    # with bins of sizes six and two, splitting the first at capacity two.
    parts = (3, 12, 48, 192)
    live = {w for w in range(256) if not (w & 170)}

    def digits(w):
        return tuple((w & part).bit_count() % 2 for part in parts)

    assert len({digits(w) for w in live}) == len(live)
    assert digits(1) == digits(2) and 2 not in live
    count = 0
    for size in range(7):
        for changes in combinations(names, size):
            route = next(a for a in product(*(neighbors[i] for i in changes))
                         if len(set(a)) == size)
            tags = [0] * len(buckets)
            for i, u in zip(changes, route):
                tags[u] = 1 + buckets[u].index(i)
            identified = [bucket[tag-1] for bucket, tag in zip(buckets, tags) if tag]
            assert tuple(sorted(identified)) == changes
            count += 1
    # With the same summary and zero reference, the catalogue below
    # gives two distinct reasons to reject. Only one block is changed.
    zero = (0,) * 8
    yes = {zero, (1,) + zero[1:], (4, 1) + zero[2:]}
    absent, incompatible = (2,) + zero[1:], (4,) + zero[1:]
    words = {x[0] for x in yes}
    assert absent not in yes and absent[0] not in words and digits(absent[0]) == digits(1)
    assert incompatible not in yes and incompatible[0] in words
    assert all(x[1:] != zero[1:] for x in yes if x[0] == incompatible[0])
    print("matched lists, local alias and failed final completion", count)


def ceil_div(a, b):
    return (a + b - 1) // b


def tree(inputs, arity):
    """Number of internal nodes and height, retaining one-child parents."""
    assert arity >= 2
    total = height = 0
    while inputs > 1:
        inputs = ceil_div(inputs, arity)
        total += inputs
        height += 1
    return total, height


def ledger(n, B, r):
    N, s = 1 << n, n * n
    ell = s.bit_length() - 1
    H, L = s * ell, N // B
    h, k = 2*H, 8*H
    assert 1 << ell == s and L*B == N and 1 <= r <= B
    v, b = max(s, r), r.bit_length()
    # Exact rounding of d. The quotient on the right is at most 16 ell.
    d = next(j for j in range(1, 16 * ell + 1) if
             (v+s)**j >= (1 << (16*ell)) * s**j)
    width = 5*v*d
    w = k*n + k.bit_length() + 1
    buckets = 3 * ceil_div(L, r)
    assert w <= B and b <= r and r*ceil_div(B, v) <= 2*B
    assert 6*8*k*B**2 < L//2  # majorant for the Hall union bound

    cost = {}

    def charge(stage, bits, arity, pins=None):
        if pins is None:
            pins = bits * arity
        assert pins <= bits * arity
        cost[stage] = bits, arity, pins

    nodes, h0 = tree(L, B)
    charge("colors", L, B)
    charge("summary", k*nodes, B)
    charge("summary validity", 1, k)
    charge("flags", L, B+k)
    charge("local validity", L, B)
    charge("all live", nodes, B)
    first = ceil_div(L, B)
    rest, h1 = tree(first, B // w)
    charge("groups and lists", (first+rest)*w, B)
    charge("local tags", buckets*b, w)
    # Count actual raw pins over all buckets and charge all tag wires
    # even for digits padded with empty tests.
    routed = buckets*width
    charge("digits", routed, r*ceil_div(B, v)+b, 3*N*d + routed*b)
    charge("leaf labels", buckets*(h+1), width+b)
    merges, h2 = tree(buckets, B//(h+1))
    charge("joint labels", merges*(h+1), B+w)
    charge("final", 1, w+k+h+1+2)
    Q = sum(x[0] for x in cost.values())
    A = max(x[1] for x in cost.values())
    W = sum(x[2] for x in cost.values())
    J = 7 + h0 + h1 + h2
    # Return dimensionless ratios. Floats are used only for reporting.
    assert W <= Q*A and W >= 3*N*d
    F, G = ell/log2(1+r/s), ell/log2(2+r/s)
    return (Q/L)/F, (W/N)/G, A/B, J*log2(n)/n


def sweep():
    peaks = [0.] * 4
    count = 0
    for e in (8, 9, 10, 11, 12):
        n, s = 1 << e, 1 << (2*e)
        ell = 2*e
        m0 = (s*s*ell - 1).bit_length()
        for m in (m0-1, m0, m0+1):
            B = 1 << m
            limits = {1 << i for i in range(m+1)}
            limits.update((s-1, s+1, s*ell.bit_length(), s*ell-1, s*ell, s*ell+1, B-1))
            for r in sorted(limits):
                ratios = ledger(n, B, r)
                peaks = list(map(max, peaks, ratios))
                count += 1
    print("dimensions", count, "maxima Q/(LF), W/(NG), arity/B, J log(n)/n",
          *(round(x, 4) for x in peaks))


if __name__ == "__main__":
    crossings()
    fixed_samples()
    small_routes()
    sweep()
