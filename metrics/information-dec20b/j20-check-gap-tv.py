"""Finite controls for displacement, reentry and two omitted ends."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def timing(s, length):
    slots = 2*s+1
    n = slots*length
    templates = ["#" + "#".join(x) + "#" for x in product("AB", repeat=s)]
    words = ["".join(letter*length for letter in x) for x in templates]
    # Include initial active letter instead of separator. Terminal likewise.
    candidates = templates + ["#".join(x) for x in product("AB", repeat=s+1)]
    assert all(len(x) == slots for x in candidates)
    checks = accepted = 0
    for cuts in combinations(range(n+1), slots+1):
        displacement = sum(abs(c-i*length) for i, c in enumerate(cuts))
        for code in candidates:
            hidden = "."*cuts[0] + "".join(
                t*(b-a) for t, a, b in zip(code, cuts[:-1], cuts[1:], strict=True)
            ) + "."*(n-cuts[-1])
            for template, obs in zip(templates, words, strict=True):
                m = sum(h != w for h, w in zip(hidden, obs, strict=True))
                checks += 1
                assert (m < length) == (template == code and displacement < length)
                if m < length:
                    assert m == displacement
                    accepted += 1
    # Counting the two one-sided and 2s signed shifts by stars and bars.
    count = sum(comb(2*s, i)*2**i*comb(length+1, i+2)
                for i in range(min(2*s+1, length)))
    assert accepted == count*len(templates)
    assert sum(a != b for a, b in zip(words[0], words[1], strict=True)) == length
    return checks, accepted


def reentry(n):
    beta = F(2, 1288)
    alpha = F(1, 32*n)
    total = F(0)
    # Exact polynomial of active patterns, no assumptions on loader labels.
    for r in range(2, (n+1)//2+1):
        patterns = sum(comb(a-1, r-1)*comb(n-a+1, r)*beta**(n-a)
                       for a in range(r, n-r+2))
        assert patterns <= n**(r-1)/(1-beta)**(r+1)
        total += (6*alpha)**r*patterns
    assert total <= 576*alpha**2*n <= 72*alpha**2*n**4


def ends():
    # The effective map has four orthogonal entries before singular projection.
    probes = []
    eye = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    probes.extend(eye)
    for a, b in combinations(eye, 2):
        for z in (1, 1j):
            probes.append(tuple(i+z*j for i, j in zip(a, b, strict=True)))

    def apply(left, matrix, right):
        return sum(left[i]*matrix[2*i+j]*right[j] for i, j in product(range(2), repeat=2))

    def sq(z):
        return z.real**2+z.imag**2

    for matrix in probes:
        rows = [(1, 0), (0, 1j)]
        cols = [(1j, 0), (0, 1)]
        assert sum(sq(apply(l, matrix, r)) for l in rows for r in cols) == sum(map(sq, matrix))
        # Two singular outer maps, each a list of collinear vectors.
        a, b = (1, 2j), (1j, 3)
        mass = sum(sq(apply(tuple(t*x for x in a), matrix, tuple(u*x for x in b)))
                   for t, u in product((0, 1, 2j), (3j, 4)))
        assert mass == 125*sq(apply(a, matrix, b))
    return len(probes)


if __name__ == "__main__":
    for shape in ((1, 4), (2, 3), (3, 2)):
        print("shape, (timings with labels, accepted)", shape, timing(*shape))
    for size in range(3, 65):
        reentry(size)
    print("62 weighted reentry tests, boundary probes", ends())
