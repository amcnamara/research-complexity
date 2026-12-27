"""Independent finite controls for the fixed-deficit review. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, floor


def ceildiv(a, b):
    return (a + b - 1) // b


def clog(x):
    return (x - 1).bit_length()


def dependence():
    """Restrict a random linear map to four words forming a binary plane."""
    histogram = Counter()
    for u, v in product(range(8), repeat=2):
        images = (0, u, v, u ^ v)
        histogram[sum(x == y for x, y in combinations(images, 2))] += 1
    assert histogram == {0: 42, 2: 21, 6: 1}
    assert sum(j * count for j, count in histogram.items()) == 6 * 64 // 8
    fresh = [Fraction(comb(6, j) * 7**(6-j), 8**6) for j in range(7)]
    assert sum(fresh) == 1 and fresh[0] != Fraction(histogram[0], 64)
    assert sum(p * 2**j for j, p in enumerate(fresh)) == Fraction(9, 8)**6
    assert sum(p * (Fraction(1, 2) if j == 0 else 1)
               for j, p in enumerate(fresh)) == 1 - Fraction(7, 8)**6 / 2
    print("Shared matrix hit counts", sorted(histogram.items()), "out of 64")
    print("Fresh matrix clean probability", fresh[0])


def gate_test():
    """Small table with an incomplete column chunk and unused rows and pairs."""
    pair_bits, d, v, k, ell = 4, 7, 3, 2, 3
    n, B = pair_bits + d, 1 << v
    rows = [0xA5, 0xB8, 0x00, 0x55, 0xA5, 0xFF]
    R, G = len(rows), 2
    pairs = [4*i + j for i, j in combinations(range(4), 2)]
    possible = list(product(pairs, range(G)))
    # A wire is a bitset with one bit for each complete address.
    locations = 1 << n
    zero, one = 0, (1 << locations) - 1
    literals = []
    for i in range(n):
        wire = sum(1 << j for j in range(locations) if j & (1 << i))
        literals.append((one ^ wire, wire))
    count = 2 + n

    def conjunction(x, y):
        nonlocal count
        count += 1
        return x & y

    def disjunction(xs):
        nonlocal count
        count += max(0, len(xs) - 1)
        result = zero
        for x in xs:
            result |= x
        return result

    def decoder(bits):
        bank = [one]
        for bit in bits:
            bank = [conjunction(x, y) for y in literals[bit] for x in bank]
        return bank

    columns = decoder(range(v))
    low = clog(R)
    prefix = one
    for i in range(v + low, d):
        prefix = conjunction(prefix, literals[i][0])
    indicators = [conjunction(prefix, x) for x in decoder(range(v, v + low))[:R]]
    positions = [v] + list(range(d, n))
    parts = [decoder(positions[i:i+k]) for i in range(0, len(positions), k)]
    banks = []
    for start in range(0, B, ell):
        bank = [zero]
        for column in columns[start:start+ell]:
            bank += [disjunction([x, column]) for x in bank]
        banks.append(bank)
    A, U = len(banks), len(parts)
    setup = count
    worst = 0
    for word in range(1 << len(possible)):
        count = setup
        hits = [(p, g) for j, (p, g) in enumerate(possible) if word >> j & 1]
        active = [j for j in range(R) if any(g == j % G for _, g in hits)]
        expected = sum(rows[j] << ((p << d) + j * B)
                       for p, g in hits for j in range(g, R, G))
        terms = []
        for p, g in hits:
            address = G*p + g
            wires = [part[(address >> (i*k)) % len(part)] for i, part in enumerate(parts)]
            term = wires[0]
            for wire in wires[1:]:
                term = conjunction(term, wire)
            terms.append(term)
        mask = disjunction(terms)
        # Transpose synthesis. Gather row selectors by equal patterns in each chunk.
        products = []
        for i, bank in enumerate(banks):
            bins = {}
            for row in active:
                pattern = (rows[row] >> (i*ell)) % len(bank)
                bins.setdefault(pattern, []).append(indicators[row])
            for pattern, members in bins.items():
                products.append(conjunction(disjunction(members), bank[pattern]))
        table = conjunction(mask, disjunction(products))
        bound = (U*len(hits) + U*2**(k+1) + A*len(active) + 2*A*2**ell
                 + 2*B + 5*R + d + n + 3)
        assert table == expected and count <= bound
        worst = max(worst, count)
    print("Gate checks", 1 << len(possible), "patterns x", locations, "addresses, max gates", worst)


def budget(k, c):
    # Deliberately take widths between powers of two. No truth table is allocated.
    w, T = 3 * 2**(k-1) + 17, 2**c
    assert w.bit_length() == k+1
    d = clog(w**3)
    n = 2*w + d
    s = n*n
    L = clog(s)
    delta = Fraction(1, 2**T)
    g = (delta*k*w // (32*T)).bit_length() - 1
    G = 1 << g
    assert delta*k*w / (64*T) < G <= delta*k*w / (32*T)
    v = clog(L*L)
    B = 1 << v
    R = G * ceildiv(s*(L+16), G*B)
    assert R*B <= 2**d and g + v <= d
    D = d+2
    assert D*D + 2*D <= s and clog(D+s*s) < s
    assert s*(L+6) < R*B
    U = ceildiv(2*w+g, k)
    ell = L-clog(L**5)
    A = ceildiv(B, ell)
    active = floor((1 - delta/2)*R)
    hit_terms = U*G*T
    fixed = U*2**(k+1) + 2*A*2**ell + 2*B + 5*R + d + n + 3
    assert hit_terms <= delta*s/32
    gate_count = fixed + hit_terms + active*A
    print("k", k, "c", c, "upper bound / budget", format(float(Fraction(gate_count, s)), ".7f"))
    return gate_count < s


if __name__ == "__main__":
    dependence()
    gate_test()
    assert not budget(32, 2)
    for parameters in ((512, 1), (4096, 2), (65536, 3)):
        assert budget(*parameters)
