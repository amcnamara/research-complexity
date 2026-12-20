"""Rational controls for local compatibility of independently fitted cuts."""
from fractions import Fraction as F
from itertools import product

SIGNS = (1, -1)


def norm(x):
    return sum(map(abs, x))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def check_fits(c):
    # Conditional state in each of the two minimum-size diagonal fits.
    noisy = {s: tuple((1+c*s*t)/2 for t in SIGNS) for s in SIGNS}
    sharp = {s: tuple(F(s == t) for t in SIGNS) for s in SIGNS}
    for s, t in product(SIGNS, repeat=2):
        p = (1+c*s*t)/4
        assert dot(noisy[s], sharp[t])/2 == p
        assert dot(sharp[s], noisy[t])/2 == p
    assert norm(sub(noisy[1], noisy[-1])) == 2*c
    assert norm(sub(sharp[1], sharp[-1])) == 2
    assert sum(norm(sub(sharp[s], noisy[s])) for s in SIGNS)/4 == (1-c)/2
    # Diagonal Choi blocks implement an exact alternate encoding.
    # Index by (output letter, input state, output state).
    prepare = {(a, i, j): F(a == j, 2) for a, i, j in product(SIGNS, repeat=3)}
    keep = {(0, i, j): F(i == j) for i, j in product(SIGNS, repeat=2)}
    read = {(a, i, j): (1+c*a*i)/2 * (j == 1) for a, i, j in product(SIGNS, repeat=3)}
    for C in (prepare, keep, read):
        for i in SIGNS:
            assert min(C.values()) >= 0
            assert sum(w for (_, k, _), w in C.items() if k == i) == 1
    for a, b in product(SIGNS, repeat=2):
        assert sum(prepare[a, 1, i]*keep[0, i, j]*read[b, j, k]
                   for i, j, k in product(SIGNS, repeat=3)) == (1+c*a*b)/4


def check_vertex(c):
    # Uniform generator d=1. Middle target coordinates are mass and sign bias.
    first = [(1/c, 1/c+j) for j in SIGNS]
    middle = [(F(1), F(j), F(0)) for j in SIGNS]
    null = (F(1), F(0), F(1))
    def enter(p, q, a):
        return p/2, a*c*p/2, q/2
    def exit_mass(p, y, q, b):
        return (p+b*y)/2, q/2
    def gamma(p, y, q):
        return max(abs(p-q), abs(y))
    for p, q in first:
        assert sum(gamma(*enter(p, q, a)) for a in SIGNS) == 1
    # The deterministic middle step preserves both vertices and the kernel.
    for x in middle + [null]:
        assert sum(abs(p-q) for p, q in
                   (exit_mass(*x, b) for b in SIGNS)) == gamma(*x)
    assert tuple(c*(x+y)/2 for x, y in zip(*first)) == (1, 1)
    assert sum(abs((1+c*a*b)/4-F(1, 4)) for a, b in product(SIGNS, repeat=2)) == c


def check_cube():
    words = list(product(SIGNS, repeat=6))
    tv = F(0)
    for s, t in product(words, repeat=2):
        density = 1+F(dot(s, t), len(s))
        label_density = F(2*sum(x == y for x, y in zip(s, t)), len(s))
        assert label_density == density
        tv += abs(density-1)/(2*len(words)**2)
    assert tv**2 <= F(1, 4*len(s)) and tv == F(5, 32)


def check_extension():
    columns = [tuple(F(x, 2) for x in xyz)
               for xyz in product(SIGNS, repeat=3) if xyz[0]*xyz[1]*xyz[2] == 1]
    assert all(norm(sub(x, y)) == 2 for x, y in product(columns, repeat=2) if x != y)
    # A coordinate median minimizes absolute deviations. Test both endpoints.
    for offset in columns:
        assert sum(norm(sub(x, offset)) for x in columns)/4 == F(3, 2)


if __name__ == "__main__":
    for j in range(1, 20):
        check_fits(F(j, 20))
        check_vertex(F(j, 20))
    check_cube()
    check_extension()
    print("19 paired fits + exact vertex budgets, 4096 sign pairs, tetrahedral extension gap")
