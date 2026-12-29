"""Finite audit for the upward extension score, including arbitrary signed tables."""

from functools import cache
from itertools import product


def below(mask):
    part = mask
    while True:
        yield part
        if part == 0:
            return
        part = (part - 1) & mask


def evaluate(n, w, values, extra):
    """n signed bits and one unsigned bit. Two tables ordered at that bit."""
    all_bits = (1 << n) - 1
    top = n + w
    masks = tuple(range(1 << n))

    @cache
    def holds(d, z):
        return all((values[extra] >> (z | a)) & 1 for a in below(d))

    @cache
    def chain(d, z):
        j = d.bit_count()
        r = z.bit_count()
        live = all_bits ^ d
        # Canonical full terms for the signed bits. The unsigned input
        # is pinned and each term is included exactly when it passes.
        def term(b):
            if b & ~z:
                return 0
            ans = top
            omitted = live ^ b
            while omitted:
                i = omitted & -omitted
                omitted ^= i
                t = z & ~i
                rail = t.bit_count() + w if j + 1 == w else chain(d | i, t)
                ans = min(ans, rail)
            return ans

        out = max((term(b) for b in below(live) if holds(d, b)), default=0)
        return max(r + j, min(r + w, out))

    checked = 0
    for d in masks:
        if d.bit_count() >= w:
            continue
        live = all_bits ^ d
        for z in below(live):
            h = z.bit_count() + w
            for a in below(live ^ z):
                u = z | a
                if not holds(d, u):
                    h = min(h, u.bit_count() + d.bit_count())
            assert h == chain(d, z), (n, w, values, extra, d, z, h)
            checked += 1
    return tuple(chain(0, z) for z in masks), checked


def main():
    states = edges = pairs = 0
    for n in range(4):
        universe = (1 << (1 << n)) - 1
        for a in range(universe + 1):
            for b in below(universe ^ a):
                tables = (a, a | b)
                pairs += 1
                for w in range(1, n + 3):
                    roots = []
                    for bit in range(2):
                        values, k = evaluate(n, w, tables, bit)
                        states += k
                        roots.extend(values)
                    for z, i in product(range(len(roots)), range(n + 1)):
                        if not z & (1 << i):
                            assert roots[z] <= roots[z | (1 << i)]
                            edges += 1
    print(f"{pairs} tables, {states} state values, {edges} monotonicity edges")


if __name__ == "__main__":
    main()
