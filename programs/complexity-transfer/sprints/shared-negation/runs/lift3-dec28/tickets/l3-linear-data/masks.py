"""Truth tables for the two-mask lemma and its sign-only boundary."""

from itertools import combinations


def layers(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def monotone(n):
    values = range(1 << n)
    return [tuple((t >> i) & 1 for i in values) for t in range(1 << (1 << n))
            if all((t >> (i | (1 << j))) & 1 for i in values if t >> i & 1
                   for j in range(n))]


def complementary():
    n = 4
    tables = monotone(n)
    assert len(tables) == 168
    pairs = useful = pins = 0
    for k, d in ((1, 1), (1, 2), (2, 1)):
        low, high = layers(n, k), layers(n, k+d)
        masks = layers(n, d)
        domain = {t: [v for x in low if not x & t for v in (x, x | t)] for t in masks}
        # For n=4,k=1,d=2 use three masks sharing an element to keep room.
        if k+2*d > n:
            masks = [t for t in masks if t & 1]
        for f in tables:
            for t in masks:
                if len({f[i] for i in domain[t]}) == 1:
                    c = f[domain[t][0]]
                    assert all(f[i] <= c for i in low) and all(c <= f[i] for i in high)
                    pins += 1
            for g in tables:
                active = [t for t in masks if all(f[i]+g[i] == 1 for i in domain[t])
                          and len({f[i] for i in domain[t]}) > 1]
                assert len(active) <= 1
                useful += bool(active)
                pairs += 1
    print("ordered pairs", pairs, "useful", useful, "pins", pins)


def components():
    checked = 0
    for n in range(3, 9):
        for d in range(1, n//2+1):
            for k in range(1, n-2*d+1):
                low = layers(n, k)
                for a, b in combinations(layers(n, d), 2):
                    # Each step joins X on the first layer to Y by a common upper
                    # word using local flatness only within the two domains.
                    outside = [x for x in low if not x & (a | b)]
                    first = [x for x in low if not x & a]
                    second = [x for x in low if not x & b]
                    seen = {outside[0]}
                    while True:
                        prev = len(seen)
                        for s in outside:
                            for layer, other in ((first, b), (second, a)):
                                for x in layer:
                                    if (x & ~(s | other)) == 0 and (x in seen or s in seen):
                                        seen.update((x, s))
                        if prev == len(seen):
                            break
                    assert seen == set(first+second)
                    checked += 1
    # Counterexample when only equality on the matched pairs is required.
    for t in (1, 2):
        values = {(bool(x & 4), bool((x | t) & 4)) for x in layers(4, 1) if not x & t}
        assert values == {(False, False), (True, True)}
    print("connected tests", checked, "equality-only escapes", 2)


if __name__ == "__main__":
    complementary()
    components()
