"""Compare the direct formula with grouped flags and late corrections."""
from fractions import Fraction
from itertools import product
from random import Random
from math import comb


def direct(k, data, e):
    z, y = data
    answer = 0
    for row, col in product(range(k), repeat=2):
        i = row*k+col
        answer ^= (z[i] & 1) & y[i]
        for j in (0, 1):
            r = row if e else (row + 2*col+j) % k
            c = (col+2*row+j) % k if e else col
            answer ^= (z[i] >> (1+2*e+j)) & y[r*k+c] & 1
    return answer


def arrays(k, data, guess):
    z, y = data
    flags = [[0, 2*j % k, (2*j+1) % k] for j in range(k)]
    fields = [[[None]*3 for _ in range(k)] for _ in range(k)]
    raw = [[None]*k for _ in range(k)]
    last = [[None]*k for _ in range(k)]
    for t, zs in enumerate(z):
        group = t//k if guess else t % k
        pos = flags[group]
        raw[group][pos[0]] = zs
        for port, bit in enumerate((0, 1+2*guess, 2+2*guess)):
            cell = fields[group][pos[port]]
            assert cell[port] is None
            cell[port] = (zs >> bit) & 1
            pos[port] = (pos[port]+1) % k
    assert flags == [[0, 2*j % k, (2*j+1) % k] for j in range(k)]
    answer = 0
    for t, v in enumerate(y):
        group = t//k if guess else t % k
        pos = flags[group]
        last[group][pos[0]] = v
        answer ^= sum(fields[group][pos[0]]) & v
        pos[0] = (pos[0]+1) % k
    opposite = 0
    for l in range(k):
        g1, g2 = 2*l % k, (2*l+1) % k
        for g in range(k):
            zs = raw[g][l]
            opposite ^= zs & last[g][l]
            opposite ^= (zs >> (3-2*guess)) & last[g1][l]
            opposite ^= (zs >> (4-2*guess)) & last[g2][l]
            g1, g2 = (g1+1) % k, (g2+1) % k
    return (answer, opposite) if guess == 0 else (opposite, answer)


def check(k, data):
    q = tuple(direct(k, data, e) for e in range(2))
    flags = [arrays(k, data, g) for g in range(2)]
    assert flags == [q, q]
    for e in (0, 1):
        wins = sum((flags[g][g] if g == e else coin) == q[e]
                   for g, coin in product(range(2), repeat=2))
        assert wins == 3
    return q


def tests():
    checked = vectors = laws = 0
    for k in range(2, 6):
        p = k*k
        for i, j in product(range(5*p), range(p)):
            z, y = [0]*p, [0]*p
            z[i//5] = 1 << (i % 5)
            y[j] = 1
            check(k, (z, y))
            checked += 1
    rng = Random(531)
    for k in range(2, 19):
        p = k*k
        for _ in range(3):
            data = [([rng.randrange(32) for _ in range(p)],
                     [rng.randrange(2) for _ in range(p)]) for _ in range(k)]
            layout = [check(k, block) for block in data]
            checked += k
            if k > 8:
                continue
            for selector in product(range(2), repeat=k):
                actual = sum(direct(k, block, b) for block, b in zip(data, selector)) % 2
                exposed = [b ^ q0 ^ q1 for b, (q0, q1) in zip(selector, layout)]
                from_pair = sum(q[0] ^ (b & (b ^ v)) for q, b, v in
                                zip(layout, selector, exposed)) % 2
                assert from_pair == actual
                for h in range(k+1):
                    prediction = selector[:k-h] + (0,)*h
                    guess = sum(v[g] for v, g in zip(layout, prediction)) % 2
                    changes = 0
                    for v, g, b in zip(layout, prediction, selector):
                        if g != b:
                            guess ^= v[0] ^ v[1]
                            changes += 1
                    assert guess == actual and changes <= h
                    vectors += 1
    # On disclosure each exact selector is a separate preparation.
    # Otherwise a common flag suffices. Also check prefix disclosures.
    for k in range(2, 8):
        n = 1 << k
        alpha = Fraction(1, 2**(1+k//2))
        for r in range(k):
            vol = sum(comb(k, j) for j in range(r+1))
            balls = [{x for x in range(n) if (x ^ c).bit_count() <= r}
                     for c in range(n)]
            assert alpha + (1-alpha)*Fraction(max(map(len, balls)), n) == (
                alpha+(1-alpha)*Fraction(vol, n))
            for h in range(k+1):
                g = sum(max(len({x for x in ball if x >> h == pref}) for ball in balls)
                        for pref in range(1 << (k-h)))
                assert Fraction(g, n) == Fraction(
                    sum(comb(h, j) for j in range(min(h, r)+1)), 2**h)
                laws += 1
    print("grid data blocks, corrections by selector and h, posterior checks",
          checked, vectors, laws)


if __name__ == "__main__":
    tests()
