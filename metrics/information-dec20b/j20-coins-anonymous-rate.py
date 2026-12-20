"""Integer and rational checks for deterministic list and log-pgf identities."""
from fractions import Fraction as F
from math import comb, prod, factorial


def keys(k):
    for total in range(k+1):
        for i in range(total+1):
            for j in range(total-i+1):
                for h in range(total-i-j+1):
                    yield (i, j, h, total-i-j-h)


def lists(d):
    m = d+1
    rows = [[], []]
    for j in range(m+1):
        row = (17*m+j, 15*m-j, 16*m, 16*m)
        assert sum(row) == 64*m and 0 < 3*min(row) <= 3*max(row) < 64*m
        rows[j % 2].append((comb(m, j), row))
    return rows


def power_sum(rows, key):
    return sum(count * prod(x**k for x, k in zip(row, key))
               for count, row in rows)


def entropy_product(rows):
    # At denominator D with K unsaturated rows, the summed cost is
    # K log2(D/3) - log2(this positive integer)/D.
    return prod(x**(x*count) for count, row in rows for x in row)


def witness(d):
    left, right = lists(d)
    size = 0
    for key in keys(d):
        v = power_sum(left, key)
        assert v == power_sum(right, key)
        if not sum(key):
            assert v == 2**d
        size += 1
    assert size == comb(d+4, 4)
    assert power_sum(left, (d+1,0,0,0)) != power_sum(right, (d+1,0,0,0))
    # Even-minus-odd entropy sign equals (-1)^d by the integral argument.
    a, b = entropy_product(left), entropy_product(right)
    assert (a-b)*(-1)**d < 0
    return size


zero = (0,)*4


def pgf(rows, k):
    # Count pgf at ones + z after substituting D*z, where rows are scaled by D.
    ans = {zero: 1}
    for copies, row in rows:
        for _ in range(copies):
            temp = ans.copy()
            for key, coeff in ans.items():
                if sum(key) >= k:
                    continue
                for j, x in enumerate(row):
                    if x:
                        h = key[:j] + (key[j]+1,) + key[j+1:]
                        temp[h] = temp.get(h, 0) + coeff*x
            ans = temp
    return ans


def log_check(rows, k):
    # Independently take the formal logarithm of the scaled pgf.
    f = pgf(rows, k)
    assert f.pop(zero) == 1
    result = {}
    term = {zero: 1}
    for i in range(1, k+1):
        temp = {}
        for a, u in f.items():
            for b, v in term.items():
                if sum(a)+sum(b) > k:
                    continue
                h = tuple(x+y for x, y in zip(a,b))
                temp[h] = temp.get(h, 0)+u*v
        term = temp
        for h, c in term.items():
            result[h] = result.get(h, 0) + F((-1)**(i-1)*c, i)
    for h in keys(k):
        j = sum(h)
        if j:
            coeff = F((-1)**(j-1)*factorial(j-1), prod(map(factorial, h)))
            assert result.get(h, 0) == coeff*power_sum(rows, h)
    return comb(k+4, 4)-1


if __name__ == "__main__":
    print("d=1..10 moment identities", sum(witness(d) for d in range(1,11)))
    num = 0
    for d in range(1, 8):
        left, right = lists(d)
        a, b = pgf(left, d+1), pgf(right, d+1)
        for h in keys(d):
            assert a[h] == b[h]
            num += 1
        assert a != b
    print("d=1..7 scaled pgf identities", num)
    cases = [*lists(3), [(2, (6,0,0,0)), (1, (1,2,0,3)), (2, (0,0,3,3))]]
    print("log coefficients including singular case", sum(log_check(r, 6) for r in cases))
