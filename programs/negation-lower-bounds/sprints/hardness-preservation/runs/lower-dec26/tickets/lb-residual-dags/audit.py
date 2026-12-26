"""Finite controls for pivots.md and stages.md. Exact integer counts only."""

from itertools import product


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & mask


def pivotal_checks():
    # Arrival slots 0,1,2,3 give three masks of densities 1/4,1/2,3/4.
    n = 4
    bits = tuple(1 << j for j in range(n))
    cube = range(1 << n)
    chains = [
        tuple(sum(b for b, a in zip(bits, arrival) if a <= t) for t in range(3))
        for arrival in product(range(4), repeat=n)
    ]
    scale = len(chains)
    functions = tested = positive = without_exclusion = without_clearing = 0
    for g in product((0, 1), repeat=len(cube)):
        if any(g[x] > g[x | b] for x in cube for b in bits):
            continue
        functions += 1
        pivots = [sum(b for b in bits if g[x | b]) for x in cube]
        for D in cube:
            # A predictor using only the intersection with D at density 1/2.
            prediction = [
                int(sum(g[y] * 2 - 1 for y in cube if y & D == x & D) > 0)
                for x in cube
            ]
            mismatch = retained = mass = zeros = cleared = raw = 0
            all_bits = 0
            for low, mid, high in chains:
                mismatch += prediction[mid] != g[mid]
                zeros += not prediction[mid]
                cleared += g[mid & ~D]
                raw += g[mid]
                if not g[high]:
                    h = (pivots[low] & ~D).bit_count()
                    retained += h > 0
                    mass += h
                    all_bits += bool(pivots[low])
            assert retained <= 5 * mismatch
            # (9), all cutoffs up to dimension. Bound the supremum
            # only over the possible integer sizes of the pivotal set.
            for cutoff in range(1, n + 1):
                tail = max(
                    (t * 3**t * 4 ** (n - t) for t in range(cutoff + 1, n + 1)),
                    default=0,
                )
                assert mass * 4**n <= 5 * cutoff * mismatch * 4**n + tail * scale
            assert cleared * zeros <= mismatch * scale
            positive += retained > 0
            without_exclusion += all_bits > 5 * mismatch
            without_clearing += raw * zeros > mismatch * scale
            tested += 1
    assert functions == 168 and tested == 168 * 16
    assert positive and without_exclusion and without_clearing
    print("functions, pairs, nonzero events, failures including D, failures without clearing")
    print(functions, tested, positive, without_exclusion, without_clearing)


def stage_checks():
    # Degree below two. Nonconstant images of 1,...,4 are affine copies
    # of Y, and the constant images are too small to qualify.
    m, k = 11, 4
    field = range(m)
    full = (1 << m) - 1
    Y = sum(1 << t for t in range(1, k + 1))
    supports = sorted({
        sum(1 << ((a * t + b) % m) for t in range(1, k + 1))
        for a in range(1, m) for b in field
    })
    wins = [any(s & ~x == 0 for s in supports) for x in range(full + 1)]
    # No assumption that the chosen support equals the sampled one.
    best = [
        min(((s & ~x).bit_count(), s) for s in supports if not s & ~(x | Y))
        for x in range(full + 1)
    ]
    chains = different = strict = equal = failures = 0
    example = None
    for low, (d, s) in enumerate(best):
        z = s & ~low
        for extra in subsets(full ^ low):
            high = low | extra
            delta = d - best[high][0]
            assert delta >= 0
            chains += 1
            different += s != Y
            for removed in subsets(z):
                if not removed:
                    continue
                passed = wins[high | (z & ~removed)]
                if removed.bit_count() > delta:
                    assert not passed
                    strict += 1
                if removed.bit_count() == delta and not (high & removed) and not wins[high]:
                    equal += 1
                    failures += passed
                    if passed and example is None and not low:
                        example = (low, high, s, removed)
    assert chains == 3**m and different and strict and failures and example
    print("supports, chains, changed supports, strict cases, equality cases, equality failures")
    print(len(supports), chains, different, strict, equal, failures)
    print("equality example (base, later mask, support, deletions)")
    print([[j for j in field if x >> j & 1] for x in example])


if __name__ == "__main__":
    pivotal_checks()
    stage_checks()
