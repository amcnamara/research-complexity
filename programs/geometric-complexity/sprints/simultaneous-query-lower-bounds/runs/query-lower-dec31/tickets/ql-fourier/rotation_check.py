"""Exact vector control for (18)-(19). All arithmetic is integral after one scaling."""
from fractions import Fraction
from checks import rank
from normal_check import first, second
from jump_check import char

m, q, scale = 4, 7, 17
rows, words = 1 << (m-1), 1 << q
signs = [[1]+[char(s, 1 << i) for i in range(m-1)]+[char(y, 1 << i) for i in range(q)]
         for s in range(rows) for y in range(words)]
high = [a for a in range(words) if a.bit_count() >= 2]


def basis():
    # The two-output untagged basis is sheared so that every column
    # has two linearly independent scalar components on the chart.
    result = []
    for j in range(q+1):
        for t in range(rows):
            for a, b in ((1, 1), (1, 2)):
                z = [(a*int(s == t), b*int(s == (t ^ 1))) for s in range(rows)]
                result.append((j, z))
    return result


def prepare():
    table = basis()
    prepared = [[] for _ in table]
    for s in range(rows):
        # This test only needs the old tags and the private tags with
        # nonzero discrepancy on this row, without translations.
        distinct = iter(high[q+1:])
        for i, (j, z) in enumerate(table):
            row = (first if j else second)(s)
            d = tuple(sum(v*z[t][h] for t, v in row) for h in range(2))
            private = next(distinct) if any(d) else None
            prepared[i].append((z[s], d, (1 << j) >> 1, high[j], private))
    return prepared


def walsh(row):
    # Invertible integer change of rows over the reals. Expose the sparse
    # high-degree coefficients first to avoid costly dense elimination.
    a = list(row)
    for j in range(q):
        stride = 2 << j
        for start in range(0, len(a), 2*stride):
            for i in range(start, start+stride):
                v, w = a[i], a[i+stride]
                a[i], a[i+stride] = v+w, v-w
    return [a[h] for mask in reversed(range(words)) for i in range(2*mask, len(a), 2*words)
            for h in (i, i+1)]


def calculate(prepared, denominator, parameter, pivots=None):
    # lambda = parameter / denominator. Use a common scale for all three lists.
    square = denominator**2
    common = square+1
    c = common-2*parameter**2
    b = 2*parameter*denominator
    assert c*c+b*b == common**2
    columns, moments, patterns, residuals, projections = [], [], [], [], []
    for i, col in enumerate(prepared):
        rotate = pivots is None or i in pivots
        values = []
        for z, d, slot, old, private in col:
            start = len(values)
            for y in range(words):
                f = common*char(y, slot)
                old_term = (c if rotate else common)*char(y, old)
                strength = scale*(old_term+(b*char(y, private) if rotate and private else 0))
                values.append(tuple(f*v+strength*w for v, w in zip(z, d)))
            row = values[start:]
            moments.append((sum(a*b for a, b in row),) +
                           tuple(sum(v[h]**2 for v in row) for h in range(2)))
            for h in range(2):
                moments.append(tuple(sum(v[h]*char(y, mask) for y, v in enumerate(row))
                                     for mask in [0]+[1 << a for a in range(q)]))
        coeff = [[sum(v[h]*x[j] for v, x in zip(values, signs)) for j in range(m+q)]
                 for h in range(2)]
        projections.append(coeff[0]+coeff[1])
        residuals.append([len(values)*v[h]-sum(a*b for a, b in zip(coeff[h], x))
                          for v, x in zip(values, signs) for h in range(2)])
        columns.append([k for v in values for k in v])
        patterns.append([(a != 0, b != 0) for a, b in values])
    columns = [walsh(col) for col in columns]
    residuals = [walsh(col) for col in residuals]
    ranks = rank(columns), rank(projections), rank(residuals)
    target = 2*(m+q)
    loss = 0 if not parameter else (target if pivots is None else len(pivots))
    assert ranks == (len(columns), target, len(columns)-target+loss)
    mean = Fraction(sum(any(v) for f in patterns for v in f), len(signs))
    if pivots is None:
        scalar = [col[h::2] for col in columns for h in range(2)]
        rest = [col[h::2] for col in residuals for h in range(2)]
        delta = rank(scalar)-rank(rest)
        assert delta == (0 if parameter else m+q)
        print("step", parameter, "vector ranks", ranks, "scalar Delta", delta, "mean", mean)
    return (moments, patterns, projections), columns


if __name__ == "__main__":
    data = prepare()
    n = 10**40
    ref, base = calculate(data, n, 0)
    for step in (-1, 1):
        assert ref == calculate(data, n, step)[0]
    print("fixed pairs of conditional moment matrices", rows*len(data))

    # Values of the two affine tables at the empty set and singletons
    # (translate the second by xor 1), then both constants for every y slot.
    pivots = [2*(rows*j+t)+h for j in range(q+1)
              for t in ([0, 1, 2, 4] if not j else [0]) for h in range(2)]
    assert len(pivots) == 2*(m+q)
    for r in range(len(pivots)+1):
        selected = set(pivots[:r])
        other, moved = calculate(data, n, 1, selected)
        assert other == ref
        assert {i for i, (x, y) in enumerate(zip(base, moved)) if x != y} == selected
    print("pivot ranks and unchanged columns checked for all losses from 0 to", len(pivots))
