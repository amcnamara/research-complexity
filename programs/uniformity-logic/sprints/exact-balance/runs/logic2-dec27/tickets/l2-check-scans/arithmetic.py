"""Exact finite checks for the cyclic carry fields, joins and size slack.

Periods are arithmetic examples, not a search for histories or scheduled
acceptances. Floats propose bounds for roots. Integers certify every floor.
"""
from collections import Counter
from math import factorial

SCALE = 10**10


def prefix(H, z, width):
    """Table of floor(i 6^(z/H)) from one exact bracket per slope."""
    low = int(SCALE * (6.0 ** (z/H)))
    target = (6**z) * (SCALE**H)
    assert low**H <= target < (low+1)**H
    result = [0]
    for i in range(1, width+1):
        a = low*i // SCALE
        assert a == ((low+1)*i-1)//SCALE
        result.append(a)
    return result


def carries(H, r):
    # The exact comparison also decides which correction to use.
    assert 6**(1000*r-1) < 2**(1000*H) < 6**(1000*r+1)
    negative = 6**r > 2**H
    width = 2*H
    start = prefix(H, 0, width)
    U = start
    raw, adjusted, corrected = Counter(), Counter(), 0
    for y in range(H):
        z = y*r % H
        V = prefix(H, (z+r) % H, width)
        p, q = (2, 1) if z+r < H else (1, 3)
        bias = int(negative and p == 2) - int(not negative and q == 3)
        left = bias
        for i in range(width):
            d, e = U[i+1]-U[i], V[i+1]-V[i]
            assert 1 <= d <= 6 and 1 <= e <= 6
            c = p*U[i+1] - q*V[i+1]
            raw[c] += 1
            right = c+bias
            adjusted[right] += 1
            corrected += int(not -1 <= c <= 2)
            assert -1 <= left <= 2 and -1 <= right <= 2
            assert right-left == p*d-q*e
            left = right
        U = V
    assert U == start and sum(adjusted.values()) == H*width
    print("Period, cells, raw range, corrected range, illegal raw carries",
          H, H*width, (min(raw),max(raw)), (min(adjusted),max(adjusted)), corrected)
    return corrected


def signs():
    # The seam endpoints have the same sign in both overlap strips.
    b, t, H = 9, 500, 788
    a, s = t//3, t+H
    allowed = {(1, 1), (1, 0), (0, -1), (-1, -1)}

    def sign(x, y):
        return (x > y) - (x < y)

    def valid(x):
        return all((sign(x, y), sign(x, z)) in allowed
                   for y, z in [(a-1, a+H), (a+H-1, a)])

    assert all(valid(x) for x in range(8*b))
    assert all(valid(x) for x in range(s-8*b, s))
    assert not valid(a+1)
    for i in range(-b, b):
        for x in [4*b, 8*b-1, s-8*b, s-4*b-1]:
            assert sign(x, a+i) == sign(x, a+H+i)
    print("Sign columns and a failing middle control", 16*b, a+1)


def tag_windows():
    # Position records in a synthetic state trace, not a machine execution.
    cases = set()
    for Q in (2, 3, 4):
        B = factorial(Q)
        N, b = Q*B+1, Q+5
        t = 1000*(N+1)*b
        H = (t//B + 4)*B
        for p in range(1, Q+1):
            state = lambda i: i % p
            seen = {}
            for n in range(N):
                v = t//3 + 10*b*n
                key = state(v), v % B
                if key in seen:
                    u = seen[key]
                    break
                seen[key] = v
            else:
                raise AssertionError("pigeonhole failure")
            a = u+5*b
            copies, rem = divmod(H-(v-u), p)
            assert rem == 0 and copies >= 0
            assert v-a >= 5*b and a > 10*b and t-a > 10*b

            def original(i):
                if i < v-a:
                    return a+i
                if i < v-a+copies*p:
                    return u + (i-(v-a)) % p
                return u+i-(v-a)-copies*p

            assert all(original(i) == a+i for i in range(b))
            assert all(original(H-i) == a-i for i in range(1, b+1))
            for i in (v-a-1, v-a+p-1, v-a+copies*p-1, H-1):
                assert state(original(i)+1) == state(original((i+1) % H))
            cases.add((Q, p))
    print("Synthetic repeated control and cycle lengths", len(cases))


if __name__ == "__main__":
    signs()
    tag_windows()
    assert carries(791, 306) > 0
    assert carries(928, 359) > 0
