"""Exact posterior selection stress test. This auxiliary channel exposes noisy labels."""
from itertools import product, combinations
from fractions import Fraction as F

def test(n):
    words = list(product((-1, 1), repeat=n))
    balanced = [w for w in words if sum(w) == 0]
    pairs = list(combinations(range(n), 2))
    den = 169**n * len(balanced)
    mass = x = blind = energy = parts = count = 0
    for reply in words:
        # Each bit has match probability 144/169, giving integer root numerators.
        roots = {w: 12**(n-d)*5**d for w in balanced
                 for d in [sum(i != j for i,j in zip(reply,w))]}
        mask = [i for i,v in enumerate(reply) if v == 1] or [0]
        k = len(mask)
        scale = 4*k  # S is the signed mask sum divided by 2 sqrt(k)
        for w,a in roots.items():
            s = sum(w[i] for i in mask)
            mass += a*a
            x += F(a*a*s*s,scale)
            blind += F(a*a*(n-k),4*(n-1))
            first = second = 0
            for i,j in pairs:
                v = list(w)
                v[i],v[j] = v[j],v[i]
                b = roots[tuple(v)]
                t = sum(v[l] for l in mask)
                first += s-t
                second += (s-t)**2
                energy += (a-b)**2
                dec = (s-t)*a*b+(s*a+t*b)*(a-b)
                assert dec == s*a*a-t*b*b
                parts += F((s-t)*dec,scale)
                count += 1
            assert first == n*s and second <= scale*n
    assert mass == den and 2*n*x == parts
    assert max(0,parts-n*mass)**2 <= 4*n*x*energy
    assert blind < x <= mass + F(energy,n)
    return count, x/den, blind/den

if __name__ == "__main__":
    for size in (4,6,8):
        print(size,*test(size))
