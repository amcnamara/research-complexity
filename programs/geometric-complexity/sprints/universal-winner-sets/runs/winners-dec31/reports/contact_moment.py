"""Small exact checks for the deletion moment and the change of payment."""
from fractions import Fraction
from itertools import combinations
from math import comb


def moment():
    count = 0
    for d in range(1, 4):
        words = range(1 << d)
        disjoint = [[x for x in words if not a & x] for a in words]
        for f in range(1 << len(words)):
            rows = [a for a in words if f >> a & 1]
            hits = [sum((c & x).bit_count() == 1 for c in rows) for x in words]
            for limit in range(1, 5):
                for q in (2, 3):
                    w = Fraction(1, 2) - Fraction(1, 2**q)
                    total = 0
                    for a in rows:
                        prob = Fraction(sum(hits[x] < limit for x in disjoint[a]),
                                        len(disjoint[a]))
                        total += w**a.bit_count() * prob**q
                    assert total <= 4 * q * limit
                    if limit == 1:
                        assert total <= 1
                    count += 1
    return count


def codes(m):
    n = m
    while comb(n, n // 2) < 2**m:
        n += 1
    return [sum(1 << i for i in sel)
            for sel in combinations(range(n), n // 2)][:2**m]


def contacts():
    counts = [0, 0, 0]
    for d in range(2, 7):
        words = range(1 << d)
        q = d.bit_length() - 1
        for e in range(d + 1):
            blocks = [(i, min(d-i, q)) for i in range(e, d, q)]
            code = [0] * len(words)
            for i, size in blocks:
                tab = codes(size)
                width = max(tab).bit_length()
                for a in words:
                    code[a] = (code[a] << width) | tab[(a >> i) % (1 << size)]
            n = max(code).bit_length()
            for a in words:
                for c in words:
                    diff = code[a] & ~code[c]
                    assert bool(diff) == (a >> e != c >> e)
                    loss = ((d+1-a.bit_count())*(a & ~c).bit_count()
                            + a.bit_count()*(c & ~a).bit_count())
                    assert d*n*loss >= a.bit_count()*diff.bit_count()
            for a in range(1, len(words)):
                for x in range(1, len(words)):
                    if a & x:
                        continue
                    deleted = 0
                    for c in words:
                        if (c & x).bit_count() != 1:
                            continue
                        r = code[a] & ~code[c]
                        if not r:
                            deleted += 1
                            continue
                        pos = r & -r
                        assert not code[c] & pos
                        for b in words:
                            u = int(bool(b & c & x))
                            z = int(bool(code[b] & pos))
                            changes = (z, (1-u)*(1-z), -u*z)
                            assert sum(changes) == 1-u
                            if a == b:
                                assert changes == (1, 0, 0)
                            counts[2] += 1
                        counts[1] += 1
                    j = (x % (1 << e)).bit_count()
                    assert deleted == j * 2**(e-j) < 2**e
                    counts[0] += 1
    return counts


if __name__ == "__main__":
    print("moment inequalities", moment())
    print("probes, surviving contacts, price identities", *contacts())
