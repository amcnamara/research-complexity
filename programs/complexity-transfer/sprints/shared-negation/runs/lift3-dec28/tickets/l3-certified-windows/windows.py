"""Exhaustive small control for the affine recursion, selectors and two tail guards."""
from functools import cache
from itertools import product

# Two four-point lists read as raw bits. A further 22 switches contribute
# their weight independently. The count table is symmetric on these switches.
EXTRA = 22
WORDS = [(a, b, r) for a, b, r in product(range(16), range(16), range(EXTRA + 1))]
ONES = (1 << len(WORDS)) - 1
PLANES = tuple(x for x in range(16) if x.bit_count() == 2)
SPACES = tuple(x for x in range(1, 16) if x.bit_count() != 3)
GATES = 0


def both(*xs):
    global GATES
    GATES += max(0, len(xs) - 1)
    out = ONES
    for x in xs:
        out &= x
    return out


def either(*xs):
    global GATES
    GATES += max(0, len(xs) - 1)
    out = 0
    for x in xs:
        out |= x
    return out


def truth(fn):
    return sum(1 << i for i, args in enumerate(WORDS) if fn(*args))


def hull(mask):
    return mask if mask.bit_count() < 3 else 15


def dimension(space):
    return max(0, space.bit_count().bit_length() - 1)


def meet(a, b):
    return any(a >> i & b >> (i ^ 3) & 1 for i in range(4))


def list_flags(side):
    raw = [truth(lambda a, b, r: (a, b)[side] >> i & 1) for i in range(4)]
    return [either(raw[i], both(*(raw[j] for j in range(4) if i != j))) for i in range(4)]


FLAGS = tuple(map(list_flags, range(2)))


@cache
def points(s, mask):
    return tuple(FLAGS[s][i] if mask >> i & 1 else 0 for i in range(4))


@cache
def dim_cuts(s, mask):
    z = points(s, mask)
    return (either(*z), either(*(both(z[i], z[j]) for i in range(4) for j in range(i))),
            both(*z))


@cache
def rank_cut(u, v, j):
    if j <= 0:
        return ONES
    if j > 4:
        return 0
    a, b = (ONES,) + dim_cuts(0, u)[1:], (ONES,) + dim_cuts(1, v)[1:]
    return either(*(both(a[i], b[j - i]) for i in range(3) if 0 <= j - i <= 2))


@cache
def live(u, v):
    return both(dim_cuts(0, u)[0], dim_cuts(1, v)[0])


@cache
def outside(s, m, h):
    return either(*(p for i, p in enumerate(points(s, m)) if not h >> i & 1))


@cache
def clipped(u, v, start, width):
    if not u or not v:
        return 0
    if width == 0 or start + width <= 0 or start > 4:
        return both(live(u, v), rank_cut(u, v, start))
    # Exact-space signed DNF. Every negative literal is replaced by a
    # recursive positive signal on an intersection, retaining the start.
    choices = []
    for side, mask in enumerate((u, v)):
        literals = {}
        for h in PLANES:
            child = (u, v & h) if side else (u & h, v)
            literals[h] = (clipped(*child, start, width - 1), outside(side, mask, h))
        choices.append({s: both(*(literals[h][int(bool(s & ~h))] for h in PLANES))
                        for s in SPACES})
    term = either(*(both(choices[0][a], choices[1][b])
                    for a, b in product(SPACES, repeat=2) if meet(a, b)))
    return both(live(u, v), rank_cut(u, v, start),
                either(rank_cut(u, v, start + width), term))


def thresholds(bits):
    out = [ONES]
    for x in bits:
        out = [ONES] + [either(a, both(x, b)) for a, b in zip(out[1:] + [0], out)]
    return out


def lift(g, z, width):
    return either(*(both(clipped(15, 15, j - width, width), g[z-j])
                    for j in range(max(0, z - EXTRA), min(z, 4 + width) + 1)))


def label(a, b, r):
    return (dimension(hull(a)) + dimension(hull(b)) + r) // 7


def answer(a, b):
    return meet(hull(a), hull(b))


def main():
    # One representative of each exterior weight. The recurrence above
    # counts any permutation by induction in the number of bits.
    ext = thresholds([truth(lambda a, b, r: r > j) for j in range(EXTRA)])
    full = [either(*(both(rank_cut(15, 15, i), ext[j-i])
                     for i in range(5) if 0 <= j-i <= EXTRA))
            for j in range(29)]
    for j in range(29):
        assert full[j] == truth(lambda a, b, r: dimension(hull(a)) + dimension(hull(b)) + r >= j)
    cases = 0
    for low in range(4):
        for high in range(low, 4):
            z = 7 * (high + 1)
            got = either(full[z], both(full[7*low], live(15, 15),
                                       lift(ext, z, z - 7*low)))
            expected = truth(lambda a, b, r: label(a, b, r) > high or
                             (label(a, b, r) >= low and answer(a, b)))
            assert got == expected, (low, high, (got ^ expected).bit_count())
            cases += len(WORDS)
    print("sliding windows", cases, "including empty groups, gate calls", GATES,
          "shared states", clipped.cache_info().currsize)

    # Among all group hulls the rank of the first-coordinate projection
    # varies independently of its loss. Recover only the projected rank
    # answers needed in each interval, with all other indices adversarial.
    def image(s):
        return {i & 1 for i in range(4) if s >> i & 1}

    def split(s):
        r = len(image(s)) - 1
        return r, dimension(s) - r

    orders = 0
    for a, b in product(SPACES, repeat=2):
        if a & ~b == 0:
            assert all(x <= y for x, y in zip(split(a), split(b)))
            orders += 1
    assert split(1) == (0, 0) and split(5) == (0, 1) and split(3) == (1, 0)
    assert image(1) == image(5)
    checked = 0
    for a, b in product(SPACES, repeat=2):
        r, d = (sum(v) for v in zip(split(a), split(b)))
        ans = bool(image(a) & image(b))
        for lo in range(r + d + 1):
            for hi in range(r + d, 5):
                for wrong in (False, True):
                    given = [ans if lo <= r+i <= hi else wrong for i in range(hi+1)]
                    assert any(i <= d and r+i >= lo and t for i, t in enumerate(given)) == ans
                    checked += 1
    print("loss comparisons", orders, "guard checks", checked)


if __name__ == "__main__":
    main()
