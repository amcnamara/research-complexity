"""Exact checks of the weight selector and the two-length bundle law."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
from random import Random


def selector():
    checks = 0
    for n in range(1, 83):
        k = n.bit_length()
        for weight in range(n+1):
            active = [(0, 1 << k, True)]
            code = 0
            for _ in range(k):
                bits = [(a, (a+b)//2, b, on) for a, b, on in active]
                u = any(on and weight >= j for _, j, _, on in bits)
                code = 2*code+u
                other = not u
                active = [z for a, j, b, on in bits
                          for z in ((a, j, on and other), (j, b, on and u))]
            assert [i for i, _, on in active if on] == [code] == [weight]
            for x in {0, 1}:
                if 0 <= weight-x <= n-1:
                    assert (weight-x >= code) == (not x)
            checks += 1
    print("selector weights", checks)


@lru_cache(None)
def prob(a, b):
    # Twice the integral of p^a (1-p)^b on [1/4,3/4].
    return 2*sum((-1)**j*comb(b, j)*(F(3, 4)**i-F(1, 4)**i)/i
                 for j in range(b+1) for i in (a+j+1,))


def counts():
    boxes = rows = 0
    for m in range(1, 20):
        for h in range(1, m+1):
            freq = Counter(h*(a+b)+b for a, b in product(range(m+1), repeat=2))
            assert max(freq.values()) == m//(h+1)+1 <= m//h+1
            boxes += len(freq)
    for m in range(1, 9):
        for d in range(m+1):
            for a in range(d+1):
                dist = [comb(m-d, i)*prob(a+i, m-a-i)/prob(a, d-a)
                        for i in range(m-d+1)]
                assert sum(dist) == 1
                assert max(dist)*(m-d+1) <= 16*(d+1)
                rows += 1
    print("weight cells", boxes, "posterior laws", rows)


def scan(word, rules):
    seen = 0
    rounds = 0
    for mask, required, out in rules:
        if (word ^ required) & mask & seen:
            continue
        seen |= mask
        rounds += 1
        if word & mask == required:
            return out, seen, rounds
    raise AssertionError


def runs():
    rng = Random(97)
    checked = leaves = 0
    for m in range(2, 6):
        for h, r in product(range(1, m+1), (1, 2, 3)):
            n = m*(2*h+1)
            for _ in range(6):
                rules = []
                for i in range(12):
                    mask = sum(1 << j for j in rng.sample(range(2*m), rng.randint(1, r)))
                    rules.append((mask, mask & rng.randrange(1 << (2*m)), rng.randrange(n+1)))
                rules.append((0, 0, n//2))
                law, hit, reached = Counter(), Counter(), Counter()
                for z in range(1 << (2*m)):
                    a = (z % (1 << m)).bit_count()
                    b = (z >> m).bit_count()
                    s = h*(a+b)+b
                    p = prob(a, m-a)*prob(b, m-b)
                    out, seen, t = scan(z, rules)
                    assert out == next(u for mask, val, u in rules if z & mask == val)
                    assert seen.bit_count() <= r*t
                    key = (seen, z & seen, out)
                    law[key] += p
                    hit[key] += p*int(out == s)
                    for i in range(t):
                        reached[i] += p
                    checked += 1
                assert sum(law.values()) == 1
                for i in range(len(reached)):
                    assert (4**r)*reached[i+1] + reached[i] <= (4**r)*reached[i]
                for key, mass in law.items():
                    seen, val, _ = key
                    a, b = 0, 0
                    expected = F(1)
                    for shift in (0, m):
                        a = ((val >> shift) % (1 << m)).bit_count()
                        b = ((seen >> shift) % (1 << m)).bit_count()-a
                        expected *= prob(a, b)
                    assert expected == mass
                    assert hit[key]*m*h <= 2048*(seen.bit_count()+1)**2*mass
                    leaves += 1
    print("ordered evaluations", checked, "adaptive leaves", leaves)


if __name__ == "__main__":
    selector()
    counts()
    runs()
