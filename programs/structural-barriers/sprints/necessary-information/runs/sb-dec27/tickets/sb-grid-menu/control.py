"""Exact finite controls for sb-grid-menu. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, log


def scale():
    # F(a/b,1/2) > 1/2 after multiplying by 4b and exponentiating.
    def compare(a, b):
        x, y = 2 * a + b, 2 * a - b
        return x**x * y**y - 3**(x + 2 * b) * a**(x + y)

    assert compare(557, 100) < 0 < compare(558, 100)
    assert 3**12618 < 4**10000 < 3**12620
    assert F(2, 3) < F(557 * 1309, 10**6) < F(558 * 1310, 10**6) < F(5, 6)
    lo, hi = 5.57, 5.58
    for _ in range(45):
        a = (lo + hi) / 2
        p = (1 + .5 / a) / 2
        rate = a * (p * log(p / .75, 3) + (1 - p) * log((1 - p) / .25, 3))
        if rate > .5:
            hi = a
        else:
            lo = a
    lam = log(3 * (1 - .5 / a) / (1 + .5 / a), 3) / 2
    d = (.5 + .5 * lam) / a
    print("approximate coefficients of L, log3 L, log3 ln L:",
          a / 2, -.25 / d, (1 - lam) / (2 * d))


def cover():
    # Cyclic triples. All requests of size one or two, plus an empty stop.
    triples = [{i, (i + 1) % 7, (i + 3) % 7} for i in range(7)]
    pairs = list(combinations(range(7), 2))
    assert all(sum(set(pair) <= t for t in triples) == 1 for pair in pairs)
    assert len(triples) * comb(3, 2) == len(pairs)
    print("7 sites, 2 requests: padded triples plus stop", len(triples) + 1,
          "versus exact", 1 + 7 + len(pairs))


def grid():
    """4x4, conditioned on correct strong votes. Exact first histories."""
    # The four interior bits in row-major order, all boundary values fixed
    # correctly and factored out. Each unknown has two boundary neighbors.
    vertex = (1, 2, 4, 8)
    edges = [i for i in vertex for _ in range(2)] + [3, 5, 10, 12]
    parities = [sum(((x & e).bit_count() % 2) << j
                    for j, e in enumerate(edges)) for x in range(16)]
    star = {i: parities[i] for i in vertex}
    assert all(mask.bit_count() == 4 for mask in star.values())
    assert len(set(parities)) == 16

    def union(mask):
        return sum(1 << j for j, e in enumerate(edges) if e & mask)

    names = ["first", "exact", "pairs", "pairs_cap1"]
    risk = {name: [0] * 4 for name in names}
    entries = {name: Counter() for name in names}
    requests = Counter()
    costs = Counter()
    abort = 0
    hidden = Counter()
    # A fresh public XOR on the four true bits before fitting makes their
    # transformed values uniform for any original word. Ties use lex order.
    for replies in range(4096):
        loss = [(replies ^ p).bit_count() for p in parities]
        order = sorted(range(16), key=loss.__getitem__)
        first = order[0]
        req = sum(i for i in vertex if loss[first ^ i] == loss[first])
        padded = (3 if req & 3 else 0) | (12 if req & 12 else 0)
        requests[req] += 1
        choices = [0, union(req), union(padded), None if padded == 15 else union(padded)]
        for truth, target in enumerate(parities):
            weight = 3**(12 - loss[truth])
            for name, take in zip(names, choices):
                # Empty list for an abort, but the observer still knows why.
                entries[name][take or 0] += weight
                if take is None:
                    abort += weight
                    for j in range(4):
                        risk[name][j] += weight  # twice loss for a fair guess
                    continue
                costs[name] += take.bit_count() * weight
                final = next(x for x in order if not ((parities[x] ^ target) & take))
                err = parities[final] ^ target
                initial_err = parities[first] ^ target
                assert not (err & take)
                for j, bit in enumerate(vertex):
                    if not ((final ^ truth) & bit):
                        continue
                    risk[name][j] += 2 * weight
                    z = star[bit]
                    if err & z != z:
                        # Error at this site is witnessed by a longer cycle.
                        assert err.bit_count() >= 6
                        continue
                    score = loss[truth ^ bit] - loss[truth]
                    assert score <= 0
                    if name == "first":
                        continue
                    assert not req & bit
                    mixed = initial_err & z
                    if mixed in (0, z):
                        assert score < 0
                    elif initial_err.bit_count() == 4:
                        # The neighboring star whose shared vote masked this gap.
                        assert mixed.bit_count() == 1 and loss[first] <= loss[truth]
                        if score == 0:
                            if not hidden:
                                print("hidden example (rule, replies, word, first, request, final, bit)",
                                      name, replies, truth, first, req, final, bit)
                            hidden[name] += 1
                    else:
                        assert initial_err.bit_count() >= 6

    total = 16 * 4**12
    for name in names:
        assert sum(entries[name].values()) == total
        print(name, "lists", len(entries[name]), "max edges",
              max(mask.bit_count() for mask in entries[name]), "mean edges",
              F(costs[name], total), "max error", F(max(risk[name]), 2 * total))
    assert sum(requests.values()) == 4096
    assert 0 < abort < total and hidden["exact"] > 0
    assert len(entries["pairs"]) == 4 and len(entries["pairs_cap1"]) == 3
    assert max(risk["pairs"]) <= max(risk["exact"]) < max(risk["first"])
    print("request sets", len(requests), "abort", F(abort, total),
          "masked tie occurrences", dict(hidden))


def tail(count, margin):
    """P(S_count <= margin)."""
    return F(sum(comb(count, j) * 3**j for j in range((count + margin) // 2 + 1)),
             4**count)


def finite():
    """Full cap and pointwise rational certificate at side 20."""
    t, h, g = 14, 6, 79
    m, q, H, bits = 400, 52, 21, 89
    assert bits**2 * 20 <= m * m < (bits + 1)**2 * 20
    a = 103 * m - 60 * q  # q = floor(m * (103/60 - log2 3))
    assert 2**(a - 60) < 3**(60 * m) <= 2**a
    assert (1 << q) * comb(m, 128) >= (m + 1) * 2**m
    menu = sum(comb(162, i) for i in range(H + 1))
    direct = sum(comb(324, i) for i in range(H + 1))
    print("bits for grouped and literal sets", (menu - 1).bit_length(),
          (direct - 1).bit_length(), "allowed", bits)
    assert menu <= 1 << bits < direct

    # Use horizontal pairs. Hit 21 distinct pairs with tied stars,
    # all other first weak scores positive unless incident to a tied star.
    targets = [(r, c) for r in (1, 3, 5) for c in range(1, 19, 2)][:H]
    sites = [(r, c) for r in range(1, 19) for c in range(1, 19)]

    def incident(v):
        i, j = v
        return {tuple(sorted((v, w))) for w in
                ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))}

    tied = set().union(*(incident(v) for v in targets))
    req = [v for v in sites if t * len(incident(v) - tied) <= h]
    assert req == targets
    padded = targets + [(r, c + 1) for r, c in targets]
    copies = set().union(*(incident(v) for v in padded))
    assert len(copies) <= 7 * H
    first = (760 - 76) * t + 77 * g
    print("first, example second, maximum bound on total", first,
          len(copies) * g, first + 7 * H * g)

    # Fixed edge or row-crossing incidence, at most 3^(length - 2)
    # completions. Use even lengths >= 6 and the central mass prefactor.
    x = 3 * F(3, 4)**(t // 2)
    assert x < 1
    d = F(3 * comb(6 * t, 3 * t), 2 * 2**(6 * t))
    edge = d * x**6 / (9 * (1 - x**2))
    site = d * x**6 * (6 - 4 * x**2) / (9 * (1 - x**2)**2)
    mixed = 5 * tail(4 * t, 0) + 4 * edge
    # >21 requests: >=16 incident to preliminary mistakes, or >=7
    # small true scores, hence >=4 on one checkerboard color.
    abort = 324 * mixed / 16 + 2 * comb(162, 4) * tail(4 * t, h)**4
    strong = 761 * tail(g, 0)
    adjacent = 4 * F(3, 4)**(3 * t)
    acquire = site + tail(4 * t, -h) + 4 * edge + adjacent
    total = F(128, m) + strong + abort + acquire
    for name, value in (("strong", strong), ("abort", abort),
                        ("residual", acquire), ("total", total)):
        print(name, "at most", -(-value * 10**9 // 1), "in 10^9")
    assert total < F(1, 3)


if __name__ == "__main__":
    scale()
    cover()
    grid()
    finite()
