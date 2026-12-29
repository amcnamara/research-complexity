"""Check the exposed gate in the signed-call example and a common dense pair."""
from itertools import product
from random import Random


def exposed(n, gap):
    a, b = n // 2, n // 2 + gap
    mid = a + (gap + 1) // 2
    cube = range(1 << n)
    lows = [x for x in cube if x.bit_count() == a]
    highs = [y for y in cube if y.bit_count() == b]
    full = (1 << n) - 1

    def F(x, z):
        return z.bit_count() >= mid or (x & z) == x

    def G(y, z):
        return z.bit_count() >= mid and bool(z & ~y)

    def guard(p, r, value):
        return bool(p & r) or ((p | r) == full and value)

    # On every inexact rail setting both replies forget the target.
    for p, r in product(cube, repeat=2):
        if p ^ r == full:
            continue
        assert guard(p, r, False) == guard(p, r, True)
        assert guard(full ^ r, full ^ p, False) == guard(full ^ r, full ^ p, True)
    pairs = [(x, y) for x in lows for y in highs if x & y == x]
    for x, y in pairs:
        # The tap at the internal f(p) gate immediately gives the drop.
        assert F(x, x) and not G(y, y)
        # But the guarded output itself cannot drop on these ordered rails.
        assert guard(x, 0, F(x, x)) <= guard(y, 0, G(y, y))
    print("rails", n, "gap", gap, "inexact", 4**n-2**n, "exposed drops", len(pairs))


def dense_cycle(n=32, tree=5, width=3):
    """Binary labels on an n-cycle. Edge i joins i to i+1."""
    rng = Random(20261229)
    universe = list(range(4*n))

    def coherent(z):
        return {4*i + 2*z[i-1] + z[i] for i in range(n)}

    def allowed(port):
        u, pair = divmod(port, 4)
        left = int(0 < u < tree) * (pair // 2)
        right = int(u < tree-1) * (pair % 2)
        return (left ^ right) == (u == 0)

    # The tree edges read the label bit. Other tables are constant zero.
    column = {p for p in universe if allowed(p)}
    base = {p for p in column if p < 4*tree or p % 4 == 0}
    assert len(column) == 4*n - 2*tree
    # Every repair uses only one additional permission at its indicated socket.
    repairs = []
    for w in range(tree):
        row = coherent([int(i < w) for i in range(n)])
        extra = row - base
        assert len(extra) == 1 and next(iter(extra))//4 == w
        repairs.append(row)
    # All proper subsets of the tree sockets can be left unchanged.
    for bits in range((1 << tree)-1):
        touched = {i for i in range(tree) if bits >> i & 1}
        assert any(all(p//4 not in touched for p in row-base) for row in repairs)
    # A local exhaustive parity check on the tree rules out even an odd
    # selection of permitted entries with cancelling internal marginals.
    sums = {0}
    for u in range(tree):
        local = {p for p in column if p//4 == u}
        vectors = set()
        for subset in range(16):
            if subset.bit_count() % 2 == 0:
                continue
            chosen = {4*u+i for i in range(4) if subset >> i & 1}
            if not chosen <= local:
                continue
            value = 0
            for port in chosen:
                if u:
                    value ^= ((port // 2) % 2) << (u-1)
                if u < tree-1:
                    value ^= (port % 2) << u
            vectors.add(value)
        sums = {a ^ b for a in sums for b in vectors}
    assert 0 not in sums

    # Fix pools before the input pair. These are arbitrary sets, not protocols.
    pools = [{(i+j) % (4*n) for j in range(2*n)} for i in universe]
    pools += [set(rng.sample(universe, 2*n)) for _ in range(1024)]
    row = coherent([rng.randrange(2) for _ in range(n)])
    marks = {p for p in universe if p >= 4*tree and p not in row
             and rng.randrange(4) == 0}
    x = row | set(rng.sample(sorted(set(universe)-row-marks), 2*n-len(row)))
    y = base | marks
    y.update(rng.sample(sorted(column-y), 2*n+width-len(y)))
    assert len(x) == 2*n and len(y) == 2*n+width
    assert row <= x and base <= y <= column and marks <= y-x
    assert all(len(rep-y) == 1 for rep in repairs)
    assert min(len(marks & r) for r in pools) > 0
    print("cycle", n, "weights", len(x), len(y), "pools", len(pools),
          "least marked", min(len(marks & r) for r in pools),
          "least reverse", min(len((y-x) & r) for r in pools))


if __name__ == "__main__":
    for n, d in [(4, 1), (8, 2), (10, 2)]:
        exposed(n, d)
    dense_cycle()
