"""Adverse error arrays, literal lengths and integer deadline boundaries."""

from itertools import product
from collections import Counter


def grids():
    forced = legal = inversions = charged = exact = 0
    for q in (2, 4, 8):
        for bits in product((0, 1), repeat=q-1):
            d = max([0]+[i for i, b in enumerate(bits, 1) if b])
            for U in range(1, 34):
                for A in range(U+1):
                    def breach(i):
                        if bits[i-1]:
                            return q*A <= (i-1)*U
                        return q*A >= (i+1)*U

                    large = abs(d*U-q*A) > 2*U
                    if large:
                        i = d if d*U > q*A else d+1
                        assert 1 <= i < q and breach(i)
                        charged += 1
                    if any(breach(i) for i in range(1, q)):
                        forced += 1
                        continue
                    assert not large
                    legal += 1
                    inversions += any(x < y for x, y in zip(bits, bits[1:]))
                    exact += (q*A) % U == 0
    assert charged and inversions and exact
    print("permitted arrays", legal, "inverted", inversions, "on-grid", exact,
          "forced breaches", forced, "large with witness", charged)


def endpoints():
    # Enumerate every permitted in-gap reply at the two promise endpoints.
    tests = 0
    for q in (16, 32, 64, 128, 256):
        for U in range(3, 100, 3):
            for A in (U//3, 2*U//3):
                must = [i for i in range(1, q) if (i+1)*U <= q*A]
                free = [i for i in range(1, q) if abs(i*U-q*A) < U]
                for bits in product((0, 1), repeat=len(free)):
                    d = max([0]+must+[i for i,b in zip(free, bits) if b])
                    assert (2*d >= q) == (3*A == 2*U)
                    tests += 1
    print("endpoint cases", tests)


def fields(*values):
    return ''.join('1'*x+'0' for x in values)


def union():
    # Pair the two row orders to give *equal* unary lengths.
    totals = descriptions = 0
    for n in range(16, 21):
        M = 1 << n
        s = n//4
        headers = fields(2, 1, 3, 2*s)
        stay = fields(0, 1, 0, 0, 1)
        right = fields(0, 1, 0, 0, 2)
        words = {headers+''.join((stay+right, right+stay)[b] for b in z)
                 for z in product((0, 1), repeat=s)}
        assert len(words) == 1 << s
        assert all(len(e) == 10+17*s <= 5*n for e in words)
        wrong = Counter((r-M) % len(words) for r in range(M, 2*M))
        assert len(wrong) == len(words) and sum(wrong.values()) == M
        assert all(x**4 <= 16*M**3 for x in wrong.values())
        totals += M
        descriptions += len(words)
    print("literal descriptions across shells", descriptions, "union", totals)


def tick(r, a, b):
    P = (r+1)**(a+b)
    j = (P.bit_length()-1)//b
    assert (1 << (b*j)) <= P < (1 << (b*(j+1)))
    return 1 << j


def deadlines():
    # Supplied quadratic timing profile, not a machine simulation.
    count = powers = jumps = 0
    for r in range(64, 65536):
        old = tick(r, 5, 1)
        new = tick(r, 1, 2)
        assert new < r*r <= old
        count += 1
        powers += (r+1) & r == 0
        jumps += new != tick(r-1, 1, 2)
    print("distinct deadlines bracketing profile", count,
          "power-of-two arguments", powers, "smaller deadline jumps", jumps)


if __name__ == '__main__':
    grids()
    endpoints()
    union()
    deadlines()
