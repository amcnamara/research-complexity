"""Small integer checks for the real row inequalities and the signed control."""
from itertools import combinations, product


def table(weight, variant):
    p = len(weight)
    rows = [tuple(a * int(i == j) for j in range(p))
            for a in weight for i in range(p)]
    # An invertible lower-triangular mixing, then a common affine term.
    if variant:
        for i in range(1, len(rows)):
            rows[i] = tuple(c + (1 if i % 2 else -1) * b
                            for c, b in zip(rows[i], rows[i-1]))
        for i in range(len(rows)):
            rows[i] = tuple(c - int(j == 0) * (i % 2)
                            for j, c in enumerate(rows[i]))
    return rows


def defects(rows, rank):
    if rank == 0:
        return sum(any(row) for row in rows)
    if rank == 1:
        return len(rows) - max(rows.count(row) for row in rows)
    # Nuisance coefficients (1, i) have independent pairs. An optimal
    # affine fit to whole rows therefore interpolates at least two.
    assert rank == 2

    def match(i, j, t):
        return all((j - i) * z == (j - t) * x + (t - i) * y
                   for x, y, z in zip(rows[i], rows[j], rows[t]))

    return min(sum(not match(i, j, t) for t in range(len(rows)))
               for i, j in combinations(range(len(rows)), 2))


def thin():
    tests = 0
    p, q = 3, 5
    for v in (False, True):
        for r in range(3):
            errors = [defects(table(a, v), r) for a in product(range(q), repeat=p)]
            for h in range(1, p+1):
                b = p*(p-h+1)-r
                for z in range(b):
                    good = sum(e <= z for e in errors)
                    assert (b-z)**(r+h) * good <= b**(r+h) * q**(p-h)
                    tests += 1
    return tests


def hats(length, scale, raw):
    assert length.bit_count() == 1
    x = min(max(raw, 0), length*scale)
    h = [length*scale-x, x]
    while len(h) <= length:
        assert sum(a != b for a, b in zip(h, h[1:])) <= 3
        odd = [min(a, b) for a, b in zip(h, h[1:])]
        h = [z for a, b, c in zip(h, [0]+odd, odd+[0])
             for z in (a-b-c, 2*c)][:-1]
        assert min(h) >= 0 and sum(h) == length*scale
        assert sum(t != 0 for t in h) <= 2
    for j, val in enumerate(h):
        assert val == length * max(0, scale-abs(x-j*scale))
    return h


def masks():
    checks = 0
    for length in (8, 32, 64, 256):
        for scale in range(4):
            for x in range(-1, scale*length + 2):
                hats(length, scale, x)
                checks += 1
    for m in (16, 23, 31):
        k = ((m+1)**2-1).bit_length()
        p = (m-k)//2
        n = 1 << ((m+1)**2-1).bit_length()
        for j in range(2*p*p):
            for s in (0, 1):
                a2, a1 = divmod(2*j+s, m+1)
                assert 0 <= a1 <= m and 0 <= a2 <= m
                # w_xz = 2*a_x and w_z = -1 at the square, z the low bit.
                h = hats(n, 1, a1+(m+1)*a2)
                assert h[2*j] - h[2*j+1] == (1-2*s)*n
                checks += 1
    return checks


if __name__ == "__main__":
    print("thinning bounds", thin())
    print("hat checks", masks())
