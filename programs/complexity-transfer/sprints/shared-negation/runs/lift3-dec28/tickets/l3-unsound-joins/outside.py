"""Exterior slopes. Enumerate all binary triangle lists and an incidence star."""
from itertools import combinations, product


def row(mask):
    return [t for t in range(4) if mask & (1 << t)]


def odd(mask):
    ans = set(row(mask))
    for x, y, z in combinations(row(mask), 3):
        ans.add(x ^ y ^ z)
    return ans


def product_bit(a, b):
    return (a & b).bit_count() & 1


def triangle_check(lists, b):
    # Coordinates in order of increasing significance: xz, xy, yz.
    # Transmitting edges x then y. The exterior edge z has fixed slope b.
    demands = {b}
    parity = {0}
    for i in (2, 1, 0):
        choices = (0, 1) if i else (0,)
        edge = set()
        values = set()
        for h in demands:
            flags = {u: {product_bit(u + 2*h if i else h + 2*b, t)
                         for t in row(lists[i])}
                     for u in choices}
            for u in choices:
                if all(v == u or len(flags[v]) == 2 for v in choices):
                    if len(flags[u]) == 2:
                        return True
                    values.update(flags[u])
                    edge.add(u)
        demands = edge
        parity = {a ^ c for a in parity for c in values}
    return 0 in parity


def triangle():
    assignments = [(x + 2*z, x + 2*y, y + 2*z)
                   for x, y, z in product((0, 1), repeat=3)]
    total = compatible = projected = only_one = fails_with_zero = 0
    for lists in product(range(1, 16), repeat=3):
        total += 1
        allowed = list(map(odd, lists))
        ok = any(all(v in a for v, a in zip(word, allowed)) for word in assignments)
        full = all({v & 1 for v in a} == {0, 1} for a in allowed[1:])
        extra = sum(t >> 1 for i in (0, 2) for t in row(lists[i]))
        zero, one = (triangle_check(lists, b) for b in (0, 1))
        match = (zero and one) if extra else zero
        assert not match or ok
        if full:
            assert match == ok
        # The actual guard upper-bounds extra in the interval.
        for s in (0, 1, 2):
            if extra <= s:
                assert (zero if s == 0 else zero and one) == match
        for i, t in product(range(3), range(4)):
            extension = list(lists)
            extension[i] |= 1 << t
            assert not zero or triangle_check(extension, 0)
            assert not one or triangle_check(extension, 1)
        compatible += ok
        projected += full
        only_one += extra == 1
        fails_with_zero += not ok and zero
    assert fails_with_zero > 0
    print("triangle", total, "compatible", compatible, "full", projected,
          "one exterior permission", only_one, "false positives without b=1", fails_with_zero)


def star():
    # There are three exterior bits. Match up to two forms without
    # matching all assignments. A single parity 111 can touch all three.
    def image(forms, words):
        return {tuple(product_bit(w, f) for f in forms) for w in words}

    tested = vectors = 0
    for k in range(3):
        for forms in combinations(range(1, 8), k):
            expected = image(forms, range(8))
            assert image(forms, range(7)) == expected
            tested += 1
            vectors += len(expected)
    assert image((1, 2, 4), range(7)) != image((1, 2, 4), range(8))
    print("star form sets", tested, "vectors", vectors)


if __name__ == "__main__":
    triangle()
    star()
