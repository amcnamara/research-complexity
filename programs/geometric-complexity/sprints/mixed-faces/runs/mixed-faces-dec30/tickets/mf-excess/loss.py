"""Exact integer capacity and fractional-cycle checks for loss.md."""
from itertools import product, combinations

def line():
    count = equal = 0
    for h,u,v in product(range(2, 13), range(1, 30), range(1, 30)):
        base = 1 << (u+v)
        scale = 4**h
        # Linear on both sides of 1/base. Endpoints and midpoint controls.
        for x in (0, 1, 2, 3, base, 2*base):
            # z=x/(2*base)
            lhs = u*v*min(x, 2)*scale
            rhs = h*(h-1)*x*scale + 2*base*h
            assert lhs <= rhs
            if lhs == rhs:
                assert x == 2
                assert sorted((u,v)) in ([h,h], [h,h+1])
                equal += 1
            count += 1
    return count, equal

def fractional():
    # k=2 and r=2. The alleged mixed subcube uses the first bit of
    # each original block on the two sides. Choose the base edge at (0,0).
    selected = {0, 2}
    choices = [c for c in combinations(range(4), 2) if 0 in c]
    count = compatible = 0
    for code in product((0,1), repeat=4):
        left = dict(zip((0,2), code[:2]))
        right = dict(zip((0,2), code[2:]))
        cells = {}
        for a,b in product(range(4), repeat=2):
            cells[a,b] = {(left[a] ^ s if a in selected else 0,
                           right[b] ^ s ^ int(a == b == 2) if b in selected else 0)
                          for s in (0,1)}
        assert (left[0], right[0]) in cells[0,0]
        assert (left[2], right[2]) not in cells[2,2]
        # Test all candidate private slots using the base edge.
        for i, X, Y, bits in product(range(2), choices, choices, product(range(2), repeat=4)):
            x = dict(zip(X, bits[:2]))
            y = dict(zip(Y, bits[2:]))
            if (x[0]^y[0]) != (left[0]^right[0]):
                continue
            if i == 0 and x[0] != left[0]:
                continue
            count += 1
            ok = all((x[a]^s,y[b]^s) in cells[a,b]
                     for a,b in product(X,Y) for s in (range(2) if i else (0,)))
            if not ok:
                continue
            compatible += 1
            # The only surviving candidates must collide with the original
            # subcube at the same label. They cannot occur in its partition.
            assert i == 0
            assert all(x[a] == left[a] for a in set(X)&selected)
            assert all(y[b] == right[b] for b in set(Y)&selected)
            assert set(X) != selected or set(Y) != selected
    return count, compatible

if __name__ == "__main__":
    print("capacity tests and equalities", line())
    print("cycle candidates and forced collisions", fractional())
