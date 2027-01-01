"""Check the supplied switch certificates and internal facet separation."""

from fractions import Fraction as F
from itertools import combinations, product


def columns(k):
    count = 3*k + 4
    for j, sign in product(range(count), (0, 1)):
        s = [sign if i <= j else 1-sign for i in range(count)]
        v = 2*s[-1]
        p = F(1, 2) if sign and j == count-2 else s[-2]
        r = s[-4]
        l = s[-3]*(F(1, 2)+v-p)
        rows = []
        for i in range(k):
            y, x = 1-s[3*i], s[3*i+2]
            bound = 1+v-x-y
            b = s[3*i+1]*bound
            rows.extend([y, 1-y, bound-b, b, 1-x, x])
        rows.extend([1-r, r, F(1, 2)+v-p-l, l, 1-p, p, 2-v, v])
        assert min(rows) >= 0 and len(rows) == 2*count
        yield rows


def certificate(k):
    table = list(columns(k))
    n = 6*k + 8
    assert len(table) == n
    assert all(table[i][i] > 0 for i in range(n))
    for i, j in combinations(range(n), 2):
        assert table[i][j] * table[j][i] == 0
    return n*(n-1)//2


def check_motion(k):
    # All non-final triples use x=y=1/4, b=1/4. V and the first cells
    # are the only possible tight rows outside the final table at these points.
    p = F(1, 4)
    checked = 0
    for r in (F(i, 8) for i in range(1, 8)):
        ends = [t for t in (0, p) if min(t, p-t, r-t, 1-p-r+t) >= 0]
        assert (0 if r <= F(1, 2) else p) in ends
        for t in ends:
            moved = min(r, F(1, 3)) if not t else max(r, F(2, 3))
            assert moved != F(1, 2)
            if r < p or r > 1-p:
                assert moved == r
        t = (max(0, p+r-1) + min(p, r))/2
        assert 0 < t < p
        for n in range(k+1):
            for mask in combinations(range(k+1), n):
                z = [0]*k
                if k in mask:
                    free = [j for j in range(k) if j not in mask]
                    assert free
                    z[free[0]] = min(t, p-t)/2
                Z = sum(z)/(2*k)
                v = Z or F(1, 8)
                assert v > 0 and min(v+t, v+p-t) > 2*Z
                assert all(0 <= h < F(1, 4) for h in z)
                assert all((v == Z if j == k else z[j] == 0) for j in mask)
                checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("cross entries checked in pairs", sum(map(certificate, (2, 3, 5, 10, 30))))
    print("patch perturbations", sum(map(check_motion, (2, 3, 5, 10))))
