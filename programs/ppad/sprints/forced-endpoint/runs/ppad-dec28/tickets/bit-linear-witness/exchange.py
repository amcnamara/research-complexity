"""Exact finite identities for exchange.md. Price comparisons are analytic."""
from itertools import permutations, product
from math import factorial, sqrt


def compose(g, h):
    return tuple(g[i] for i in h)


def inverse(g):
    out = [None]*len(g)
    for i, j in enumerate(g):
        out[j] = i
    return tuple(out)


def gates(k):
    perms = list(permutations(range(k)))
    inv = {g: inverse(g) for g in perms}
    size = len(perms)
    inputs = 0
    target_orders_matter = 0
    # Each local array is exactly the graph of the specified transition,
    # reindexed at one or both endpoints of the target and control.
    for g, h in product(perms, repeat=2):
        first = compose(g, h)
        second = inv[compose(inv[first], g)]
        third = inv[compose(second, inv[first])]
        assert (second, third) == (h, g)
        target_orders_matter += compose(inv[second], first) != g
        inputs += 1
    assert inputs == size**2
    print("k, exchanges, failures with wrong final order:", k, inputs, target_orders_matter)


def insert(basis, v):
    while v:
        j = v.bit_length()-1
        if j in basis:
            v ^= basis[j]
        else:
            basis[j] = v
            return


def expansion():
    k, b = 3, 2
    perms = list(permutations(range(k)))
    n = k*b
    full = (1 << len(perms))-1
    entries = list(product(range(n), repeat=2))
    target, correction = {}, {}
    for i, j in entries:
        # i is the column, j is the row. Masks are over the six settings.
        target[i, j] = correction[i, j] = 0
        for g, order in enumerate(perms):
            if j//k < i//k:
                t = 0
            elif j//k == i//k:
                t = int(order[i % k] == j % k)
            else:
                t = (j+i+g) % 2
            left = int(j == g or j == (g+1) % n)
            right = int(i in (g, n-g-1, (g+2) % n))
            target[i, j] |= t << g
            correction[i, j] |= (left*right) << g
    ordinary = {e: target[e] ^ correction[e] for e in entries}
    basis = {}
    insert(basis, full)
    for _ in range(k):
        for v, w in product(list(basis.values()), ordinary.values()):
            insert(basis, v & w)
    count = kept = nonzero = dropped = 0
    words = list(product(range(n), repeat=k))
    good = [w for w in words if len({i % k for i in w}) == k]
    layer = [w for w in good if sum(i//k for i in w) == 1]
    assert len(layer) == k*factorial(k)
    for a, c in product(words, repeat=2):
        edges = list(zip(a, c))
        true = full
        for e in edges:
            true &= target[e]
        value = 0
        for subset in range(1 << k):
            v = w = full
            for i, e in enumerate(edges):
                if subset >> i & 1:
                    w &= correction[e]
                else:
                    v &= ordinary[e]
            # Send a coefficient label, then multiply the separate
            # correction coefficients and sum over the expansion.
            rebuilt = 0
            while v:
                t = basis[v.bit_length()-1]
                v ^= t
                rebuilt ^= t & w
            value ^= rebuilt
        assert value == true
        count += 1
        if a in good and c in good:
            times_equal = all(i//k == j//k for i, j in edges)
            if not times_equal and true:
                dropped += true.bit_count()
            if a in layer and c in layer:
                expected = sum(1 << g for g, order in enumerate(perms)
                               if times_equal and all(order[i % k] == j % k for i, j in edges))
                assert true == expected
                kept += 1
                nonzero += true.bit_count()
    assert dropped > 0
    assert nonzero == len(layer)*len(perms)
    print("dimension, entry arrays, in layer, nonzero settings, unsliced leaks:",
          len(basis), count, kept, nonzero, dropped)


def bound_checks():
    # Verify the slack after division by k, over a range of log sizes.
    # These comparisons are separate from checking tensor identities.
    count = 0
    for logk in range(64, 8193):
        z = 8/sqrt(logk)
        assert 4*z*z*(2*logk) <= 512.0000001
        assert 2*z*z*(logk-2)/(sqrt(9+z*z)+3) >= 17
        assert 3*(2+(1+z)+1) <= 15
        count += 1
    print("numerical range checks:", count)


if __name__ == "__main__":
    expansion()
    for length in range(2, 7):
        gates(length)
    bound_checks()
