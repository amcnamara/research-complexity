"""Rational verification of the fixed margins in the two tail estimates."""
from fractions import Fraction as F
from math import comb


def log_pos(x):
    """An interval enclosing ln(x), x >= 1."""
    assert x >= 1
    t = (x-1) / (x+1)
    power = t
    s = F(0)
    for j in range(200):
        s += 2 * power / (2*j+1)
        power *= t*t
    return s, s + 2 * power / ((2*200+1)*(1-t*t))


def cost(n, k, upper=True):
    assert 0 < k < n
    return k*log_pos(n/k)[upper] + (n-k)*log_pos(n/(n-k))[upper]


def matching(x):
    # x is the number of omissions divided by w, with 1-x matching edges per w.
    return cost(x, 1-x) - 2*(1-x) + (2*x-1)*log_pos(1/(2*x-1))[1]


def main():
    r = F("1.99")
    for a, b, top, extra in [
        (".50", ".56", ".143", "-.33"),
        (".56", ".60", ".051", "-.095"),
        (".60", ".758", "-.024", "0"),
    ]:
        x, y = F(a), F(b)
        u = cost(F(".758"), x) - x*log_pos(r)[0]
        assert u < F(top)
        if y < F(".758"):
            assert matching(y) < F(extra)
        assert u + F(extra) < -F(".02")
        print("zeros", a, b, "upper exponents", top, extra)
    assert cost(F(3), F(".131")) < F(".55")
    assert cost(r, F(".249"), False) > F(".74")
    print("ones upper .55, lower .74")
    # Exact divisions for small binomial rows, including the descending side.
    cases = 0
    for n in range(1, 14):
        for j in range(n+1):
            for total in range(3*comb(n, j)):
                rem = total
                for i in range(j, -1, -1):
                    k, rem = divmod(rem, comb(n, i))
                    assert i == j or k <= n
                assert rem == 0
                cases += 1
    print("binomial quota checks", cases)


if __name__ == "__main__":
    main()
