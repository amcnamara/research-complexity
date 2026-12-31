"""Exact local checks for all-entry weighted certificates, not an EF computation."""

from itertools import product
from random import Random

B = 8
W = (4 * B + 1)**2
# A four-bit register, two possible data bits, two payloads and one pin.
# The small bank is a restriction to two active data indices.
K, FIRST, LATER, SPARE = 0, 6, 7, 8
SLOTS = range(9)
OTHERS = tuple(range(1, 9))
WORDS = tuple(product((0, 1), repeat=8))
# Scale all atom scores by 4B for integer arithmetic.
RAW = 4 * B
ATOMS = tuple(product(OTHERS, (1, -1), (RAW, 4, 2, 1)))


def clipped(v):
    return min(W, max(0, v))


def observe(perm, skipped, anchor_sign):
    """Only the order, count of pinned pairs and sign of the highest bit."""
    rank = {atom: pos for pos, atom in enumerate(perm)}
    signed = {i: min((1, -1), key=lambda s: rank[i, s, RAW]) for i in OTHERS}
    order = sorted(OTHERS, key=lambda i: rank[i, signed[i], RAW])[skipped:]
    pivot = order[0]
    cutoff = rank[pivot, signed[pivot], 2]
    keep = [i for i in order if rank[i, signed[i], RAW] < cutoff]
    if len(keep) < 4:
        return None
    # Nonzero magnitudes after the anchor start with 4, 2, then all 1.
    unit = keep[2:]
    form = [0] * 8
    form[K] = anchor_sign * B
    for i, weight in zip(keep, [4, 2] + [1] * len(unit)):
        if i == SPARE:
            return None
        form[i] = anchor_sign * signed[i] * weight
    twice_offset = len(unit) - 2 - 2 * B - sum(form)
    if twice_offset % 2:
        return None
    return tuple(form), twice_offset // 2, unit[-1]


def estimate(label, word, yflip, weights):
    if label is None:
        return 0
    coeff, offset, first = label
    z1 = offset + sum(a * x for a, x in zip(coeff, word))
    y1 = (1 + coeff[first]) // 2 - coeff[first] * word[first]
    z = z1 + y1
    z2 = z - (word[LATER] ^ yflip)
    a, b, close = weights
    return (a * clipped(z1 * (z1 + 1) // 2)
            + b * clipped(z2 * (z2 + 1) // 2) + close * clipped(z * z))


def true_loss(coeff, flips, weights, word):
    y = [u ^ x for u, x in zip(flips, word)]
    z = sum(v * x for v, x in zip(coeff, y))
    a, b, close = weights
    return sum(w * (z - y[j]) * (z - y[j] + 1) // 2
               for w, j in [(a, FIRST), (b, LATER)]) + close * z * z


def checks():
    rng = Random(108)
    total = wrong = late = 0
    for mask, flips in product(product((0, 1), repeat=2), WORDS):
        coeff = (-8, -4, -2, -1, *mask, 0, 0)
        sign = tuple(1 - 2 * u for u in flips)
        anchor = -sign[K]
        for a, b, close in ((1, 0, 0), (51, 1, 0), (2601, 51, 1)):
            weights = a, b, close
            c = a + b + 2 * close
            for pin in (-1, 0, 1):
                prices = {i: anchor * B * c * coeff[i] * sign[i] for i in range(1, 6)}
                prices[FIRST] = -anchor * B * sign[FIRST] * a
                prices[LATER] = -anchor * B * sign[LATER] * b
                prices[SPARE] = pin * B**4 * c
                scores = {(i, s, t): prices[i] * s * t for i, s, t in ATOMS}
                perm = sorted(ATOMS, key=lambda key: (-scores[key], rng.random()))
                optimum = sum(i * scores[key] for i, key in enumerate(perm, start=1))
                ordered = observe(perm, int(bool(pin)), anchor)
                assert ordered is not None
                if b:
                    assert ordered[2] == FIRST
                base = [coeff[i] * sign[i] for i in range(8)]
                base[FIRST] = -sign[FIRST]
                assert ordered[0] == tuple(base)
                assert ordered[1] == sum(v * u for v, u in zip(coeff, flips)) - flips[FIRST]

                # Swap tied or near-tied first-payload and weight-one register.
                misplaced = perm.copy()
                p = perm.index((FIRST, -anchor * sign[FIRST], RAW))
                q = perm.index((3, -anchor * sign[3], RAW))
                misplaced[p], misplaced[q] = misplaced[q], misplaced[p]
                shuffled = perm.copy()
                rng.shuffle(shuffled)
                for order in (perm, misplaced, shuffled):
                    gap = sum(i * scores[key] for i, key in enumerate(order, start=1)) - optimum
                    assert gap >= 0
                    label = observe(order, int(bool(pin)), anchor)
                    if gap * 8 < B * c * RAW:
                        assert label is not None and label[:2] == ordered[:2]
                        if label[2] != FIRST and b:
                            assert gap >= B * (c - a) * RAW
                            late += 1
                    for word in (WORDS[0], WORDS[-1], rng.choice(WORDS)):
                        true = true_loss(coeff, flips, weights, word)
                        diff = abs(true - estimate(label, word, flips[LATER], weights))
                        assert diff * B * RAW <= 8 * W * gap
                        wrong += bool(diff)
                        total += 1
    assert wrong and late
    print(total, "comparisons,", wrong, "nonzero errors,", late, "late ambiguities")


if __name__ == "__main__":
    checks()
