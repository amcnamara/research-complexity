"""Exact budgets and finite witness tests for rows.md. No hard table is computed."""
from fractions import Fraction
from itertools import combinations


def ceildiv(a, b):
    return (a + b - 1) // b


def clog2(n):
    return (n-1).bit_length()


def ledger(k, deficit):
    # Only parameter sizes are materialized, never the list or the template.
    w, t = 1 << k, 1 << deficit
    d = 3*k
    n = 2*w+d
    s = n**2
    L = clog2(s)
    delta = Fraction(2*t-1, 2*t)**(t*(t-1))
    group_bits = (delta*k*w // (32*t)).bit_length()-1
    G = 1 << group_bits
    assert delta*k*w/(64*t) < G <= delta*k*w/(32*t)
    v = clog2(L*L)
    B = 1 << v
    R = G * ceildiv(s*(L+16), G*B)
    assert R*B <= 1 << d and R % G == 0
    assert group_bits <= d-v and clog2(s+d+2) <= L+1
    bits = 1+5*s+(s+1)*(L+1)
    assert bits < s*(L+16) <= R*B
    assert bits < R*B-G  # force one 1 per group
    assert 2*group_bits+deficit < 2*w  # G² T < Q, so Pr[W > P] < 1/2
    ell = L-clog2(L**5)
    assert ell > 0
    A = ceildiv(B, ell)
    U = ceildiv(2*w+group_bits, k)
    Z = G*t
    active = int((1-delta/2)*R)
    assert U*Z <= delta*s/32
    mask = U*Z + U * (1 << (k+1))
    table = active*(A+1) + A*(1 << ell)
    size = mask + table + 2*B + 5*R+d+n+3
    print(f"log2(w)={k}, deficit={deficit}, upper cost / n² = {float(Fraction(size, s)):.6f}")
    if k >= 512:
        # Check the sufficient finite inequalities used in witnessCost.
        assert R*(A+1) <= s*(1+delta/4)
        assert size-U*Z-active*(A+1) <= delta*s/8
    return size < s


def distinct_flags():
    # Four positions and a rank-three projection on four-bit differences.
    # Every hidden direction gives one possible kernel {0, direction}.
    # Separate flags using lists with at most one nonzero word.
    samples = [[0]*4] + [[v if i == j else 0 for i in range(4)]
                        for j in range(4) for v in range(1, 16)]
    outputs = set()
    for i, j in combinations(range(4), 2):
        for v in range(1, 16):
            signature = tuple((x[i] ^ x[j]) in (0, v) for x in samples)
            assert signature[0] and not all(signature)
            outputs.add(signature)
    assert len(outputs) == 6*15
    print(f"{len(outputs)} pair and kernel flags distinguished on {len(samples)} lists")


def toy():
    # w=2, six pair blocks, six used rows out of eight, two groups,
    # four columns. Evaluate gates as truth tables on all 512 addresses.
    # These deliberately small dimensions test the witness identity only.
    w, d, v, R, G, ell, k = 2, 5, 2, 6, 2, 3, 1
    n = 2*w+d
    B = 1 << v
    rowbits = d-v
    A = ceildiv(B, ell)
    edges = [4*i+j for i, j in combinations(range(4), 2)]
    flags = [(pair, g) for pair in edges for g in range(G)]
    U = ceildiv(2*w+clog2(G), k)
    template = [0b1011, 0b1100, 0b0001, 0b1111, 0b0011, 0b0110]

    # A bank of basis vectors evaluated on the full input cube.
    ones = (1 << (1 << n))-1
    inputs = [sum(1 << x for x in range(1 << n) if (x >> i) & 1) for i in range(n)]
    cost = 2+n  # two constants, shared negations
    literals = [(ones ^ x, x) for x in inputs]

    def both(a, b):
        nonlocal cost
        cost += 1
        return a & b

    def either(a, b):
        nonlocal cost
        cost += 1
        return a | b

    def minterms(positions):
        wires = [ones]
        for i in positions:
            wires = [both(u, lit) for lit in literals[i] for u in wires]
        return wires

    def disjoin(seq):
        it = iter(seq)
        acc = next(it, 0)
        for val in it:
            acc = either(acc, val)
        return acc

    columns = minterms(range(v))
    low = clog2(R)
    high = ones
    for i in range(v+low, d):
        high = both(high, literals[i][0])
    rows = [both(high, u) for u in minterms(range(v, v+low))[:R]]
    chunks = [minterms([i]) for i in [v, *range(d, n)]]
    banks = []
    for start in range(0, B, ell):
        bank = [0]
        for term in columns[start:start+ell]:
            bank += [either(u, term) for u in bank]
        banks.append(bank)
    shared = cost
    for bits in range(1 << len(flags)):
        cost = shared
        hits = {(p, g) for j, (p, g) in enumerate(flags) if (bits >> j) & 1}
        mask_terms = []
        for p, g in hits:
            address = G*p+g
            conjunction = chunks[0][address & 1]
            for i, chunk in enumerate(chunks[1:], 1):
                conjunction = both(conjunction, chunk[(address >> i) & 1])
            mask_terms.append(conjunction)
        mask = disjoin(mask_terms)
        touched = {g for _, g in hits}
        supplied = []
        for z in range(R):
            if z % G in touched:
                f = disjoin(bank[(template[z] >> (i*ell)) % len(bank)]
                            for i, bank in enumerate(banks))
                supplied.append(both(rows[z], f))
        actual = both(mask, disjoin(supplied))
        expected = sum(template[z] << ((p << d) + z*B)
                       for p, g in hits for z in range(g, R, G))
        assert actual == expected
        budget = (U*len(hits) + U*(1 << (k+1)) + len(supplied)*(A+1)
                  + A*(1 << ell) + 2*B + 5*R + d + n + 3)
        assert cost <= budget
    print(f"{1 << len(flags)} hit patterns × {1 << n} addresses: identities and budgets pass")


if __name__ == "__main__":
    toy()
    distinct_flags()
    # The proposed budget is asymptotic. Retain a failing small-size bound.
    assert not ledger(32, 2)
    for k, deficit in [(512, 1), (2048, 2), (8192, 3)]:
        assert ledger(k, deficit)
