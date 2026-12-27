"""Local three-bit matches, quadratic penalties and completion budgets."""
from itertools import combinations, product
from fractions import Fraction as F


def parity(form, x):
    return (form & x).bit_count() % 2


def answers(forms, dirs, d, hits):
    for form, h, r in zip(forms, dirs, hits):
        noise = parity(form, d)*r
        yield noise
        yield noise ^ (d in (0, h))


def penalty(z):
    ci, bi, cj, bj = z
    return (bi-ci)*(bj-cj) + ci*(1-bi) + cj*(1-bj)


def local():
    cube = list(product(range(2), repeat=4))
    assert min(map(penalty, cube)) == 0
    target = (0, 1, 0, 1)
    cases = matches = 0
    for dirs in combinations(range(1, 16), 2):
        choices = [[a for a in range(16) if tuple(parity(a, h) for h in dirs) == pattern]
                   for pattern in [(0, 1), (1, 0)]]
        for forms in product(*choices):
            found = set()
            for d, hits in product(range(16), product(range(2), repeat=2)):
                z = tuple(answers(forms, dirs, d, hits))
                assert (z == target) == (d == 0)
                assert penalty(z) == int(d == 0)
                cases += 1
                if d in dirs:
                    found.add(z)
            for omitted in range(4):
                assert any(all(z[j] == target[j] for j in range(4) if j != omitted)
                           for z in found)
                matches += 1
    print("outputs", cases, "matched triples", matches, "penalty cube", len(cube))


def budgets():
    for w in (256, 512, 1024, 2048):
        m = 1 << w
        q, count = m*m, m*(m-1)
        p = F(1, 1 << (2*w-2*(w-1).bit_length()))
        incident = 4*m*(F(1, q-1) + 2*p)
        atypical = incident + (2+F(count, q-1))/w + 2*count*p*32/(w**3)
        fail = F(m*(m-1), 2*q) + F(3, q) + F(count, q*(3*w-1))
        fail += count*p/(w**3//8 - w**3//32 - 2)
        assert fail < 1
        print("w", w, "tail outside prefix losses", float(atypical),
              "conditional failure bound", float(fail))


if __name__ == "__main__":
    local()
    budgets()
