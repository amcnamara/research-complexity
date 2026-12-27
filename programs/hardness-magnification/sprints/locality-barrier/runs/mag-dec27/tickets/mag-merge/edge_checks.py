"""Finite checks on the structural comparison in edges.md.

The examples use small parameters to exercise identities, not asymptotic
sizes. The rank checks work over the binary field. Run with assertions on.
"""

from itertools import combinations, product
from random import Random

from checks import binary_rank


def multiply(a, b):
    # Binary polynomial product, without truncation.
    accum = 0
    while b:
        if b & 1:
            accum ^= a
        a <<= 1
        b >>= 1
    return accum


def shear(w, a, k, m):
    # Right multiplication by U(p) D(z) U(p) modulo z^m.
    p = (1 << (k + 1)) | (a << 1)
    mask = (1 << m) - 1
    result = []
    for x, y in (w[:2], w[2:]):
        y ^= multiply(x, p)
        x ^= y << 1
        y ^= multiply(x, p)
        result.extend((x & mask, y & mask))
    return tuple(result)


IDENTITY = (1, 0, 0, 1)


def graph_checks():
    k, m = 2, 4
    total = 0
    for entries in product(range(1 << (m - 1)), repeat=4):
        w = tuple((a << 1) | b for a, b in zip(entries, IDENTITY))
        neighbors = set()
        for i in range(1 << k):
            v = shear(w, i, k, m)
            assert shear(v, i, k, m) == w
            neighbors.add(v)
            total += 1
        assert len(neighbors) == 1 << k
    # Deliberate loss of injectivity if the degree cutoff is too low.
    assert shear(IDENTITY, 0, k, 2) == shear(IDENTITY, 1, k, 2)

    def walk(w, last, length):
        if length == 7:
            return 0
        count = 0
        for i in range(1 << k):
            if i == last:
                continue
            v = shear(w, i, k, 3 * 7 * (k + 1) + 1)
            assert v != IDENTITY
            assert max(x.bit_length() - 1 for x in v) <= 3 * (length + 1) * (k + 1)
            count += 1 + walk(v, i, length + 1)
        return count

    print("directed labels from left", total, "reduced products", walk(IDENTITY, None, 0))


def xor_all(values):
    result = 0
    for v in values:
        result ^= v
    return result


def two_reads(data, a, b, size):
    i, s = divmod(a, size)
    j, t = divmod(b, size)
    banks = [data[x:x+size] for x in range(0, len(data), size)]
    banks.append(tuple(map(xor_all, zip(*banks))))
    # One offset request per bank, including the parity bank.
    replies = tuple(row[s if h == i else t] for h, row in enumerate(banks))
    second = replies[j] if i != j else xor_all(v for h, v in enumerate(replies) if h != i)
    return replies[i], second


def bank_checks():
    count = 0
    for data in product(range(2), repeat=8):
        for a, b in product(range(8), repeat=2):
            assert two_reads(data, a, b, 2) == (data[a], data[b])
            count += 1
    print("two-read cases", count)


def matrix_checks():
    # For every quotient map with <= 3 inputs, enumerate all local matrices.
    # The expected left kernel size after truncating to d independent rows
    # is exactly 1 + (2^d-1) 2^(-g).
    tested = 0
    g = 2
    for b in range(1, 4):
        for rows in product(range(1 << b), repeat=b):
            independent = []
            for row in rows:
                if binary_rank(independent + [row]) > len(independent):
                    independent.append(row)
            d = min(g, len(independent))
            mass = 0
            for vectors in product(range(1 << g), repeat=b):
                projected = [xor_all(v for i, v in enumerate(vectors) if (r >> i) & 1)
                             for r in independent[:d]]
                mass += 1 << (d - binary_rank(projected))
                tested += 1
            assert mass * (1 << g) == (1 << (b * g)) * ((1 << g) + (1 << d) - 1)
    print("projected local matrices", tested)


def forest_checks():
    # Incidence columns indexed by 5 vertices. Each bucket has 2 columns.
    # Enumerate every nonempty forest in K_{2,3}, every two-way assignment
    # of its vertices, and all choices of the two random matrices.
    edges = list(product(range(2), range(2, 5)))
    masks = matrices = 0
    for a in range(1, 5):
        for chosen in combinations(edges, a):
            columns = [sum(1 << i for i, e in enumerate(chosen) if v in e) for v in range(5)]
            if binary_rank(columns) < a:
                continue
            pivots = []
            for v, col in enumerate(columns):
                if binary_rank([columns[x] for x in pivots] + [col]) > len(pivots):
                    pivots.append(v)
            assert len(pivots) == a
            for address in product(range(2), repeat=5):
                ideal = [[columns[v] for v in pivots if address[v] == j][:2] for j in range(2)]
                before = binary_rank(ideal[0] + ideal[1])
                assert before == sum(map(len, ideal))
                actual = []
                for j in range(2):
                    support = [col for v, col in enumerate(columns) if address[v] == j]
                    sums = [xor_all(c for i, c in enumerate(support) if (x >> i) & 1)
                            for x in range(1 << len(support))]
                    actual.append(list(product(sums, repeat=2)))
                halfway = 0
                for first in actual[0]:
                    fixed = binary_rank([*first, *ideal[1]])
                    halfway += fixed
                    after = sum(binary_rank([*first, *second]) for second in actual[1])
                    assert after >= (fixed - 1) * len(actual[1])
                assert halfway >= (before - 1) * len(actual[0])
                matrices += len(actual[0]) * len(actual[1])
                masks += 1
    print("forest assignments", masks, "two-bucket choices", matrices)


def anchor_checks():
    # n=28, two disjoint 2-bit chunks, 4 edges per star, 3 source bits.
    # No enumeration of the large ambient table is needed.
    k, m = 4, 7
    n = 4 * (m - 1) + k
    all_ones = (1 << n) - 1
    stars = []
    for shift, fixed in product([0, 2], [0, all_ones]):
        stars.append([fixed ^ (i << shift) for i in range(4)])

    def endpoints(x):
        y = x >> k
        w = tuple((((y >> (i * (m - 1))) & ((1 << (m - 1)) - 1)) << 1) | c
                  for i, c in enumerate(IDENTITY))
        v = shear(w, x & ((1 << k) - 1), k, m)
        packed = sum((z >> 1) << (i * (m - 1)) for i, z in enumerate(v))
        return y, packed | (1 << (n - k))

    rng = Random(37)
    basis = [rng.randrange(8) for _ in range(8)]
    assert binary_rank(basis) == 3
    lists = [[rng.randrange(16) for _ in range(16)] for _ in range(4)]
    # Parity groups for five affine forms and two 2-bit indices.
    seed_size = 5 * (n - k + 2) + 4
    h, group_count, r = 4, 256, 2
    groups = [[] for _ in range(group_count)]
    tags = set()
    for i in range(group_count):
        for shift, prefix in [(0, 1 << 14), (2, 1 << 15)]:
            for flip in [0, all_ones]:
                group = [(prefix | (i << 4) | (u << shift)) ^ flip for u in range(h)]
                assert tags.isdisjoint(group)
                tags.update(group)
                groups[i].append(group)
                assert all(sum((x >> j) & 1 for x in group) % 2 == 0 for j in range(n))
    assert all(x not in tags for star in stars for x in star)
    assert group_count > seed_size + 2*r
    for j, side in product(range(n), range(2)):
        for copies in groups:
            assert any(all(((x >> j) & 1) == side for x in group) for group in copies)
    print("parity groups visible across halves", group_count * 2 * n)
    passed = checks = 0
    for _ in range(1000):
        forms = [rng.getrandbits(n - k + 2) for _ in range(5)]
        chosen = [rng.randrange(4) for _ in range(2)]

        def projected(v):
            v |= 1 << (n - k + 1)
            a = sum((((v & row).bit_count() % 2) << j) for j, row in enumerate(forms))
            i, h = a & 1, a >> 1
            row = lists[chosen[i]][h]
            return xor_all(basis[4*i+j] for j in range(4) if (row >> j) & 1)

        tests = [[xor_all(projected(v) for v in endpoints(x)) for x in star] for star in stars]
        if min(map(binary_rank, tests)) != 3:
            continue
        passed += 1
        for i, b in product(range(n), range(2)):
            def inside(x):
                return (x >> i) & 1 == b

            idx = next(j for j, s in enumerate(stars) if all(map(inside, s)))
            assert len({tuple((row & z).bit_count() % 2 for row in tests[idx])
                        for z in range(8)}) == 8
            checks += 1
    assert 0 < passed < 1000
    print("tested seeds", 1000, "allowed", passed, "recoverable halves", checks)


def masks_check():
    # Conditioning on the parity of each group costs exactly one rank
    # per fully contained group on every subset, before the embedding.
    tests = 0
    for h in (4, 8):
        mask_rows = [1 << i for i in range(h - 1)] + [(1 << (h - 1)) - 1]
        rows = mask_rows + [x << (h - 1) for x in mask_rows]
        for mask in range(1 << (2 * h)):
            selected = [x for j, x in enumerate(rows) if (mask >> j) & 1]
            full = (1 << h) - 1
            cost = int(mask & full == full) + int(mask >> h == full)
            assert binary_rank(selected) == len(selected) - cost
            tests += 1
    print("masked subsets", tests)


def budget_checks():
    # Sample the bank costs and a conservative numerical overhead.
    # These are checks of growth and rounding, not generated netlists.
    for j in (13, 14, 15):
        ell = 1 << j
        s = 1 << ell
        n = 1 << (ell // 2)
        u, M, low, banks = ell - 6*j, s // ell**5, ell**3, ell**2
        g = s * (u - 2) // M
        assert M % (low * banks) == 0
        high = M // banks // low
        groups = (low + u - 1) // u
        single = (low + high + 1)*ell + groups*(1 << u) + g*high*(groups + 1)
        bank_cost = (banks + 1)*single
        seed_bits = (n + 2)*(ell + (g**5-1).bit_length()) + M*(g**6-1).bit_length()
        reserved = (6 + 8*(seed_bits + 2*n*ell + 1))*ell**2
        overhead = 1000*(n*ell**2 + reserved + g**15)
        assert reserved < s // ell
        assert n + seed_bits < s // ell**2
        assert bank_cost + overhead <= s
        print("ell", ell, "bank cost per million", 10**6*bank_cost//s)


if __name__ == "__main__":
    graph_checks()
    bank_checks()
    matrix_checks()
    forest_checks()
    anchor_checks()
    masks_check()
    budget_checks()
