"""Small support and projection tests. Python standard library."""
from itertools import combinations, product


def supports():
    rows = forced = quotas = 0
    for n, m in [(2, 3), (3, 3), (3, 4), (4, 4)]:
        # Every rectangular pattern of absent edges.
        best = worst = 0
        for cols in product(range(2**n), repeat=m):
            costs = [cols.count(1 << i) for i in range(n)]
            assert min(costs) <= m//n
            worst = max(min(costs), worst)
            rows += 1
            # The same pattern interpreted as retained edges in a star forest.
            size = [sum((c >> i) & 1 for c in cols) for i in range(n)]
            if any(c.bit_count() > 1 and any((c >> i) & 1 and size[i] > 1
                                              for i in range(n)) for c in cols):
                continue
            assert all(s <= 1 or s == k for s, k in zip(size, costs))
            best = max(best, min(size))
            forced += 1
        assert worst == m//n
        assert best == m//n
        quotas += 1
    print("absence patterns, common star forests, exact extrema", rows, forced, quotas)


def projections():
    # Truth sets on three old bits. Each coherent pair has at most one
    # nonempty side. The outside guard demands all other center bits.
    full = 255
    bits = [sum(1 << x for x in range(8) if x & (1 << i)) for i in range(3)]
    signals = [0, full] + bits
    pairs = [(x, z) for x in signals for z in signals if x & z == 0]
    conj = {0, full}
    for x in bits:
        conj |= {y & x for y in conj}
    tested = 0
    # One other center, two leaves. Combine conditional rails and guard,
    # then use two different positive circuits for the terminal tests.
    for a, b, c, d in product(pairs, repeat=4):
        off = (a[0] | a[1]) & (b[0] | b[1])
        both = off & (a[1] | c[0] | c[1]) & (b[1] | d[0] | d[1])
        deletion = a[0] | b[1]
        modified = ((a[0] & c[0]) | d[1] | b[1]) & (a[1] | c[1] | b[0])
        assert ((off & deletion) | (both & modified)) in conj
        tested += 1
    print("guarded projections", tested)


def supports_of_minterms():
    checks = 0
    for v in range(5, 11):
        k = (v+1)//2
        all_edges = set(combinations(range(v), 2))
        mins = [set(combinations(s, 2)) for s in combinations(range(v), k)]
        for a, b in combinations(mins, 2):
            z = (a - {min(a-b)}) | {min(all_edges-a)}
            assert (a & b) <= z and len(z) == len(a)
            assert all(c != z for c in mins)
            checks += 1
    print("distinct minterm pairs and false extensions", checks)


if __name__ == "__main__":
    supports()
    projections()
    supports_of_minterms()
