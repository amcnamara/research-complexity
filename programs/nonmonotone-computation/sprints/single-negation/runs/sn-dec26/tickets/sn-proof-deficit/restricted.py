"""Small version of (18) with a one-bit datum and a one-bit witness.

One block of length two per side, three core bits, two flags and private
group lengths 4 and 3 give m=12, d=4, a=3, b=4. The asymptotic proof
uses larger powers of two.
"""
from itertools import combinations, product

M = 12
FULL = (1 << M)-1
CORE = 7
S, T = 8, 16
R = 15 << 5
A, B = 3, 4
D = (M-1).bit_length()
J = R.bit_count()-A
LIMIT = D-J


def combinations_of_labels(budget):
    for k in range(budget+1):
        for positions in combinations(range(M), k):
            yield sum(1 << i for i in positions)


def accepted(words, private, k):
    return any(words & (1 << u) and private & (1 << (k+1-u)) for u in range(2))


def test(z, rows, left):
    if z & S and z & T:
        return True
    if not z & (S if left else T):
        return False
    # The exact middle core has one selected position on the left
    # and the complementary two positions on the right. Indicators
    # are positive products on the designated positions.
    for bit, row in enumerate(rows):
        core = 1 << bit if left else CORE ^ (1 << bit)
        if z & core == core and accepted(row[0 if left else 1], z, 5 if left else 9):
            return True
    return False


def closure(seeds):
    # Truth table with bit z for word z.
    out = sum(1 << z for z in seeds)
    for i in range(M):
        step = 1 << i
        ones = ((1 << (1 << M))-1) // ((1 << step)+1) << step
        out |= (out << step) & ones
    return out



def axis(rows, yes, no):
    words = range(64)

    def f(x):
        return x.bit_count() > 3 or (x.bit_count() == 3 and x & 1)

    def active(x):
        return x.bit_count() == 3

    top = S | T | CORE

    def data(u):
        return S | (1 << u)

    def exterior(x):
        if active(x):
            side = 0 if f(x) else 1
            u, w = (x >> 1) & 1, (x >> 2) & 1
            if rows[u][side] >> w & 1:
                return data(u)
        return top if f(x) else 0

    def labels(x, y):
        return (top if f(y) else exterior(x)) | (R if f(x) or y else 0)

    for x in words:
        source = (x.bit_count() > 3 or
                  (x.bit_count() >= 3 and (x >> 1).bit_count() < 3))
        assert bool(f(x)) == source
        for i in range(6):
            assert exterior(x) & ~exterior(x | (1 << i)) == 0
        for y in words:
            z = labels(x, y)
            forced = yes if f(x) or f(y) else no
            assert forced >> z & 1

    for guard in (False, True):
        domain = [x for x in words if not guard or active(x)]
        false_axes = {z for v in domain if not f(v) for z in (labels(0, v), labels(v, 0))}
        assert {z for z in false_axes if z.bit_count() >= R.bit_count()} == {R}
        win, lose = set(), set()
        for x in domain:
            b = labels(x, 0) & ~R
            if f(x) and b.bit_count() <= LIMIT:
                win.add(b)
            if not f(x) and b.bit_count() < D:
                lose.update(y for y in combinations_of_labels(LIMIT) if y & ~b == 0)
        assert win.isdisjoint(lose)
        for u, (w, l) in enumerate(rows):
            assert (data(u) in win) == bool(w)
            assert (data(u) in lose) == bool(l)


def verify():
    assert M == A+B+1+D and J == 1 and LIMIT == 3
    rowtypes = [(0, 0)] + [(u, 0) for u in range(1, 4)] + [(0, u) for u in range(1, 4)]
    pairs = forced = holes = 0
    for rows in product(rowtypes, repeat=2):
        yes = closure(z for z in combinations_of_labels(A) if test(z, rows, True))
        right = closure(z for z in combinations_of_labels(B) if test(z, rows, False))
        no = int(format(right, f'0{1 << M}b')[::-1], 2)
        assert not yes & no
        assert no >> R & 1
        top = S | T | CORE
        assert top.bit_count() > LIMIT and yes >> (R | top) & 1
        for bit, (win, lose) in enumerate(rows):
            added = S | (1 << bit)
            assert added.bit_count() <= LIMIT and not added & R
            z = R | added
            assert bool(yes >> z & 1) == bool(win)
            assert bool(no >> z & 1) == bool(lose)
            forced += bool(win or lose)
            holes += not (win or lose)
        axis(rows, yes, no)
        pairs += 1
    print("axis pairs", 64*64*pairs, "axis domains", 2*pairs)
    print("pairs", pairs, "words", pairs*(1 << M), "forced", forced, "holes", holes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    verify()
