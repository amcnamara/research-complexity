"""Finite checks of the pointer proofs. No input-dependent solver or packages."""

from collections import Counter
from itertools import product

WORDS = range(8)
ROWS = range(256)


def linear(a, u):
    # The high two bits of a store the target. Each triple stores one linear form.
    return ((a & u).bit_count() & 1) | ((((a >> 3) & u).bit_count() & 1) << 1)


def residual(a, u):
    return (a >> 6) ^ linear(a, u)


def check_three_points():
    for p in product(WORDS, repeat=3):
        images = Counter(tuple(residual(a, u) for u in p) for a in ROWS)
        n = 4 ** len(set(p))
        assert len(images) == n and set(images.values()) == {256 // n}
    for u, v in product(WORDS, repeat=2):
        # Equality and inequality of the two support bits.
        fake = (int(v == 0), int(u != 0))
        assert not ((u != 0) == (fake[0] == 0) and (v != 0) == (fake[1] == 0))
    print("512 ordered triples have equal fiber sizes, 64 fictitious tags invalid")


def contrast(a, r):
    return ((-3, 1, 1, 1) if a == 0 else (1, -1, 0, 0))[r]


def check_old_projection():
    # Three sites, fix observations at w=000 and z=111 in block notation.
    # For each row project the two off-site blocks down to assignments at z.
    # Compute each conditional expectation as an integer numerator.
    rows = [(a, b) for a, b in product(range(64), repeat=2)
            if linear(a, 1) ^ linear(b, 1) == 1]
    # b_i=01 gives residual 01 at w and 00 at z. Both tags are valid.
    totals = {(word, u, v): sum(contrast(word, 1 ^ linear(a, u) ^ linear(b, v))
                                 for a, b in rows)
              for word in (0, 1) for u, v in product(WORDS, repeat=2)}
    surviving = {}
    for tag in product(WORDS, repeat=3):
        mass = 1
        for i in range(3):
            other = tag[:i] + tag[i+1:]
            mass *= totals[(int(tag[i] != 0), *other)]
        if mass:
            surviving[tag] = mass
    count = len(rows)**3
    assert surviving == {(0, 0, 0): count, (1, 1, 1): count}
    assert count - sum(surviving.values()) == -count
    print("old one-tag weight: conditional mean -1 on the retained edge")


def check_path():
    # A fixed two-site control. Check every possible table entry, including
    # all guesses at a wrong prefix. Choices at a wrong prefix cannot affect
    # the retained edges, since both incoming pointers reject it.
    for a in ROWS:
        for p in ROWS:
            # The middle predecessor reads the prefix at the all-zero tag.
            middle_accepts = p == (residual(a, 0) << 6) | (a & 63)
            assert middle_accepts == (p == a)
            # The terminal predecessor uses its tag (u,v). Its prefix residual
            # only depends on v, so this covers all 64 terminal tags per p.
            for v in WORDS:
                restored = ((residual(a, v) ^ linear(a, v)) << 6) | (a & 63)
                assert (restored == p) == (p == a)

    inputs = choices = sinks = extras = extra_inputs = 0
    for a, c in product(ROWS, repeat=2):
        inputs += 1
        good = set()
        for u, v in product(WORDS, repeat=2):
            if ((u == 0) != (residual(a, v) == 0) and
                    (v == 0) != (residual(c, u) == 0)):
                good.add((u, v))
        assert len(good) % 2
        # Separate labels X, Y test their own residuals with no row access.
        xy = bool(residual(a, 0) and residual(c, 0))
        yx = residual(a, 1) == residual(c, 1) == 0
        extra_inputs += xy and yx
        for tag in good:
            choices += 1
            # All wrong-prefix edges have already been excluded above.
            forward = {"root": "middle", "middle": "terminal"}
            backward = {"middle": "root", "terminal": "middle"}
            if xy:
                forward["X"] = "Y"
            if yx:
                backward["Y"] = "X"
            decode = {"terminal": tag, "X": (0, 0), "Y": (1, 1)}
            edges = [(v, w) for v, w in forward.items() if backward.get(w) == v]
            sign = Counter(w for v, w in edges)
            sign.subtract(v for v, w in edges)
            assert sign.pop("root") == -1 and sign["middle"] == 0
            assert sign["terminal"] == 1 and sum(sign.values()) == 1
            for vertex, degree in sign.items():
                if degree:
                    assert decode[vertex] in good
                    sinks += degree == 1
                    extras += degree == -1
    assert inputs == 65536 and choices == 409600
    assert extra_inputs == 2304 and sinks == choices + extras
    print(f"{inputs} inputs, {choices} table choices, {extra_inputs} inputs with extra edge")
    print(f"{sinks} sinks and {extras} extra sources checked over table choices")


if __name__ == "__main__":
    check_three_points()
    check_old_projection()
    check_path()
