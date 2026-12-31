"""Finite tests for winning comparisons. No search for a graph or objective."""
from itertools import product, combinations_with_replacement
from math import comb


def partial():
    n = 6
    choices = list(product(range(2), repeat=n))
    count = 0
    for p in product((-1, 0, 1), repeat=n):
        c = sum(all(t == -1 or t == u for t, u in zip(p, b)) for b in choices)
        assert c * 2**(n-p.count(-1)) == 2**n
        count += 1
    print(count, "partial orientations")


def tie_test():
    # A and B feed C. C occurs twice in the winner of the last comparison.
    # The other input is a convex maximum and never needs a branch choice.
    def values(w):
        x, y, z = w
        a, b = max(x, y), max(z, 0)
        other = max(x+y, z)
        return a, b, 2*max(a, b), other

    def good(w, bit):
        x, y, z = w
        return 2*((x, y)[bit[0]], (z, 0)[bit[1]])[bit[2]] > values(w)[-1]

    endpoints = []
    for w in product(range(-2, 3), repeat=3):
        a, b, c, d = values(w)
        if c <= d:
            continue
        endpoints.append(w)
        x, y, z = w
        required = {}
        if a >= b and x != y:
            required[0] = int(y > x)
        if b >= a and z != 0:
            required[1] = int(z < 0)
        if a != b:
            required[2] = int(b > a)
        for bit in product(range(2), repeat=3):
            if all(bit[i] == s for i, s in required.items()):
                assert good(w, bit)
    count = 0
    for bit in product(range(2), repeat=3):
        accepted = [w for w in endpoints if good(w, bit)]
        for p, q in combinations_with_replacement(accepted, 2):
            assert good(tuple(x+y for x, y in zip(p, q)), bit)
            count += 1
    # Keeping just the first child at the tie A=B loses control of B.
    assert values((1, -1, 1)) == (1, 1, 2, 1)
    assert not good((1, -1, 1), (0, 1, 1))
    print(len(endpoints), "winning endpoints,", count, "compatible midpoint tests")


def groups(k):
    histories = stages = words = 0
    # Include unused positions, arbitrary group sizes and all orders.
    for length in range(1, k+1):
        for f in product(range(length+1), repeat=k):
            if any(j not in f for j in range(1, length+1)):
                continue
            histories += 1
            blocks = [sum(1 << i for i in range(k) if f[i] == j)
                      for j in range(1, length+1)]
            # Powers of 64 and a small interior perturbation as in levels.md.
            z = [64**(length+1-j) for j in range(1, length+1)]
            y = [-i-1 if t == 0 else z[t-1]-(0 if i == f.index(t) else i+1)
                 for i, t in enumerate(f)]
            earlier = 0
            for j, a in enumerate(blocks):
                stages += 1
                h = f.index(j+1)
                s = y[h]
                gap = min([s]+[abs(v) for i, p in enumerate(y) if i != h
                               for v in (2*s-4*p, 2*p-4*s)])
                assert gap == s > 0
                assert all(abs(v) > s for i, p in enumerate(y) if i != h
                           for v in (2*s-4*p, 2*p-4*s))
                assert sum(1 << i for i, p in enumerate(y) if s < 2*p and p < 2*s) == a
                prefix_word = sum(b & -b for b in blocks[:j])
                observed = 0
                for payload in range(1 << k):
                    x = prefix_word | (payload & ~earlier)
                    truncated = sum(z[t]*(1-(blocks[t] & x).bit_count())**2
                                    for t in range(j+1))
                    assert truncated == s*(1-(payload & a).bit_count())**2
                    if payload.bit_count() == 1 and truncated == 0:
                        observed |= payload
                    words += 1
                assert observed == a
                earlier |= a
    print(histories, "ordered histories,", stages, "stages,", words, "payloads")


def audit():
    k, r = 2**16, 256
    g = k*k
    d = 0
    while 3**(d+1) <= g*2**(d+1):
        d += 1
    v = sum(comb(k, j) for j in range(d+1))
    # If 2^a times k^2 times the cap is at most B, success is <= 2^-a
    # outside the exceptional fraction. Round downward using integers only.
    def bits(cap):
        return sum(max(0, (comb(n, r)//(k*k*cap)).bit_length()-1)
                   for n in range(k, 0, -r))
    print("k =", k, "r =", r, "d =", d, "general", bits(v), "single", bits(g))


if __name__ == "__main__":
    partial()
    tie_test()
    groups(5)
    audit()
