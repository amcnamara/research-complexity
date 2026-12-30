"""Exact checks for the long pairing words on the unchanged product installation."""
from fractions import Fraction
from itertools import permutations, product
from math import gcd

from caps import ID, M, A, B, inverse
from digits import walk, gate, conj
from paired import inverse as inv_matrix
from switches import setup, fields


def switches_pairs():
    # Travel order. A change of local frame can exchange the two moved orbits.
    frames = [f for f in permutations(ID) if conj(f, M) == M]
    active = {(conj(f, A), conj(f, B)) for f in frames}
    valid = {(a, b) for a, b in product(permutations(ID), repeat=2)
             if walk(a, a, a) == walk(b, b, b, b, b) and walk(inverse(a), b, b) == M}
    assert len(frames) == len(active) == 8 and valid == active | {(M, M)}
    for a, b in valid:
        for e in (0, 1):
            out = gate(a, M if e else ID, M)
            sw = conj(walk(a, b), out)
            if e and (a, b) in active:
                assert sw[4] == 4 and all(sw[i]//2 == 1-i//2 for i in range(4))
            else:
                assert sw == ID
    print("8 active frames, 1 inactive, both switch values passed")


def scales(m):
    places = [1, 2]
    while places[-1] <= m:
        places.append(places[-1]**2)
    return places


def encode(places, p, target):
    # Store the digits of p*T, allowing the last used position the full range.
    j = next(i for i, w in enumerate(places) if w > target)
    digits = [0]*len(places)
    rem = p*target
    for i in range(j, -1, -1):
        digits[i], rem = divmod(rem, places[i])
    assert not rem and all(0 <= v < p for v in digits)
    return digits


def cases():
    checks = 0
    for eps, eta in product((-1, 1), repeat=2):
        for r in [*range(1, 135, 2), 513, 4097, 131075]:
            k, u = (1-225*eps*r)//2, 45*eps*r
            p = abs(k)
            assert gcd(15, p) == gcd(p, abs(k-225*eps)) == 1
            mat = [[u + (val if j == i else 0) for j in range(3)]
                   for i, val in enumerate((k, k, 2*k))]
            form = [[15*eta*x for x in row] for row in inv_matrix(mat)]
            assert all((form[i][i]-form[1-i][i]) == Fraction(15*eta, k) for i in (0, 1))
            assert all(sum(row).denominator == 1 for row in form)
            assert all((p*x).denominator == 1 for row in form for x in row)
            def read(h):
                q = -15*eta*r*h
                out = (q*(form[0][0]-form[1][0])) % 1
                assert out == Fraction(h, p)
                return out
            for t in sorted(set(range(min(r//2+1, 70))) | {r//2}):
                m = max(4, (t+3)//4*4)
                weights = scales(m)
                entries = encode(weights, p, t)
                assert sum(w*read(v) for w, v in zip(weights, entries, strict=True)) == t
                # The mixed chart applies exactly when this bound is available.
                if p > m:
                    a, b = divmod(p*t, m+1)
                    assert (m+1)*read(a) + read(b) == t
                checks += 1
    for t in (0, 1, 2, 3, 4, 15, 16, 255, 256, 65535, 65536, 2**32, 2**64):
        # Test against the least required precision rather than only actual p.
        w = scales(t+4)
        v = encode(w, t+2, t)
        assert sum(x*y for x, y in zip(w, v, strict=True)) == (t+2)*t
    print(checks, "layer, direction and target tests, plus 13 radix boundaries")


def rectangles(m):
    n = 11*m//2
    singles, _, keep = setup(n, m)
    count = 0
    for s in range(1, m+1):
        for t in range(s+1):
            labels = []
            for a, b in ((0, 0), (0, 1), (1, 0), (1, 1)):
                data = dict.fromkeys(singles, 0)
                for i in range(s):
                    j = m+3*i+2
                    x, y = (a, b) if i < t else (0, 0)
                    data['a', i, j], data['a', i, j-1] = x, 1-x
                    data['a', j, i], data['a', j, (i+1) % m] = y, 1-y
                assert sum(data.values()) == 2*s
                assert sum(data[x]*data[y] for x, y in set(keep[1])-set(keep[0])) == t*a*b
                labels.append(fields(data, singles, keep[0]))
            assert all(z+w == u+v for z, u, v, w in zip(*labels, strict=True))
            count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    switches_pairs()
    cases()
    print(sum(map(rectangles, (4, 8, 12))), "full raw rectangles passed")
