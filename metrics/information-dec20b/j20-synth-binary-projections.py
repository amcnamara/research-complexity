"""Anonymous binary settings, law-level inversion by exact arithmetic."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod

rows = [tuple(F(x, sum(v)) for x in v)
        for v in [(1, 0, 0, 0), (0, 0, 1, 2), (1, 2, 3, 4), (0, 2, 1, 0)]]
letters = range(4)
hist = {}
for word in product(letters, repeat=len(rows)):
    h = tuple(word.count(x) for x in letters)
    hist[h] = hist.get(h, 0) + prod(r[x] for r, x in zip(rows, word))
assert sum(hist.values()) == 1


def sensor(a, b, t):
    return tuple(1-t if j == a else t if j == b else F(0) for j in letters)


def sums(w, d):
    # Coefficients of E(1+z)^total from the anonymous histogram kernel.
    B = [F(0)]*(d+1)
    for h, mass in hist.items():
        if not mass:
            continue
        c = [mass]
        for count, q in zip(h, w):
            for _ in range(count):
                c = [u+v*q for u, v in zip(c+[0], [0]+c)]
        for j, x in enumerate(c[:d+1]):
            B[j] += x
    assert B[0] == 1
    # L = z B'/B. Higher coefficients can survive above the word length.
    L = [F(0)]
    for j in range(1, d+1):
        L.append(j*B[j] - sum(L[k]*B[j-k] for k in range(1, j)))
    return [(-1)**(j+1)*L[j] for j in range(d+1)]


def solve(M):
    for j in range(len(M)):
        k = next(k for k in range(j, len(M)) if M[k][j])
        M[k], M[j] = M[j], M[k]
        M[j] = [x/M[j][j] for x in M[j]]
        for k in range(len(M)):
            if k != j:
                M[k] = [x-M[k][j]*y for x, y in zip(M[k], M[j])]
    return [row[-1] for row in M]


tests = settings = 0
for d in range(2, 11):
    nodes = [F(j, d) for j in range(d+1)]
    menu = {sensor(a, b, t) for a, b in combinations(letters, 2) for t in nodes}
    assert len(menu) == 6*d-2
    settings += len(menu)
    tab = {w: sums(w, d) for w in menu}
    for a, b in combinations(letters, 2):
        for m in range(1, d+1):
            matrix = [[comb(m, j)*t**j*(1-t)**(m-j) for j in range(m+1)]
                      + [tab[sensor(a, b, t)][m]] for t in nodes[:m+1]]
            for j, value in enumerate(solve(matrix)):
                assert value == sum(p[a]**(m-j)*p[b]**j for p in rows)
                tests += 1
print(settings, "settings across degrees,", tests, "exact mixed sums")
