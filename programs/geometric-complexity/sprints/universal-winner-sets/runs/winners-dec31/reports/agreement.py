"""Exact checks for disjoint prices, word choices, and the two readings."""
from itertools import product

rows = probes = witnesses = changes = 0
for d in range(2, 6):
    n = 1 << d
    full = n-1
    for q in range(1, d+1):
        blocks = [(full & (((1<<q)-1) << j)) for j in range(0, d, q)]
        for a in range(1, n):
            r = a.bit_count()
            for x in range(n):
                t = (a & x).bit_count()
                if not t and x:
                    probes += 1
                for c in range(n):
                    p = (x & c) & -(x & c)
                    hit = (x & c).bit_count() == 1
                    lost = (a & ~c).bit_count()
                    extra = (c & ~a).bit_count()
                    base = (d+1-r)*lost+r*extra
                    idle = (d+1-r)*lost+(r-1)*extra
                    assert base == idle+extra and idle >= 0
                    old = int(not p)+lost-int(not p)*t
                    old += (t-1)*(t-int(bool(a & p)))
                    old += r*extra - t*int(bool(p & ~a))+(d-r)*lost
                    slot = 0
                    by_a, by_x = {}, {}
                    for j, D in enumerate(blocks):
                        S, T = a & D, x & D
                        P = int(bool(p & D & ~S))
                        Q = int(not (S & T) and bool(p & D))
                        bottom = (c & D & ~S).bit_count()
                        top = bottom-Q
                        assert top >= 0
                        slot += P+Q+top
                        if hit and not t:
                            R = top-bottom
                            assert P+R == Q+R == 0
                            by_a[j,S] = P
                            by_x[j,T] = Q
                            changes += int(R < 0)
                    assert old+slot+idle == (1-t)**2+2*base
                    rows += 1
                    if hit and not t:
                        assert sum(by_a.values()) == sum(by_x.values()) == 1
                        witnesses += 1
assert changes == witnesses

# Check every potential mixed block, including the inactive pattern slots.
mixed = 0
for q in range(1, 6):
    for a, x in product(range(1 << q), repeat=2):
        if a & x:
            continue
        for j in range(q):
            if not x >> j & 1:
                continue
            for u in range(1 << q):
                assert int(u == x and not a & u) - int(x == u) == 0
                assert int(u == a and not u >> j & 1) - int(a == u) == 0
                mixed += 2

# Cubed Holder inequality at one coordinate, then all pairs of events for d<=3.
for x, y in product(range(41), repeat=2):
    assert 4*(2*x**3+y**3)**2-3*((x*x+y*y)**3+4*x**6)==(x-y)**4*(x*x+4*x*y+y*y)
events = 0
for d in range(1, 4):
    subsets = range(1 << d)
    families = [[a for a in subsets if F >> a & 1] for F in range(1 << (1 << d))]
    counts = [sum(1 << (d-a.bit_count()) for a in U) for U in families]
    for U, p in zip(families, counts):
        for V, q in zip(families, counts):
            good = sum(not (a & x) for a in U for x in V)
            assert (3**d)*good**3 <= (p*q)**2
            events += 1
print("full rows, probes, contacts, cancellations, mixed slots, event pairs",
      rows, probes, witnesses, changes, mixed, events)
