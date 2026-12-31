"""Exact finite checks of the calibrated-price payment identities."""
from fractions import Fraction as F
from itertools import combinations, permutations, product


def pair(i, j):
    return (min(i, j), max(i, j))


def test_bank(labels, controls, payloads):
    indices = sorted(labels + controls + payloads)
    atoms = ([("A", i, j) for i, j in permutations(indices, 2)]
             + [(tag, i, j) for tag in ("P", "H")
                for i, j in combinations(indices, 2)])
    n = len(atoms)
    slot = {atom: k for k, atom in enumerate(atoms)}
    size = 4 * n
    positions = list(product(controls, payloads))
    rows = list(product(controls, payloads, product((0, 1), repeat=len(labels))))

    def scores(singles, pairs):
        def evaluate(tag, i, j):
            c = pairs.get(pair(i, j), 0)
            if tag == "A":
                return 2 * (singles.get(i, 0) + c)
            return -c if tag == "P" else F(-c, 2)
        return [evaluate(*a) for a in atoms]

    # Selector square plus a small multiple of the selector residual times
    # a bank-weighted sum. This is zero on the full root and positive elsewhere.
    singles = {i: -100 for i in labels}
    pairs = {pair(i, j): 200 for i, j in combinations(labels, 2)}
    for i in controls + payloads:
        singles[i] = -i
        for j in labels:
            pairs[pair(i, j)] = i
    root = scores(singles, pairs)

    def costs(row):
        h, k, mask = row
        sigma = dict(zip(labels, mask))
        w = {pair(h, k): 1}
        for j in labels:
            w[pair(h, j)] = w[pair(k, j)] = -sigma[j]
        return scores(sigma, w)

    def vertex(v, tie):
        order = sorted(range(n), key=lambda i: (root[i], v[i], tie*i))
        z = [0] * n
        for rank, i in enumerate(order):
            z[i] = n - rank
        return z

    def dot(c, z):
        return sum(a*b for a, b in zip(c, z))

    def transfer(z, donor, recipients):
        result = list(z)
        weight = 0
        for i in recipients:
            assert root[i] == root[donor] == 0 and z[donor] - z[i] >= 1
            lam = F(2, size) / (z[donor] - z[i])
            weight += lam
            change = lam * (z[donor] - z[i])
            result[i] += change
            result[donor] -= change
        assert 0 <= weight <= 1
        return result

    tests = {}
    for r in rows:
        v = costs(r)
        f = [F(-int(c <= -2), 2) for c in v]
        g = [F(-int(c <= -1), 2) for c in v]
        l = [x-y-z for x, y, z in zip(v, f, g)]
        tests[r] = [(c, dot(c, vertex(c, 1))) for c in [v, f, g, l]]
    tested = pairs_checked = 0
    for own in rows:
        a, b, my_bits = own
        v = costs(own)
        v1, v2 = vertex(v, 1), vertex(v, -1)
        for label, bit in zip(labels, my_bits):
            if bit:
                continue
            for prob in (F(0), F(1, 3), F(1)):
                z = [prob*x + (1-prob)*y for x, y in zip(v1, v2)]
                zf = transfer(z, slot["P", *pair(a, b)],
                              [slot["A", a, label], slot["A", b, label]])
                zg = transfer(z, slot["H", *pair(a, b)],
                              [slot["P", *pair(i, j)] for i, j in positions
                               if (i, j) != (a, b)])
                for r, test in tests.items():
                    h, k, sig = r
                    s = sig[labels.index(label)]
                    H = (int(h == a) - s) * (int(k == b) - s)
                    d, f, g, l = [size*(dot(c, y)-opt) for (c, opt), y
                                  in zip(test, [z, zf, zg, z])]
                    assert min(d, f, g, l) >= 0 and H+d == 1+s+f+g+l
                    if own != r:
                        assert d >= size
                        pairs_checked += 1
                    else:
                        assert d == 0 and H == 1
                    tested += 1
    return tested, pairs_checked


def check_rectangles():
    # Enumerate every set of positions in a four by four block.
    checked = 0
    for graph in product(range(16), repeat=4):
        if all((a & b).bit_count() <= 1 for a, b in combinations(graph, 2)):
            m = sum(a.bit_count() for a in graph)
            assert m*m <= 4*m + 4**3
            checked += 1
    return checked


if __name__ == "__main__":
    banks = [((1, 2), (3, 4), (5, 6)), ((6, 1), (5, 2), (4, 3)),
             ((2, 5, 1), (7, 3), (4, 6))]
    counts = [test_bank(*bank) for bank in banks]
    print("Marked entries and distinct-row gaps", *map(sum, zip(*counts)))
    print("Rectangle-free graphs", check_rectangles())
