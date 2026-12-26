"""Exhaust the two-cut correction rules on small full cubes.

A word is an integer, least significant coordinates first. A truth table
is a bit mask indexed by these words. No circuit compiler is imported.
"""

from itertools import product


def bit(t, x):
    return (t >> x) & 1


def ordered_pairs(n):
    return [(x, y) for x in range(1 << n) for y in range(x + 1, 1 << n)
            if x & y == x]


def increasing(n):
    pairs = ordered_pairs(n)
    return [t for t in range(1 << (1 << n))
            if all(bit(t, x) <= bit(t, y) for x, y in pairs)]


def kind(g, h, n, word):
    """0 honest, 1 omission only, 2 conflict only, 3 both."""
    x = word % (1 << n)
    u, v = bit(word, n), bit(word, n + 1)
    guards = bit(g, x), bit(h, x + (u << n))
    sums = (guards[0] + u, guards[1] + v)
    return int(0 in sums) + 2 * int(2 in sums)


def rules(n):
    words = range(1 << (n + 2))
    raw = 1 << n
    inc = increasing(n)
    pairs = ordered_pairs(n + 2)
    implications = set()
    count = 0
    for g, h in product(inc, increasing(n + 1)):
        state = [kind(g, h, n, w) for w in words]
        assert sorted(w % raw for w in words if not state[w]) == list(range(raw))
        for f in inc:
            # Arbitrary suffix off the realized graph. A strict comparison
            # accesses two different entries. Its possible outputs extend
            # independently, so test all completions without listing them.
            choices = [(2*c, 2*c + 1) if c else (bit(f, w % raw),)
                       for w, c in enumerate(state)]
            for x, y in pairs:
                implications.update(product(choices[x], choices[y]))
            count += 1 << (len(words) - raw)
    candidates = [t for t in range(256) if t & 3 == 2]  # pass through on honest words
    survivors = [t for t in candidates
                 if all(bit(t, a) <= bit(t, b) for a, b in implications)]
    # Each two-bit chunk encodes the correction on suffix values zero and one.
    assert survivors == [0b00110010, 0b11110010]
    print(n, "raw bits:", count, "completions, priority rules", survivors)


def reconvergence():
    # Raw x,z. Cut the outputs of u = NOT x and v = NOT (u OR z).
    # The last NOT tests (u AND z) OR (x AND u AND v).
    def table(w):
        x, z, u, v = w
        suffix = (z | v) & (1 ^ ((u & z) | (x & u & v)))
        complete = (x | u) & (u | z | v)
        conflict = (x & u) | ((u | z) & v)
        return (complete & suffix, conflict | suffix,
                complete & (conflict | suffix), conflict | (complete & suffix))

    for x, z in product(range(2), repeat=2):
        u = 1 - x
        v = 1 - (u | z)
        assert table((x, z, u, v)) == (x,) * 4
    assert table((1, 0, 0, 1))[0] > table((1, 0, 1, 1))[0]
    assert table((0, 1, 0, 0))[1] > table((0, 1, 1, 0))[1]
    assert table((0, 1, 0, 1))[2:] == (0, 1)
    for x, y in ordered_pairs(4):
        a, b = (table(tuple(bit(w, i) for i in range(4))) for w in (x, y))
        assert all(a[i] <= b[i] for i in (2, 3))
    print("Reconvergent circuit checked, with a fall for each one-sided repair.")


if __name__ == "__main__":
    reconvergence()
    rules(1)
    rules(2)
