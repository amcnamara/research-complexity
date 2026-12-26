"""Finite controls for order.md. Python 3.10+, no package dependencies."""

from itertools import combinations, product
from math import comb


def account(path):
    """One physical position. Ignore bridge changes in the memory."""
    t = rises = debit = last = 0
    for a, b in path:
        assert last <= a and t <= a
        rises += b > a
        debit += t * (a - b)
        assert t * (a - b) >= 0
        if a != b:
            t = b
        last = b
        assert t <= last and rises == t + debit
    return rises, t, debit


def paths():
    count = 0
    for k in range(1, 8):
        for path in product(((0, 0), (0, 1), (1, 0), (1, 1)), repeat=k):
            if all(x[1] <= y[0] for x, y in zip(path, path[1:])):
                account(path)
                count += 1
    return count


def graph(v):
    edge = list(combinations(range(v), 2))
    b = (v+1)//2
    q, r = len(edge), comb(b, 2)
    yes = {frozenset(t for t, e in enumerate(edge) if set(e) <= set(c))
           for c in combinations(range(v), b)}
    no = {frozenset(g) for g in combinations(range(q), r)} - yes
    for j in range(q):
        for law in (yes, no):
            assert q * sum(j in g for g in law) == len(law)*r
        for h in range(q):
            if h != j:
                assert any(j in y and h not in y and
                           (y - {j} | {h}) in no for y in yes)
    return len(yes), len(no), q*(q-1)


def lane(x):
    return int(all(x[:4]) or all(x[4:]))


def reuse():
    """F = g(s,x') or h g(s,y') or h' g(t,y')."""
    def host(u):
        s, t, h, alt, *tails = u
        x, y = tuple(tails[:7]), tuple(tails[7:])
        return lane((s,)+x) or h*lane((s,)+y) or alt*lane((t,)+y)

    def first(x):
        return (x[0], 0, 0, 0)+x[1:]+(0,)*7

    def second(z, y):
        if z[0]:
            return (1, y[0], 0, 1)+z[1:]+y[1:]
        return (y[0], 0, 1, 0)+z[1:]+y[1:]

    yes = [(1,)*4+(0,)*4, (0,)*4+(1,)*4]
    no = [(1, 0)*4, (0, 1)*4]
    for x in product(range(2), repeat=8):
        assert lane(x) == host(first(x))
        for z in no:
            assert lane(x) == host(second(z, x))
    reused = 0
    for u, z, v, w in product(yes, no, yes, no):
        a, b, c, d = first(u), first(z), second(z, v), second(z, w)
        reused += z[0] == 0
        for ij in zip(a, b, c, d):
            assert account((ij[:2], ij[2:]))[2] == 0
    return reused


def parity(k):
    """Raw pair (u,1-u) inside each label. Flip the chosen wire using other pairs."""
    totals = [0, 0, 0]
    n = 0
    for bits in product(range(2), repeat=2*k):
        y, z = bits[:k], bits[k:]
        path = []
        for i in range(k):
            switch = (sum(z[:i])+sum(y[i+1:])) % 2
            path.append((y[i] ^ switch, z[i] ^ switch))
        assert all(x[1] == u[0] for x, u in zip(path, path[1:]))
        for j, a in enumerate(account(path)):
            totals[j] += a
        n += 1
    assert 4*totals[0] == k*n and totals[2] > 0
    return n, totals


def bad_selection():
    # On this balanced label law any fixed projection has zero gap.
    yes = ((1, 1, 0, 0), (0, 0, 1, 1))
    no = ((1, 0, 1, 0), (0, 1, 0, 1))
    for t in range(4):
        assert sum(y[t] for y in yes) == sum(z[t] for z in no)
    assert all(max(a-b for a, b in zip(y, z)) == 1 for y, z in product(yes, no))
    assert sum(z[0] > y[0] for y, z in product(yes, no)) == 1


if __name__ == "__main__":
    print("ordered paths", paths())
    for v in (6, 7):
        print("graph", v, "yes, no, swaps", graph(v))
    print("adaptive overlaps among 16 paths", reuse())
    print("hidden paths, sums of rises, final marks, debits", parity(6))
    bad_selection()
