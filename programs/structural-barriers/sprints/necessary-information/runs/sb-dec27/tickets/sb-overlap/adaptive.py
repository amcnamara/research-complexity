"""Exhaust a two-group tree to check the conditional laws in (6)-(8).

One pilot reply per pair bit. Check probability identities with integers
and the KL chain rule separately with natural logs. This tree tests
the proof mechanism only and has no accuracy guarantee.
"""

from collections import Counter
from itertools import product
from math import fsum, log

PAIRS = range(4)
BITS = range(2)


def simulate(o, f, x):
    first = o[0] >> 1
    second = (x[0] >> 1) ^ f[0]
    # Read a in group 0 twice. The replies determine the first bit of
    # group 1, or skip that group on 01. Then return for b in group 0.
    if (first, second) == (0, 1):
        action, y = "skip", 0
    else:
        action = "b" if second else "a"
        shift = int(action == "a")
        y = ((o[1] >> shift) & 1) ^ ((x[1] >> shift) & 1) ^ f[1]
    return action, 2 * second + (y ^ (o[0] & 1))


def decoder(b):
    u, v = b >> 1, b & 1
    return ((u, v, u ^ v), (v, u ^ v, u))


def ideal_weight(x, c, predicted):
    a, b, z = predicted
    u, v, w = (x >> 1) ^ a, (x & 1) ^ b, c ^ z
    return 2 ** (3 - u - (u ^ v) - (v ^ w))


def likelihood(x, o):
    return 3 ** (2 - (x ^ o).bit_count())


def histories():
    for c, o, f, x in product(product(BITS, repeat=2), product(PAIRS, repeat=2),
                              product(BITS, repeat=2), product(PAIRS, repeat=2)):
        weight = 3 ** (2 - sum(f)) * likelihood(x[0], o[0]) * likelihood(x[1], o[1])
        yield (c, o, f), x, weight


def main():
    denom = 64 * 4**6
    actions, reports = Counter(), Counter()
    for (_, o, f), x, weight in histories():
        action, b = simulate(o, f, x)
        actions[action] += weight
        reports[b] += weight
    assert set(actions) == {"a", "b", "skip"} and sum(reports.values()) == denom
    assert set(reports) == set(PAIRS)

    # Accumulate both joint laws independently. The analyst sees the c
    # bits, pilot replies and two subsequent flip flags in the initial data.
    actual, reference = [Counter() for _ in range(3)], [Counter() for _ in range(3)]
    uncond = [Counter() for _ in range(3)]
    for h, x, weight in histories():
        c, o, f = h
        _, report = simulate(o, f, x)
        for k in range(3):
            actual[k][report, h, x[:k]] += weight
            uncond[k][h, x[:k]] += weight
        for b in PAIRS:
            a0, a1 = decoder(b)
            ideal = reports[b] * weight * ideal_weight(x[0], c[0], a0) * ideal_weight(x[1], c[1], a1)
            for k in range(3):
                reference[k][b, h, x[:k]] += ideal

    ref_denom = denom * 27**2 * 4**6
    assert sum(reference[2].values()) == ref_denom
    biased = contexts = 0
    for k in range(2):
        for (b, h, before), total in actual[k].items():
            contexts += 1
            c, o, _ = h
            normalizer = reference[k][b, h, before]
            raw = [likelihood(x, o[k]) * ideal_weight(x, c[k], decoder(b)[k]) for x in PAIRS]
            changes = False
            for x in PAIRS:
                after = before + (x,)
                r = likelihood(x, o[k])
                assert uncond[k+1][h, after] * 16 == uncond[k][h, before] * r
                assert reference[k+1][b, h, after] * sum(raw) == normalizer * raw[x]
                changes |= actual[k+1][b, h, after] * 16 != total * r
            biased += changes
    assert biased > 0

    def kl(k):
        return fsum(p / denom * log(p * ref_denom / (denom * reference[k][key]))
                    for key, p in actual[k].items() if p)

    def reveal(k):
        terms = []
        for (b, h, x), p in actual[k+1].items():
            if p:
                t = actual[k][b, h, x[:k]]
                q, u = reference[k+1][b, h, x], reference[k][b, h, x[:k]]
                terms.append(p / denom * log(p * u / (q * t)))
        return fsum(terms)

    assert abs(kl(2) - kl(0) - reveal(0) - reveal(1)) < 1e-12
    print("outcomes, contexts, biased by report", len(actual[2]), contexts, biased)
    print("full KL, initial, first pair, second pair", *(round(v, 9) for v in
          (kl(2), kl(0), reveal(0), reveal(1))))


if __name__ == "__main__":
    main()
