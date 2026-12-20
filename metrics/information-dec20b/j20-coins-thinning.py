"""Checks of the thinning obstruction. Standard library only."""
from collections import Counter
from fractions import Fraction
from math import comb, log2


def subsets(mask):
    part = mask
    while True:
        yield part
        if not part:
            break
        part = (part - 1) & mask


def posterior():
    n = 5
    all_sites = (1 << n) - 1
    # Independent uniform X and a randomized message. Some posterior atoms vanish.
    weights = {x: ((x*x + 3*x + 2) % 7) for x in range(1 << n)}
    fibers = arrows = 0
    for mass in (weights, {x: 7 - w for x, w in weights.items()}):
        tables = {}
        entropies = {}
        for b in subsets(all_sites):
            counts = Counter()
            for x, w in mass.items():
                counts[x & b] += w
            total = counts.total()
            tables[b] = counts
            entropies[b] = sum(w / total * log2(total / w) for w in counts.values() if w)
        # Exact integration weights of the derivative. Entropies in floating point.
        integral = 0
        for b in subsets(all_sites):
            for i in range(n):
                if b >> i & 1:
                    continue
                weight = Fraction(1, n * comb(n - 1, b.bit_count()))
                integral += weight * (entropies[b | (1 << i)] - entropies[b])
        assert abs(integral - entropies[all_sites]) < 1e-12
        for b, counts in tables.items():
            for a in subsets(b):
                for guessed in subsets(b ^ a):
                    # Fix X_A and all reported hidden labels, allowing adaptive output.
                    for observed in subsets(a):
                        for answer in subsets(guessed):
                            fibers += 1
                            incoming = set()
                            charged = 0
                            for x, w in counts.items():
                                if not w or x & a != observed or x & guessed != answer:
                                    continue
                                for i in range(n):
                                    if not (guessed >> i & 1):
                                        continue
                                    y = x ^ (1 << i)
                                    if 3 * counts[y] < w or 3 * w < counts[y]:
                                        continue
                                    assert y not in incoming
                                    assert (y & guessed ^ answer).bit_count() == 1
                                    incoming.add(y)
                                    charged += w
                                    arrows += 1
                            assert charged <= 3 * sum(counts[y] for y in incoming)
    return fibers, arrows


def proper_margins():
    n = 4
    full = (1 << n) - 1
    checks = 0
    for x in range(1 << n):
        for d in range(1 << n):
            target = Counter()
            control = Counter()
            for a in range(1 << n):
                index = (a + (a >> 1)) % 5
                value = (index * d + (d >> 1)) % 2
                for extra in range(1 << n):
                    key = a, a & x, extra
                    target[key] += 2 * (extra.bit_count() % 2 == value)
                    control[key] += 1
            assert (target - control).total() * 2 == control.total()
            assert target.total() == control.total()
            for keep in range(full):
                def marginal(table):
                    result = Counter()
                    for (a, labels, extra), mass in table.items():
                        result[a & keep, labels & keep, extra & keep] += mass
                    return result
                assert marginal(target) == marginal(control)
                checks += 1
    return checks


if __name__ == "__main__":
    assert 4/3 + log2(0.7)/2 > 1.05
    assert 1 + log2(3/8)/2 > 1/4
    print("Posterior fibers and directed flips:", posterior())
    print("Proper row projections:", proper_margins())
