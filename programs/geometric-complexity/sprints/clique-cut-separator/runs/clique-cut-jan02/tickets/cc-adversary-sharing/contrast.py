"""Exact tests of the signed three-name restriction, Python 3."""
from fractions import Fraction as F
from itertools import product


def name(sign, j):
    assert sign in (-1, 1)
    p, q = [(2, 1), (1, 0), (3, 2)][j]
    if sign < 0:
        p, q = 3-p, 3-q
    return p, q


def check_names():
    for s, j in product((-1, 1), range(3)):
        p, q = name(s, j)
        assert p-q == s
        assert (p % 2, p//2, 1-q//2) == tuple(int((s == 1) != (i == j)) for i in range(3))
        assert (p+q) % 2 == 1
        for b in (0, 1, 17, 251):
            a, c = (4+p) << b, q << b
            assert a-c == (4+s) << b
    for j in range(3):
        b = [F(1, 3)-int(i == j) for i in range(3)]
        assert F(3, 8)*sum(x*x for x in b) == F(1, 4)


def readout(names):
    # One 3-mask on nine labels, with the remaining bits held at zero.
    return tuple(t for p, q in names for t in (p & 1, p >> 1, q & 1, q >> 1))


def table(flips):
    result = []
    for sign in (-1, 1):
        signs = [sign*h for h in flips]
        for js in product(range(3), repeat=len(flips)):
            bits = readout([name(s, j) for s, j in zip(signs, js)])
            result.append((signs, js, bits))
    return result


def check_witness():
    left, right = table([1, 1, 1]), table([-1, 1, 1])
    size = len(left)*len(right)
    one = hsum = adjacent = 0
    minimum = 100
    # The centered first-level projection has kernel 3*[i=j]-1.
    for sx, ix, x in left:
        for sy, iy, y in right:
            dist = sum(a != b for a, b in zip(x, y))
            minimum = min(minimum, dist)
            adjacent += dist == 1
            density8 = 8 + 9*sum(a*b*(3*int(i == j)-1)
                                  for a, b, i, j in zip(sx, sy, ix, iy))
            one += density8
            hsum += density8*dist
    assert minimum == 1 and one == 8*size and hsum == 0
    print("Name pairs, Hamming neighbors, functional on 1 and H",
          size, adjacent, one//(8*size), hsum)


def check_cut():
    # The changed edge has labels 0 and 1. For both endpoints the
    # homogeneous coefficient is (r-2)/r, for one it is its negative
    # divided by r-1. Both cuts are tight on the clique.
    tests = 0
    for r in [3, 4, 8, 16]:
        m = r*(r-1)//2
        for b, sign in product((0, 1, 17, 251), (1, -1)):
            unit = 1 << b
            tie = unit*(4+sign)
            change = -2*sign*unit
            assert tie+change > 0
            hits = 2 if sign == 1 else 1
            mass = F(m*tie+change, m)
            singleton = F((r-1)*tie+change, r-1)
            loss = mass - hits*singleton + int(hits == 2)*(tie+change)
            assert loss < 0
            assert tie - hits*tie + int(hits == 2)*tie == 0
            tests += 1
    print("Adjacent signs", tests)


def ranges():
    def centered(t):
        return [3*z-sum(t) for z in t]
    cases = 0
    # Endpoints of the unit box and internal rational probes.
    triples = [centered(x) for x in product(range(5), repeat=3)]
    for b, c in product(triples, repeat=2):
        D, E = max(b)-min(b), max(c)-min(c)
        assert 3*abs(sum(x*y for x, y in zip(b, c))) <= 2*D*E
        cases += 1
    print("Triple bounds", cases)


if __name__ == "__main__":
    check_names()
    check_witness()
    check_cut()
    ranges()
