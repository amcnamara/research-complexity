"""Finite checks of the factor identities in shared.md on synthetic tables."""
from itertools import product


def parity(x):
    return x.bit_count() % 2


def bit(x, i):
    return (x >> i) & 1


def sampled_pairs(n):
    """Use the same color selection for every input table."""
    p = (4*n-1).bit_length()
    groups = [sum(1 << j for j in range(i, n, p)) for i in range(p)]
    m = 1 << (n-p)
    classes = [[] for _ in range(1 << p)]
    for z in range(1 << n):
        color = sum(parity(g & z) << i for i, g in enumerate(groups))
        classes[color].append(z)
    assert all(len(c) == m for c in classes)
    free = set(range(1 << p))
    pairs = []
    used = set()
    for i in range(n):
        diff = 1 << (i % p)
        a = min(c for c in free if c ^ diff in free)
        free.difference_update((a, a ^ diff))
        block = [(z, z ^ (1 << i)) for z in classes[a]]
        assert sorted(y for _, y in block) == classes[a ^ diff]
        for edge in block:
            assert not used.intersection(edge)
            used.update(edge)
        pairs.append(block)
    assert len(used) == 2*m*n
    # Each coordinate in a nonsingleton group is uniform even on each color.
    for i in range(n):
        if groups[i % p].bit_count() > 1:
            assert all(2*sum(bit(z, i) for z in c) == m for c in classes)
    return pairs


def threshold_terms(x, y, gamma):
    """Sum individual nonnegative terms with a count cut at 3."""
    a, b = x.bit_count(), y.bit_count()
    high, other = a >= 3, b >= 3
    if high == other:
        return (x & ~y).bit_count() + (y & ~x).bit_count()
    if not high:
        a, b, x, y = b, a, y, x
    cut = 2 if gamma == 1 else (3 if high else 3-gamma)
    terms = (a-cut-gamma, cut-b, 2*(~x & y).bit_count())
    assert min(terms) >= 0
    return sum(terms)


def test_cuts():
    count = 0
    for gamma, x, y in product((1, 2), range(64), range(64)):
        if gamma == 2 and abs(x.bit_count()-3) < gamma:
            continue
        cross = (x.bit_count() >= 3) != (y.bit_count() >= 3)
        assert threshold_terms(x, y, gamma) == (x ^ y).bit_count()-gamma*cross
        count += 1
    # Remove the row margin. One bit suffices to change the decision.
    x, y = 0b111, 0b11
    assert x.bit_count() >= 3 > y.bit_count() and (x ^ y).bit_count()-2 < 0
    print(count, "cut cases and one adverse pair")


def test_rectangle(pairs):
    # Four prefix leaves with constant labels. Every common mask is allowed.
    n, N, t = 4, 16, 1
    addresses = range(N)
    assert len(pairs) == n and all(len(block) == 1 for block in pairs)
    edges = [block[0] for block in pairs]
    unmatched = sum(1 << z for z in addresses if all(z not in e for e in edges))
    masks = [sum(parity(a & z) << z for z in addresses) for a in range(1 << n)]
    leaves = [sum(1 << z for z in addresses if z % 4 == j) for j in range(4)]
    edits = [0] + [1 << z for z in addresses]

    def estimate(w):
        return sum((bit(w, u) ^ bit(w, v)) << i for i, (u, v) in enumerate(edges))

    assert estimate(masks[1]) == 1  # The tree z_0 with true mask zero.
    # This column is exactly a parity on each leaf, with a different suffix
    # mask in every leaf. A common mask disagrees in at least six places.
    base = sum(parity((z % 4) & (z >> 2)) << z for z in addresses)
    assert all((base ^ masks[j << 2]) & cell == 0 for j, cell in enumerate(leaves))
    cols = [base ^ a ^ f for a in masks for f in (0, 1)]
    assert len(set(cols)) == 32
    # Column prices depend only on the column and the correction index.
    cost = {}
    for y in cols:
        b = estimate(y)
        py = y ^ masks[b]
        for u in range(1 << n):
            weight = [(cell & (py ^ masks[u])).bit_count() for cell in leaves]
            optimum = [min(w, 4-w) for w in weight]
            root = sum(optimum)
            assert root >= 5 >= 2*t+1
            if y == base:
                assert root == 6
            cost[y, u] = (b, py, weight, optimum, root)

    seen = set()
    used = set()
    count = 0
    for labels, a, edit in product(range(16), range(1 << n), edits):
        tree = sum(cell for i, cell in enumerate(leaves) if bit(labels, i))
        x = tree ^ masks[a] ^ edit
        seen.add(x)
        ax = estimate(x)
        u = ax ^ a
        c = tree ^ masks[u]
        px = c ^ edit
        assert px == x ^ masks[ax] and u.bit_count() <= 3
        used.add(u)
        for y in cols:
            b, py, weights, opt, root = cost[y, u]
            # S, with one vote per direction and unit vote gap.
            raw = x ^ y
            H = raw.bit_count()
            D = (ax ^ b).bit_count()
            S = (unmatched & raw).bit_count()
            S += 2*sum(bit(raw, i)*bit(raw, j) for i, j in edges)
            assert S == H-D
            # Q, with a row type for the estimated mask and XOR terms.
            md = masks[ax] ^ masks[b]
            extra = (N//2)*D-md.bit_count()
            assert extra >= 0
            Q = extra + 2*(raw & md).bit_count()
            assert Q == H+(N//2)*D-(px ^ py).bit_count()
            # Normalized leaf slacks, root slack and edit repair terms.
            W = root-(2*t+1)
            for i, (w, optimum) in enumerate(zip(weights, opt)):
                slack = (4-w if bit(labels, i) else w)-optimum
                assert slack >= 0
                W += slack
            W += t-edit.bit_count()+2*(edit & ~(c ^ py)).bit_count()
            assert W == (px ^ py).bit_count()-(t+1)
            # Equation (3) in integers at the endpoint and near zero.
            U = 1+N//2
            for num, den in ((t+1, U), (1, 1 << 80)):
                constant = (t+1)*den-U*num
                assert constant >= 0
                assert U*(H*den-num) == ((N//2)*S+Q+W)*den+constant
            count += 1
    assert count == 139264
    print(len(seen), "distinct rows,", len(cols), "columns,", len(used),
          "corrections,", count, "description-column pairs at each shift")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are checked.")
    test_cuts()
    for size in (8, 12, 16):
        sampled_pairs(size)
    test_rectangle(sampled_pairs(4))
