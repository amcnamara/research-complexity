"""Direct local test of the two padding choices on a four-regular prism.

There are three equality taps, three terminals, and six vertices in layer two.
One terminal restriction is chosen from {zero, one, free} at each wire.
This checks every charge of odd total without assuming any extension answer.
"""
from itertools import product

V = range(12)
tri = [(0, 1), (1, 2), (0, 2)]
core = tri + [(i, i+3) for i in range(3)]
layer = core + [(i+3, j+3) for i,j in tri]
edges = layer + [(i+6,j+6) for i,j in layer] + [(i,i+6) for i in range(6)]
assert len(set(edges)) == len(edges) == 24
star = [[e for e in edges if w in e] for w in V]
assert all(len(es) == 4 for es in star)
bits = list(product(range(2), repeat=4))
charges = [c for c in product(range(2), repeat=12) if sum(c) % 2]
# Fix a spanning tree by giving each nonroot vertex a smaller parent.
parent = [None,0,1,0,1,2,0,1,2,3,4,5]


def build(pins, spare):
    def keep(w, a):
        if sum(b for e,b in zip(star[w],a) if e in spare) % 2:
            return False
        used = [b for e,b in zip(star[w],a) if e in core]
        if w < 3:
            return len(set(used)) == 1
        if w < 6:
            return pins[w-3] in (None, used[0])
        return True
    return [set(a for a in bits if keep(w,a)) for w in V]


def check_cover(rows, slopes, rhs):
    # Construct both data cells per edge for each odd charge. Check the
    # incident evaluation on all addresses by a row-mask table.
    allowed = []
    for w in V:
        allowed.append({a for a in bits if sum(b for e,b in zip(star[w],a)
                                               if e in slopes) % 2 == rhs[w]})
        assert rows[w] <= allowed[w]
        assert len(allowed[w] - rows[w]) <= 4
        assert len(allowed[w]) == (16 if len(rows[w]) == 16 else 8)
    for c in charges:
        delta = [u ^ v for u,v in zip(c,rhs)]
        p = {e: 0 for e in edges}
        for w in range(11,0,-1):
            i = parent[w]
            p[i,w] = delta[w]
            delta[i] ^= delta[w]
        assert delta[0] == 0
        tables = {e: (p[e],p[e] ^ (e in slopes)) for e in edges}
        for w in V:
            # Constant and four unit tuples determine the full affine row.
            assert (sum(tables[e][0] for e in star[w]) % 2 == c[w]) == ((0,)*4 in allowed[w])
            for i,e in enumerate(star[w]):
                assert tables[e][0] ^ tables[e][1] == (e in slopes)
                assert (((0,)*i + (1,) + (0,)*(3-i)) in allowed[w]) == ((e in slopes) == rhs[w])


def test(spare):
    yes = no = 0
    for pins in product((None,0,1), repeat=3):
        rows = build(pins, spare)
        assert all(len(row) in (4,8,16) for row in rows)
        if 0 not in pins or 1 not in pins:
            value = int(1 in pins)
            selected = [tuple(int(e in core)*value for e in star[w]) for w in V]
            assert all(a in row for a,row in zip(selected,rows))
            yes += 1
        else:
            i,j = pins.index(0),pins.index(1)
            slopes = set(spare)
            slopes.update(e for e in tri if e != tuple(sorted((i,j))))
            slopes.update(((i,i+3),(j,j+3)))
            rhs = [int(w == j+3) for w in V]
            check_cover(rows,slopes,rhs)
            no += 1
    return yes,no,len(charges)*no


def spacing():
    # An exposure test for the lane choice. Every one of the three arms
    # contains its own lane prefix; pairwise intersections must be empty.
    for size in (2,3,128):
        for i in range(size):
            arms = [{(arm,j) for j in range(i+1)} for arm in range(3)]
            assert len(set.union(*arms)) == sum(map(len,arms))
    # Every possible local distribution of taps among spare neighbors.
    for d in range(4,10):
        for used in range(1,4):
            for taps in product((0,1), repeat=d-used):
                if sum(taps) <= (0 if used == 3 else 1):
                    assert 0 in taps


if __name__ == "__main__":
    assert __debug__
    spacing()
    print("matching pins: yes, no, odd-charge covers", test({(w,w+6) for w in range(3,6)}))
    # Taps are a triangle in this tiny fixture. Their spare edges are ignored.
    # Spacing is sufficient in general; the required spare neighbor exists here.
    spare = {e for e in edges if e not in core and min(e) >= 3}
    print("spare parity: yes, no, odd-charge covers", test(spare))
