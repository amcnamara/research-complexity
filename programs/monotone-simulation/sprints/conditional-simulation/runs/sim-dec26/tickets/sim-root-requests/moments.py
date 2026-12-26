"""Exact finite checks of the disclosed list calculation, without floating point."""

from collections import Counter
from itertools import combinations, product
from math import comb


def mask(values):
    z = 0
    for i in values:
        z |= 1 << i
    return z


def splits(word):
    o = word
    while True:
        yield o
        if not o:
            break
        o = (o - 1) & word


def polynomial_images(m, k, c):
    for coeff in product(range(m), repeat=c):
        yield mask(sum(a * pow(x, j, m) for j, a in enumerate(coeff)) % m
                   for x in range(1, k + 1))


def check_pool(m, k, c, images, pool, width, base, cap):
    # Density is 1/base. Keep all weights as integer numerators.
    targets = [mask(t) for t in combinations(
        [i for i in range(m) if not (pool >> i) & 1], width)]
    seen = list(splits(pool))
    ref = {o: (base - 1) ** (pool ^ o).bit_count() for o in seen}
    denom = base ** pool.bit_count()
    assert sum(ref.values()) == denom
    mass = {}
    tallies = {}
    for t in targets:
        # Multiplicity over all polynomial samples, even repeated images.
        counts = Counter(y & pool for y in images
                         if y & t == t and (y & pool).bit_count() <= cap)
        tallies[t] = counts
        mass[t] = {o: sum(n * base ** j.bit_count()
                          for j, n in counts.items() if not j & ~o)
                   for o in seen}
        assert sum(ref[o] * mass[t][o] for o in seen) == denom * sum(counts.values())
        # Before truncating the large-overlap event, check the joint
        # inclusion bound used in (7) for every U and admissible j.
        for u in seen:
            for j in range(min(c - width, u.bit_count()) + 1):
                moment = sum(n * comb((p & u).bit_count(), j)
                             for p, n in counts.items())
                assert moment * m ** (width + j) <= (
                    m**c * comb(u.bit_count(), j) * k ** (width + j))

    choices = [1, min(3, len(targets))]
    adaptive = [sum(ref[o] * sum(sorted(
        (mass[t][o] for t in targets), reverse=True)[:b])
        for o in seen) for b in choices]
    best_static = denom * max(sum(cnt.values()) for cnt in tallies.values())
    assert adaptive[0] >= best_static
    moments = 0
    tot = [0] * 5
    for t in targets:
        # Repeatedly add a fresh image. The union update pays only
        # for positions shared with the previous union in (6).
        law = Counter({0: 1})
        for q in range(1, 5):
            nxt = Counter()
            for u, prev in law.items():
                for p, n in tallies[t].items():
                    nxt[u | p] += prev * n * base ** (u & p).bit_count()
            law = nxt
            integral = sum(ref[o] * mass[t][o] ** q for o in seen)
            assert integral == denom * sum(law.values())
            tot[q] += integral
            moments += 1
    for q in range(2, 5):
        for b, best in zip(choices, adaptive, strict=True):
            assert best ** q <= (b * denom) ** (q - 1) * tot[q]
    return moments, int(adaptive[0] > best_static)


def main():
    cases = moments = changes = 0
    for m, k, c in ((5, 3, 2), (7, 4, 3)):
        images = list(polynomial_images(m, k, c))
        for pool_size in range(1, 4):
            for pool in map(mask, combinations(range(m), pool_size)):
                for width, base, cap in product(
                        range(1, min(2, c - 1) + 1), (2, 3), sorted({1, pool_size})):
                    n, gain = check_pool(m, k, c, images, pool, width, base, cap)
                    cases += 1
                    moments += n
                    changes += gain
    assert changes
    print(f"{cases} parameter cases, {moments} exact moments, "
          f"{changes} cases with strict adaptive gain")


if __name__ == "__main__":
    main()
