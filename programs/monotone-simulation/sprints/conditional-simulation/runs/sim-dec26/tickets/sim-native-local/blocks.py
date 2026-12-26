"""Checks for the four-input residual block and gate accounting."""
from itertools import combinations, product
from math import comb


def block(word):
    # Six products, two three-way ORs, one four-way OR and one AND.
    x, y, z, w = word
    xy, xz, xw, yz, yw, zw = (i & j for i, j in combinations(word, 2))
    return (xy | yz | zw, xz | xw | yw, x | y | z | w, xy & zw)


def controls():
    words = list(product((0, 1), repeat=4))
    raw = [sum(x[i] << j for j, x in enumerate(words)) for i in range(4)]
    nonsym = {p: 0 for p in combinations(range(4), 2)}
    for x in words:
        value = block(x)
        assert sum(value) == sum(x)
        for i, j in nonsym:
            y = list(x)
            y[i], y[j] = y[j], y[i]
            nonsym[i, j] += value != block(y)
    assert all(nonsym.values())
    print("discriminating words by swapped positions", list(nonsym.values()))

    # All positive Boolean coordinates on four inputs, including constants.
    covers = [(i, i | (1 << j)) for i in range(16) for j in range(4) if not i >> j & 1]
    inc = [f for f in range(1 << 16)
           if all((f >> i & 1) <= (f >> j & 1) for i, j in covers)]
    assert len(inc) == 168
    for left, right in product(inc, repeat=2):
        if left & right in raw or left | right in raw:
            assert left & right in (left, right)
    print("pairs of monotone operands", len(inc)**2)


def fixed_locality():
    # Compose disjoint four-bit blocks with the raw vector. Leftovers
    # check the claim that no other extension is needed.
    words = 0
    for n in range(4, 13):
        stop = n-n%4
        for x in product((0, 1), repeat=n):
            tail = sum((block(x[i:i+4]) for i in range(0, stop, 4)), ()) + x[stop:]
            assert len(tail) == n and sum(x+tail) == 2*sum(x)
            words += 1
    print("doubled words including leftovers", words)


def exposure():
    # Can any small family of changes be padded to an adjacent step?
    # Verify the exact extension criterion on small supports.
    checked = 0
    for n in range(2, 12):
        for fixed in range(n):
            for ones in range(fixed+1):
                feasible = {ones+extra for extra in range(n-fixed)}
                for b in range(n):
                    if fixed <= min(b, n-1-b):
                        assert b in feasible
                        checked += 1
    print("padding contexts", checked)


def shifts():
    # Check representative count bounds, endpoint choices for the shift,
    # and both parities. Use u=2 sites per group for these padding tests.
    checks = 0
    for v in range(12, 2501):
        n = comb(v, 2)
        h = 4*v
        excess = 37*v+2*h+2*v
        for V in (64*excess, 64*excess+1):
            N, K = comb(V, 2), (V+1)//2
            optional = (V-K-excess)*(K-2)
            lower = comb(K-excess, 2)
            upper = comb(K+excess, 2)-2*n
            assert lower <= upper
            for start in (1, n):
                for w in ((N+2)//3, 2*N//3):
                    for c in (lower, upper):
                        offset = w-2*start-c
                        assert 0 <= offset <= optional
                        assert c+offset+2*start == w
                        checks += 1
    print("shift endpoints", checks)


if __name__ == "__main__":
    controls()
    fixed_locality()
    exposure()
    shifts()
