"""Exact checks of TRANSFER §1 and the three published controls.

Run from the repository root with python3 -B. Only scalar observations and
small predetermined examples are tested. There is no graph input or search.
"""

import hashlib
import subprocess
from itertools import product
from math import comb


def source():
    revision = "c691460ccd4b460f8770211cf61912e67aab2ca0"
    path = "programs/geometric-complexity/sprints/parity-of-optimization/TRANSFER.md"
    original = subprocess.check_output(["git", "show", f"{revision}:{path}"])
    section = b"".join(original.splitlines(keepends=True)[:31])
    digest = hashlib.sha256(section).hexdigest()
    assert digest == "1aca8da72d047167975a8767363aff4b9fefaf2eb3f017755205e201ec156363"
    print("TRANSFER lines 1-31", digest)


def signed_rows():
    # Include noncanonical representatives, negative shifts and ties.
    big = 2**257 - 1
    sample = (-big, *range(-3, 4), big)
    records = ties = 0
    for a, b, c, e in product(sample, repeat=4):
        x, z = a - b, c - e
        ties += x == z
        for value, left, right in (
            (x + z, a + c, b + e),
            (x - z, a + e, b + c),
            (max(x, z), max(a + e, c + b), b + e),
        ):
            assert left - right == value
            assert left + right == value + 2 * right
            assert (left + right) % 2 == value % 2
            records += 1
    assert max(1, 2) % 2 != max(1 % 2, 2 % 2)
    print("signed rows", records, "maximum ties", ties)


def independent_widths():
    # Fixed n = D = 1. No loop over objective values or width-dependent graph.
    widths = (1, 2, 7, 31, 64, 127, 257, 1024, 4096, 65537)
    depth = 257
    for b in widths:
        magnitude = 2**b - 1
        assert (2 * magnitude).bit_length() == b + 1  # ceil log2(2M+1)
        for sign in (-1, 1):
            w = sign * magnitude
            assert max(0, w).bit_length() == (b if sign > 0 else 0)
            for j in range(depth + 1):
                assert w.bit_length() == b + j
                if j < depth:
                    w += w
    assert (2 * 0).bit_length() == 0
    print("widths", len(widths), "largest magnitude width after doubling", max(widths) + depth)


def score_records():
    # t and u are counts, not vertex labels. Test each record separately.
    records = zero_hits = 0
    for m in range(1, 17):
        assert m + 1 + comb(m, 2) + m == (m + 1) * (m + 2) // 2
        for k in range(1, m + 1):
            assert max(1, abs(1 - k*k), 2, 3, 2*k) <= (m + 1)**2
            for t in range(m + 1):
                pairs = comb(t, 2)
                for u, y in product(range(pairs + 1), (0, 1)):
                    expanded = -t + (1 - k*k)*y - 2*(pairs - u) - 3*u + 2*k*t*y
                    assert expanded == y - (t - k*y)**2 - u
                    assert expanded <= 1
                    assert (expanded == 1) == (y == 1 and t == k and u == 0)
                    if y == t == 0:
                        assert expanded == 0
                    zero_hits += y == 1 and expanded == 0
                    records += 1
    print("aggregate scores", records, "zero scores with y=1", zero_hits)


def controls():
    # Invisible terms. A fixed starting exponent vector suffices for the test.
    offset = (1, 0, 1)
    residues = {
        tuple((i + j) % 2 for i, j in zip(offset, term))
        for term in product(range(3), repeat=3)
    }
    assert residues == set(product(range(2), repeat=3))
    for w in product(range(-4, 5), repeat=3):
        assert sum(max(0, x, 2*x) for x in w) == 2 * sum(max(0, x) for x in w)

    # D = 10. Test both sides of each tie at the same final maximum.
    directions = set()
    for tail in product((-1, 1), repeat=9):
        first = sum(x for x in tail if x > 0)
        other = sum(max(0, x) for x in tail)
        assert first == other
        assert max(first - 1, other) == other < max(first + 1, other)
        directions.add((1,) + tuple(int(x > 0) for x in tail))
    assert len(directions) == 2**9

    # K_{2,2}. These are the two permutation weights, including a negative tie.
    fixtures = [
        ((-2, -1, -2, -1), (-3, -3)),
        ((2, 1, 0, -2), (0, 1)),
        ((3, -2, 1, -1), (2, -1)),
    ]
    changed = 0
    for (a, b, c, d), pair in fixtures:
        assert (a + d, b + c) == pair
        value = max(pair)
        shifted = value + sum(max(0, x, 2*x) for x in (a, b, c, d))
        changed += shifted != value
        assert shifted % 2 == value % 2
    assert changed == 2
    print("residues", len(residues), "directions", len(directions),
          "matching fixtures", len(fixtures), "changed exact values", changed)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    source()
    signed_rows()
    independent_widths()
    score_records()
    controls()
