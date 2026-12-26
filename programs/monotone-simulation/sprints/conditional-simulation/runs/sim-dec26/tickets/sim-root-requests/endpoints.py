"""Exact pin, noise and uniform extension checks for the two-layer bound."""

from math import comb, lcm
from pins import monotone_functions, words


def check(m, p, d):
    full = (1 << m) - 1
    upper = p + d
    # Common denominator after dropping the factor for the uniform p-set.
    scale = lcm(*(comb(m - j, upper - j) for j in range(p, upper + 1)))
    weights = [d**i * (4*m - d)**(m - i) for i in range(m + 1)]
    counts = {x: 0 for x in words(full, upper)}
    pairs = tail = 0
    for f in words(full, p):
        for n in range(1 << m):
            i = n.bit_count()
            if i > d:
                tail += weights[i] * scale
                continue
            z = f | n
            j = z.bit_count()
            per_extension = scale // comb(m - j, upper - j)
            for extra in words(full ^ z, upper - j):
                counts[z | extra] += weights[i] * per_extension
            pairs += 1
    mass = scale * comb(m, p) * (4*m)**m
    assert sum(counts.values()) + tail == mass
    assert len(set(counts.values())) == 1
    return pairs


def check_separator(m, p, d, h):
    full = (1 << m) - 1
    upper = list(words(full, p + d))
    # Greatest possible positive separator consistent with upper rejection.
    sep = [all(h[y] for y in upper if not x & ~y) for x in range(1 << m)]
    pins = list(words(full, p))
    weights = [d**i * (4*m - d)**(m - i) for i in range(m + 1)]
    accepted = 0
    for f in pins:
        for x in range(1 << m):
            if h[x] and x.bit_count() <= p:
                assert sep[f | x]
            accepted += weights[x.bit_count()] * sep[f | x]
    tail = sum(comb(m, i) * weights[i] for i in range(d + 1, m + 1))
    upper_yes = sum(h[y] for y in upper)
    assert accepted * len(upper) <= len(pins) * (
        len(upper) * tail + upper_yes * (4*m)**m
    )


def main():
    tests = pairs = examples = 0
    for m in range(1, 10):
        functions = list(monotone_functions(m)) if m <= 4 else []
        for p in range(m):
            for d in range(1, m - p + 1):
                pairs += check(m, p, d)
                tests += 1
                for h in functions:
                    check_separator(m, p, d, h)
                    examples += 1
    print(f"{tests} uniform laws, {pairs} successful pairs, {examples} separators")


if __name__ == "__main__":
    main()
