"""Challenge the constant-record inference and the nonlinear escape."""
from itertools import product, permutations, combinations
from math import prod


def bits(n):
    return product((0, 1), repeat=n)


def second_tree():
    # Group of k variables per tree. Two distinct labels entirely outside
    # each view. Every local input has a genuine positive completion.
    total = 0
    for k in range(2, 6):
        cube = list(bits(k))
        for mask in cube:
            if not 0 < sum(mask) < k:
                continue
            for chosen, side in product(cube, (0, 1)):
                aux = [1]*k
                j = next(i for i in range(k) if mask[i] != side)
                aux[j] = prod(chosen)
                assert (prod(chosen) ^ prod(aux)) == 0
                assert all(x == 1 for x, m in zip(aux, mask) if m == side)
                total += 1
        assert sum(prod(z) for z in cube) == 1
        for projection in range(1 << k):
            if projection == (1 << k)-1:
                continue
            seen = [tuple(x[j] for j in range(k) if projection & (1 << j)) for x in cube]
            assert all(seen.count(v) % 2 == 0 for v in set(seen))
    print("one-sided positive completions", total)


def mixed():
    count = 0
    for j in range(5):
        for d in product(range(7), repeat=j):
            for k0 in [0, 3, 31]:
                for p0 in range(k0+1):
                    v = p0 + (k0+1)*sum((7**i)*t for i, t in enumerate(d))
                    assert v < (k0+1)*7**j
                    r, p = divmod(v, k0+1)
                    decoded = p % 2
                    for _ in range(j):
                        r, t = divmod(r, 7)
                        decoded ^= t == 6
                    assert decoded == (p0 + d.count(6)) % 2
                    assert not r
                    count += 1
    print("growing mixed radix tests", count)


def products():
    masks = list(combinations(range(4), 2))
    count = 0
    for order in permutations(range(6)):
        owner = [next(i for i, c in enumerate(masks) if a % 4 in c and b % 4 in c)
                 for a, b in zip(order[::2], order[1::2])]
        for signs in bits(3):
            for x in bits(3):
                on = [1]*6
                for g, bit, want in zip(owner, x, signs):
                    on[g] &= bit == want
                assert (sum(on) == 6) == (x == signs)
                count += 1
    print("arbitrary paired order and reversed literals", count)


def shared_word():
    # Test actual threshold extraction on all syntactically possible
    # words, with both answers, at every comparison index.
    n = 0
    for k in range(7):
        for x in bits(k):
            p = sum(b << (k-i-1) for i, b in enumerate(x))
            for c in range(2):
                a = b = 0
                for index, y in enumerate(bits(k)):
                    u, v = c, 0
                    for old, guess in reversed(tuple(zip(x, y))):
                        if guess:
                            u, v = old & u, old & v
                        else:
                            u, v = old | u, old | v
                    assert u == (2*p+c >= 2*index+1)
                    assert v == (2*p+c >= 2*index+2)
                    assert u-v == ((index == p) and c)
                    a += u
                    b += v
                    n += 1
                assert (a, b) == (p+c, p)
    print("actual comparison words, answers and thresholds", n)


if __name__ == "__main__":
    second_tree()
    mixed()
    products()
    shared_word()
