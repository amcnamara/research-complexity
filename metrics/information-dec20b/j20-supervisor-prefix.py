"""Independent tests of prefix termination and the central six-cycle dual."""
from fractions import Fraction
from itertools import product
from math import comb, erf, log, sqrt


def prefix_check():
    # Complex scalar amplitudes represented by pairs of integer coordinates.
    # Future columns (1,0), (i,1), (1,-i), (0,1) give a rank-two Gram.
    futures = [(1, 0), (1j, 1), (1, -1j), (0, 1)]
    gram = [[sum(x[i].conjugate() * x[j] for x in futures)
             for j in range(2)] for i in range(2)]
    assert (gram[0][0]*gram[1][1]).real > abs(gram[0][1])**2
    rows = []
    for a, b, c, d in product(range(-3, 4), repeat=4):
        v = (complex(a,b), complex(c,d))
        direct = sum((u.conjugate()*u).real for u in
                     (v[0]*x+v[1]*y for x,y in futures))
        compressed = sum(v[i].conjugate()*gram[i][j]*v[j]
                         for i in range(2) for j in range(2))
        assert direct == compressed and direct.is_integer()
        rows.append(direct)
    # Neither of two independent future directions can simply be discarded.
    assert sum(rows) > 0
    print(len(rows), "prefixes, Gram", gram)


def band_check():
    # Unnormalized integers avoid numerical decisions at the interval endpoints.
    tests = 0
    for m in range(2, 102, 2):
        h = [comb(m,a)**3 for a in range(m+1)]
        target = [x*x for x in h]
        region = [i for i in range(m+1)
                  if target[i]*sum(h) > h[i]*sum(target)]
        assert region == list(range(region[0],m+1-region[0]))
        mass = lambda u: Fraction(sum(u[i] for i in region), sum(u))
        gap = mass(target)-mass(h)
        assert 2*gap == sum(abs(Fraction(x,sum(target))-Fraction(y,sum(h)))
                             for x,y in zip(target,h))
        for b in range(m+1):
            col = [x*b**(3*i)*(m-b)**(3*(m-i)) for i,x in enumerate(h)]
            assert mass(target)-mass(col) >= gap
            tests += 1
        # A symmetric target concentrated at the endpoints needs two columns.
        assert Fraction(h[0]+h[-1], sum(h)) < 1
    print(tests, "column inequalities, last gap", float(gap),
          "limit", erf(sqrt(log(2)))-erf(sqrt(log(2)/2)))


def scaling():
    def sizes(k):
        t = 100000
        b = (10**7*k)*((t+1)*k+2)*k**4
        return 36*(t+2)*k*b, b
    # A lower bound on log2 of completed-stage length and an upper bound
    # on log2 of total length through the following stage. No giant powers.
    for k in range(4, 201):
        _, b = sizes(k)
        s1, b1 = sizes(k+1)
        upper = (k*s1).bit_length() + 3*b1
        assert 3*b > 2*b and upper <= 10**15 * (k-2)**6
    print("197 adjacent-stage budgets")


if __name__ == "__main__":
    prefix_check()
    band_check()
    scaling()
