"""Exact finite test of Walsh transport on the split graph at prime 11."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product

P = 11
LEFT, RIGHT = P - 1, 2 * P - 1
Q = 59
ROWS = 12


def plus(f, g, scale=1):
    result = f.copy()
    for j, b in g.items():
        result[j] = result.get(j, 0) + scale * b
    return {j: b for j, b in result.items() if b}


# An affine form maps -1 (constant) or an old edge number to a coefficient.
ONE = {-1: 1}


def formula():
    """Return logical affine forms and the forbidden patterns of all clauses."""
    forms = []
    clauses = []

    def add(form):
        forms.append(form)
        return len(forms) - 1

    def site(edges):
        edges = edges[::-1]  # arbitrary incidence order at the split site
        prefix = {}
        prev = None
        for i, edge in enumerate(edges):
            prefix = plus(prefix, forms[edge])
            cur = add(prefix)
            if i == 0:
                clauses.extend([{edge: 1, cur: 0}, {edge: 0, cur: 1}])
            else:
                clauses.extend(
                    [
                        {prev: 1, cur: 0},
                        {edge: 1, cur: 0},
                        {prev: 0, edge: 0, cur: 1},
                        {prev: 1, edge: 1},
                    ]
                )
            prev = cur
        clauses.append({prev: 0})

    m = LEFT * RIGHT
    for edge in range(m):
        add({edge: 1})
    stars = [list(range(i * RIGHT, (i + 1) * RIGHT)) for i in range(LEFT)]
    stars += [list(range(i, m, RIGHT)) for i in range(RIGHT)]
    for star in stars:
        prefix = {}
        incoming = None
        for i, edge in enumerate(star):
            incident = [edge]
            if i:
                incident.append(incoming)
            prefix = plus(prefix, forms[edge])
            if i + 1 != len(star):
                a = add(plus(ONE, prefix, -1))
                incoming = add(prefix)
                incident.append(a)
                site([a, incoming])
            site(incident)
    assert len(forms) == 3 * (5 * m - 2 * (LEFT + RIGHT))
    assert len(clauses) == 36 * m - 15 * (LEFT + RIGHT)
    return forms, clauses


def matching_moment(forms):
    c = [1]
    for j in range(P - 1):
        c.append(c[-1] * pow(-1 - j, -1, P) % P)

    @cache
    def moment(indices):
        # Multiply the substituted characters. Discard collisions immediately.
        poly = {frozenset(): 1}
        for i in sorted(indices):
            next_poly = defaultdict(int)
            for key, weight in poly.items():
                for e, coeff in plus(ONE, forms[i], -2).items():
                    if e == -1 or e in key:
                        next_poly[key] += weight * coeff
                    elif all(
                        e // RIGHT != f // RIGHT and e % RIGHT != f % RIGHT for f in key
                    ):
                        next_poly[key | {e}] += weight * coeff
            poly = next_poly
        return sum(v * c[len(key)] for key, v in poly.items()) % P

    return moment


def line_code(nlogical):
    # Each logical mask is a line in 12 rows with 59 cells in each row.
    # Any two lines meet at most once. For b lines the XOR weight is
    # at least b*(12-(b-1)), hence at least 12 through b=11, and >=22
    # for b=2,...,11. This finite example uses its own expansion bounds.
    assert nlogical <= Q**2
    lines = []
    through = defaultdict(list)
    for i in range(nlogical):
        slope, intercept = divmod(i, Q)
        points = [j * Q + (slope * j + intercept) % Q for j in range(ROWS)]
        lines.append(sum(1 << a for a in points))
        for a in points:
            through[a].append(i)
    assert len(through) == Q * ROWS
    assert all((a & b).bit_count() <= 1 for a, b in combinations(lines, 2))

    @cache
    def decode(mask):
        # With <=5 lines each member still hits >=8 set bits. Outsiders
        # hit <=5. Re-encode to reject masks without a short preimage.
        counts = Counter()
        rest = mask
        while rest:
            bit = rest & -rest
            counts.update(through[bit.bit_length() - 1])
            rest ^= bit
        f = frozenset(i for i, count in counts.items() if count >= 8)
        for i in f:
            rest ^= lines[i]
        return f if rest == mask and len(f) <= P // 2 else None

    return lines, decode


def test_formula():
    forms, clauses = formula()
    lines, decode = line_code(len(forms))
    moment = matching_moment(forms)
    assert moment(decode(0)) == 1
    count = 0
    for pattern in clauses:
        # Original label indicator times 2^width, expanded in characters.
        terms = []
        for subset in product((0, 1), repeat=len(pattern)):
            mask = parity = 0
            for flag, i in zip(subset, pattern, strict=True):
                if flag:
                    mask ^= lines[i]
                    parity ^= pattern[i]
            terms.append((mask, (-1) ** parity))
        for shift in (0, lines[0], lines[next(iter(pattern))], 1):
            total = 0
            for mask, sign in terms:
                support = decode(mask ^ shift)
                if shift == 1:
                    assert support is None  # all logical columns have even weight
                else:
                    assert support is not None
                    total += sign * moment(support)
            assert total % P == 0
            count += 1
    return len(forms), len(clauses), Q * ROWS, count


def missing_margin():
    # Kernel-free identity A on 17 bits with a truncation at weight eight.
    # The point mass at the all-ones word kills [x_1=0] times every test.
    def at_ones(b):
        return (-1) ** len(b)

    def truncated(b):
        return at_ones(b) if len(b) <= 8 else 0

    t = set(range(9))
    assert at_ones(t) + at_ones(t ^ {0}) == 0
    assert (truncated(t) + truncated(t ^ {0})) * pow(2, -1, 17) % 17 == 9


if __name__ == "__main__":
    missing_margin()
    print("Logical bits, labels, seed bits, translated clauses", test_formula())
