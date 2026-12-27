"""Promise scans and their off-promise controls, with addresses numbered from zero."""

from itertools import combinations, product
from math import comb


def scan(row, left, right, top):
    # row is F on D=0. Each symbol is overwritten after its last use.
    row = list(row)
    eq = dominates = True
    seen = set()
    for i, value in enumerate(left):
        eq &= row[i] == value
        dominates &= row[i] <= value
        if i >= len(row) - top:
            seen.add(value)
        row[i] = value
    agree = True
    for i, value in enumerate(right):
        agree &= value == row[i]
    return agree and (eq or (len(seen) == 1 and dominates))


def repeated():
    rows = columns = differing = last = escaped = 0
    for k, d in ((1, 1), (2, 2)):
        top = 1 << d
        span = 1 << (2*k)
        size = top * span

        def template(a, core):
            return tuple(int(x & a == a) * b for x in range(span) for b in core)

        samples = [(sum(1 << (2*i + h) for i, h in enumerate(which)), core)
                   for which in product(range(2), repeat=k)
                   for core in product(range(2), repeat=top) if len(set(core)) == 2]
        for a, core in samples:
            f = template(a, core)
            rows += 1
            for b, y in samples:
                q = template(b, y)
                assert scan(f, q, q, top) == ((a, core) == (b, y))
                columns += 1
            for t in range(span):
                q = template(t, [1] * top)
                assert scan(f, q, q, top) == (a & t == t)
                columns += 1
            if k == 1:
                words = list(product(range(2), repeat=size))
                for x in words:
                    for y in words:
                        if x != y:
                            assert not scan(f, x, y, top)
                            differing += 1
            for b in range(1, min(8, size) + 1):
                for tail in product(range(2), repeat=b):
                    assert scan(f, f, f[:-b] + tail, top) == (tail == f[-b:])
                    last += 1
            # The core alone can be obtained by forcing the guard wire.
            y = template(0, core)
            assert not scan(f, y, y, top)
            escaped += 1
    print('rows, equal-half tests, unequal halves, short tails, escaped YES',
          rows, columns, differing, last, escaped)


def orientation():
    edges = 0
    for chosen in combinations(range(9), 5):
        addr = [4*g + 1 + (i % 2) for i, g in enumerate(chosen)]
        for j in range(1, len(chosen)):
            before, after = addr[j-1:j+1]
            if before % 2:
                before ^= 3
                after ^= 3
            assert before < after and before % 2 == 0 and after % 2 == 1
            edges += 1
    cases = 0
    for n in (128, 192, 256):
        for s in (n*n, 2*n*n, 1 << (n//8)):
            # Integer variant with a rounded-up numerator.
            r = (16 * s * (s - 1).bit_length() + n - 1) // n
            w = n + s + 2
            assert ((1 << (n//2 - 2)) // r).bit_length() - 1 >= n // 3
            assert ((1 << (n//2 - 2)) // r).bit_length() * r - r > (
                w.bit_length() + s * (3*w*w).bit_length())
            cases += 1
    print('adjacent orientation cases, counting samples', edges, cases)


def comparisons():
    checks = 0
    for pair in combinations(range(4), 2):
        query = tuple(int(any(i & (1 << z) for z in pair)) for i in range(128))
        for beta in range(2):
            end = (beta,) + query[2:]
            assert (end[0] == end[16]) == (beta == int(0 in pair))
            checks += 1
    assert checks == 2 * comb(4, 2)
    print('six-ending decisions', checks)

    def first(y, z):
        return next((i for i in range(len(y)) if y[i] != z[i]), None)

    triples = 0
    for n in range(1, 6):
        words = list(product(range(2), repeat=n))
        for x, y, z in product(words, repeat=3):
            left, right = first(x, y), first(z, y)
            ok = left is None or left != right
            witness = (x == y or any(x[:i] == y[:i] and x[i] != z[i] for i in range(n)))
            assert ok == witness
            if x == z:
                assert ok == (x == y)
            triples += 1
    print('separate-cut first-disagreement triples', triples)


if __name__ == '__main__':
    repeated()
    orientation()
    comparisons()
