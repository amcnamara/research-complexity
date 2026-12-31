"""Finite stress tests for charging the same physical ancestors by layer."""
from itertools import combinations, product
from functools import reduce
from operator import or_


def rank(rows):
    space = {0}
    for v in rows:
        if v not in space:
            space |= {u ^ v for u in space}
    return len(space).bit_length()-1


def partitions():
    # Columns 0,1 read the first coordinate of two rows, 2,3 the second.
    bases = pairs = cuts = 0
    for a in product(range(16), repeat=4):
        if rank(a) != 4:
            continue
        bases += 1
        count = 0
        for left in combinations(range(4), 2):
            right = tuple(i for i in range(4) if i not in left)
            if rank(a[i] & 3 for i in left) < 2 or rank(a[i] >> 2 for i in right) < 2:
                continue
            pairs += 1
            count += 1
            # A fixed marked port can take its value anywhere.
            for b, shift in ((left, 0), (right, 2)):
                x, y = (a[i] >> shift & 3 for i in b)
                for p, q in product((0, 1), repeat=2):
                    core = [(x*i) ^ (y*j) for i, j in product((0, 1), repeat=2)
                            if p*i == q*j]
                    assert reduce(or_, core).bit_count() >= 2 - int(bool(p or q))
                    cuts += 1
        assert count % 2 == 1
    assert bases == 20160
    print('bases, complementary pairs of blocks, port checks', bases, pairs, cuts)


def deficit():
    # One exposed port, three pivots, two requests per pivot.
    n = passed = 0
    for masks in product(range(16), repeat=3):
        n += 1
        def size(s):
            return reduce(or_, (v for i, v in enumerate(masks) if s >> i & 1),
                          0).bit_count()
        # With one mark require enough neighbors for every pair and triple.
        # Count each of four possible shared groups as two distinct gates.
        if any(size(s) < s.bit_count() for s in (3, 5, 6, 7)):
            continue
        worst = max(range(8), key=lambda s: s.bit_count() - size(s))
        assert worst.bit_count() < 2
        assert all(size(s) >= s.bit_count() for s in range(8) if not s & worst)
        passed += 1
    print('neighborhood tables, passed premise', n, passed)


def fixture():
    # The three rows in paired_fields.py, with an explicit basis.
    a = [[1+int(j//2 == i) for j in range(6)] for i in range(3)]
    basis = [0b110000, 0b001100, 0b000011, 0b010101]
    assert rank(basis) == 4
    for v in basis:
        assert all(sum(row[j] for j in range(6) if v >> j & 1) % 2 == 0 for row in a)
    scale = 1000
    t = -scale
    total = 0
    for table in range(4096):
        records, visits = [], []
        for i in range(2):
            lam = (i + 1, -2*i - 2, 4 + i)
            pay = []
            for j in range(6):
                bit = table >> (6*i+j) & 1
                correction = sum(u*row[j] for u, row in zip(lam, a))
                for b in range(2):
                    p = (scale if b == bit else -7) + correction
                    left, right = 5*p+2*t, 4*p+2*t
                    assert left*right > 0 and (left > 0) == (bit == b)
                    pay.append((max(left, 0) - max(right, 0),
                                5*int(left > 0) - 4*int(right > 0)))
            for v in basis:
                terms = [j for j in range(6) if v >> j & 1]
                score = t*len(terms)
                for u, row in zip(lam, a):
                    score -= 2*u*(sum(row[j] for j in terms)//2)
                score += sum(pay[2*j+b][0] for j in terms for b in range(2))
                assert score == 0
                rec = sum(pay[2*j+b][1] << (12*i+2*j+b) for j in terms for b in range(2))
                assert rec.bit_count() == len(terms)
                records.append(rec)
                visits.append({(i,j,b,slot) for j in terms for b in range(2) for slot in range(2)})
                total += 1
        assert rank(records) == 8
        assert all(visits[i].isdisjoint(visits[i+4]) for i in range(4))
        assert sum(map(len, visits)) == 72 and len(set.union(*visits)) == 48
    print('copy tables, tied records, visits vs actual earlier maxima',4096,total,72,48)


if __name__ == '__main__':
    partitions()
    deficit()
    fixture()
