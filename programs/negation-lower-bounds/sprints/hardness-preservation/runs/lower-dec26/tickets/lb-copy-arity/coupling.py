"""Check the set inequalities and the two-copy covariance calculation."""
from itertools import product
from fractions import Fraction as Q


def subsets(x):
    a = x
    while a:
        yield a
        a = (a-1) & x
    yield 0


def deficiency():
    # Every set system on three by three incidences, every mask of possible
    # deletions Z, and every actual deletion contained in that mask.
    for mask in range(8):
        assert sorted(subsets(mask)) == [x for x in range(8) if not (x & ~mask)]
    count = nonempty = changed = 0
    for rows in product(range(8), repeat=3):
        def nbr(s):
            return ((rows[0] if s & 1 else 0) | (rows[1] if s & 2 else 0)
                    | (rows[2] if s & 4 else 0))
        for z in range(8):
            union = 0
            for deletion in subsets(z):
                fail = {s for s in range(1, 8)
                        if (nbr(s) & ~deletion).bit_count() < s.bit_count()}
                for s in fail:
                    if any(t in fail for t in subsets(s) if t != s):
                        continue
                    for older in range(8):
                        added = s & ~older
                        if not added:
                            continue
                        count += 1
                        new = nbr(s) & ~z & ~nbr(older)
                        assert new.bit_count() < added.bit_count()
                        changed += int(bool(new))
                    union |= s
            if union:
                nonempty += 1
                assert (nbr(union) & ~z).bit_count() < union.bit_count()
    return count, nonempty, changed


def covariance(d):
    # Directly sum the conditional second moment of a function f of the
    # two negative endpoint symbols, over all distinct inverse images.
    def square(f):
        values = list(product(range(d), repeat=2))
        norm = sum(f(i,j)**2 for i,j in values)
        assert sum(f(i,j) for i,j in values) == 0
        avg = sum((f(i,j)+f(k,l))**2 for i,j in values for k,l in values
                  if i != k and j != l)
        return Q(avg, 4 * (d-1)**2 * norm)
    def contrast(i):
        return int(i == 0) - int(i == 1)
    a = square(lambda i, j: contrast(i))
    b = square(lambda i, j: contrast(i) * contrast(j))
    assert a == (1 - Q(1, d-1))/2 and b == (1 + Q(1, (d-1)**2))/2
    assert max(a, b) <= Q(8, 15) < Q(9, 16)
    return a, b


if __name__ == "__main__":
    print("minimal increments, nonempty unions, positive increments", *deficiency())
    print("one- and two-factor squared correlations", *covariance(16))
    # Worst integer envelope for all b >= 10^7.
    assert Q(1, 10**7)*(64 + 32*(1 + 64 + 8*64)) < Q(1, 200)
    assert Q(2, 1 + Q(23, 24)**2) >= Q(33, 32)
