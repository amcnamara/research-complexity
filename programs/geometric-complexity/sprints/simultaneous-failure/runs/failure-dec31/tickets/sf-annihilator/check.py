"""Small exact checks of the mask calculations in closed.md. No lift assumed."""

from itertools import product


def signs(k):
    return tuple(product((-1, 1), repeat=k))


# Columns of beta are selector masks. Scales here test the loss split only.
MASKS = signs(2)
WORDS = signs(4)
SCALES = (32, 8, 2, 2)
NEG = tuple(product(MASKS, repeat=4))
EDGES = tuple((h, g) for h in range(2) for g in range(h + 1, 4))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def word(x, y, a, sign):
    return 1 - a * x + sign * (x - a) * y


def raw(beta, h, g, mask, sign):
    # Linear part of B on (1), without the normalizing constant.
    return (-SCALES[h] * dot(mask, beta[h])
            + sign * SCALES[g] * (dot(beta[h], beta[g]) - dot(mask, beta[g])))


def check_margins():
    margins = off = tilts = 0
    for h, g in EDGES:
        a, b = SCALES[h], SCALES[g]
        for mask, sign in product(MASKS, (-1, 1)):
            vals = [raw(beta, h, g, mask, sign) for beta in NEG]
            assert min(vals) == -2*a
            for beta, val in zip(NEG, vals):
                old = beta[h]
                assert (val == -2*a) == (old == mask)
                if sign == 1:
                    # Add opposite mismatch with multiplier (a-b)/a.
                    tilted = val + (a-b)*dot(mask, old) + 2*b
                    assert tilted == 4*b*sum(old[l] == beta[g][l] == -mask[l]
                                             for l in range(2))
                    tilts += 1
                for j, z in product(range(2), WORDS):
                    x, y = z[h], z[g]
                    target = word(x, y, mask[j], sign)
                    assert target in (0, 4)
                    assert target == word(y, x, sign*mask[j], sign)
                    mismatch = sum(old[l] != mask[l] for l in range(2))
                    common = word(x, y, old[j], sign)
                    correction = a*mismatch + (old[j]-mask[j])*x
                    residual = a*mismatch + sign*sum(
                        (old[l]-mask[l])*(b*beta[g][l]+(l == j)*y)
                        for l in range(2))
                    assert min(common, correction, residual) >= 0
                    assert common + correction + residual == val + 2*a + target
                    assert ((x-mask[j])*(1+y) ==
                            (word(x, y, mask[j], 1)-word(x, y, mask[j], -1))//2
                            - mask[j]*(1-mask[j]*x))
                    margins += 1
                    off += old != mask
    print(f"Positive margins {margins}, including {off} off-winner. Tilts {tilts}.")


def check_rectangle():
    # Actual tilted negative entries, with every other label neutral.
    columns = []
    for j, z in product(range(2), WORDS):
        cols = [[-1, -1], [-1, -1], [1, 1], [1, 1]]
        for h in range(4):
            cols[h][j] = z[h]
        columns.append(cols)
    rows = []
    for h, g, mask in product(range(2), (2, 3), MASKS):
        a, b = SCALES[h], SCALES[g]
        slacks = [raw(col, h, g, mask, 1)+(a-b)*dot(mask, col[h])+2*b
                  for col in columns]
        assert set(slacks) == {0, 4*b}
        rows.append(sum(1 << i for i, val in enumerate(slacks) if val))
    area = 0
    for prices in range(1, 1 << len(rows)):
        common = (1 << len(columns))-1
        for i, support in enumerate(rows):
            if prices & (1 << i):
                common &= support
        area = max(area, common.bit_count()*prices.bit_count())
    ones = sum(row.bit_count() for row in rows)
    assert (ones, area, ones//area) == (128, 8, 16)
    print(f"Negative rectangle test, {ones} positives, area {area}, cost {ones//area}.")


def check_reverse():
    count = 0
    for g, mask in product((2, 3), MASKS):
        winners = [beta for beta in NEG
                   if sum(raw(beta, h, g, mask, 1)+2*SCALES[h]
                          for h in range(2)) == 0]
        assert len(winners) == 16
        assert all(beta[0] == beta[1] == mask for beta in winners)
        for j in range(2):
            # The reversed commitment preserves every control word.
            surviving = {z[:2] for z in WORDS if z[g] == mask[j] and all(
                word(z[h], z[g], mask[j], 1) == 0 for h in range(2))}
            assert surviving == set(signs(2))
            count += 1
    print(f"Reversed commitments {count}.")


if __name__ == "__main__":
    check_margins()
    check_rectangle()
    check_reverse()
