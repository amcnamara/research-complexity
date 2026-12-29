"""Finite exposure checks. No search for a bank or a completion."""

from collections import Counter
from itertools import product

from audit import sum3


def uniform_images():
    # All symmetric three-dimensional forms. Entries on different rows
    # of one form are dependent. Every single direction is uniform.
    forms = [((a, b, c), (b, d, e), (c, e, f))
             for a, b, c, d, e, f in product(range(3), repeat=6)]
    for v in product(range(3), repeat=3):
        if any(v):
            assert set(Counter(sum3(v, form) for form in forms).values()) == {27}
    print("729 symmetric forms, all 26 directions uniform.")


def prefix_count():
    # One row exposed per block in dimension four, cap one and m = 3.
    # States are the zero space and the forty lines. Discard invalid steps.
    rows = list(product(range(3), repeat=4))
    zero = (0,)*4
    line = {v: tuple(x*next((a for a in v if a), 0) % 3 for x in v) for v in rows}
    assert len(set(line.values())) == 41
    counts = Counter({zero: 1})
    for length in range(1, 11):
        after = Counter()
        for state, mult in counts.items():
            for v in rows:
                if state == zero:
                    after[line[v]] += mult
                elif line[v] in (state, zero):
                    after[state] += mult
        counts = after
        total = sum(counts.values())
        assert total == 1 + 40*(3**length - 1)
        assert 9**length * total <= (2*len(rows))**length * 9**4
    print("Ten prefixes, surviving sequences =", total)


def constants():
    count = 0
    for n in (2**k for k in range(24, 70)):
        for divisor in (1, 2, 3, 16, 64, 1000):
            s = n // divisor
            a = (64*n + s-1) // s
            m0 = (2**16*n*n + s*s-1) // (s*s)
            if m0 > s//8:
                continue
            for m in (m0, (m0+s//8)//2, s//8):
                q = 3*m//4
                ell = s-q
                # Replace 2^ell by 3^ell. Clear the denominators a and 10.
                assert 10*a*(a*n+s*q+ell) + a*s*m <= 10*(m-a)*(ell*a-n)
                count += 1
    print("Union-bound inequalities =", count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    uniform_images()
    prefix_count()
    constants()
