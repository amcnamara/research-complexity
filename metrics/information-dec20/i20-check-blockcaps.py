"""Soft-overlap check with large fields, skew interactions and rare labels."""
from itertools import product
from fractions import Fraction as F

alphabet = list(product((-1, 1), (-1, 0, 1)))


def statistic(x, y):
    return -2 if y == 0 else F(2)**(-x*y)


def trial(n):
    words = list(product(alphabet, repeat=n))
    p, w = {}, {}
    for z in words:
        p[z] = F(2)**sum(x*y for x, y in z)/7**n
        w[z] = F(n)/(n+sum(statistic(*v) for v in z)**2)
    assert sum(p.values()) == 1 and sum(p[z]/w[z] for z in words) == F(20, 7)

    mix = dict.fromkeys(words, F(0))
    tiny = F(1, 2**80)
    for k, share in [(-2, F(1, 3)), (1, F(2, 3)-tiny), (127, tiny)]:
        raw = {}
        for z in words:
            base = sum((k-i)*x-(2*i+1)*y for i, (x, y) in enumerate(z))
            cross = sum(x*a+2*x*b-3*y*a+i*y*b
                        for i, (x, y) in enumerate(z)
                        for a, b in z[i+1:])
            raw[z] = F(2)**(base+cross)
        norm = sum(raw.values())
        bad = score = 0
        for z in words:
            mix[z] += share*raw[z]/norm
            total = sum(statistic(*v) for v in z)
            for i, (x, y) in enumerate(z):
                h = k-i+sum(a-3*b for a, b in z[:i])+sum(a+2*b for a, b in z[i+1:])
                ratio = raw[z[:i]+((1, y),)+z[i+1:]] / raw[z[:i]+((-1, y),)+z[i+1:]]
                assert ratio == F(2)**(2*h)
                outside = total-statistic(x, y)
                weight = F(n)/(n+outside**2)
                bad += weight*raw[z]/(1+F(2)**(2*abs(h)))
                score += weight*raw[z]*statistic(x, y)
        assert 0 <= bad <= 6*score
    overlap = {z: min(mix[z], p[z]) for z in words}
    mass = sum(w[z]*overlap[z] for z in words)
    assert mass >= F(7, 20)*sum(overlap.values())**2
    return len(words), 3*n*len(words)


if __name__ == "__main__":
    results = [trial(n) for n in range(1, 5)]
    print("words and field ratios", [sum(r) for r in zip(*results)])
