"""Finite tests of the explicit equalities, edge types and polar incidences in joins.md."""
from itertools import combinations, permutations, product
from math import factorial


def words(m):
    return [frozenset(i for i, bit in enumerate(bits) if bit)
            for bits in product((0, 1), repeat=m)]


def prefix(order, k):
    return frozenset(order[:k])


def vector(order):
    p = [0] * len(order)
    for j, i in enumerate(order):
        p[i] = len(order)-1-2*j
    return tuple(p)


def scores(p, y):
    return tuple(sum(p[i] for i in a)+y[len(a)] for a in words(len(p)))


def dot(p, q):
    return sum(x*y for x, y in zip(p, q))


def losses(y):
    return sum(y[i]-3*y[i+1]+3*y[i+2]-y[i+3] != 0 for i in range(len(y)-3))


def height(m, k):
    return k*(m-k)


def layers(m):
    atoms = words(m)
    perms = list(permutations(range(m)))
    normals = [vector(pi) for pi in perms]
    pairs = set()
    varying = {}
    for pi, p in zip(perms, normals):
        y = [-height(m, k) for k in range(m+1)]
        val = scores(p, y)
        face = frozenset(a for a, v in zip(atoms, val) if v == 0)
        assert face == frozenset(prefix(pi, k) for k in range(m+1))
        assert losses(y) == 0 and sum(p) == 0
        for a, v in zip(atoms, val):
            assert v <= -2*len(a - prefix(pi, len(a)))
        for q in normals:
            assert dot(p, q) <= dot(p, p)
            assert (dot(p, q) == dot(p, p)) == (p == q)
        if p[0] > p[1]:
            varying[p] = val
        pairs.add(face)
    assert len(pairs) == factorial(m) == 2*len(varying)

    exposed = {}
    for item in [(a,) for a in atoms] + list(combinations(atoms, 2)):
        a, b = min(item, key=len), max(item, key=len)
        if len(item) == 2 and len(item[0]) == len(item[1]):
            a, b = item
        swap = not a <= b
        if swap and (len(a) != len(b) or len(a-b) != 1):
            i, j = next(iter(a-b)), next(iter(b-a))
            u, v = a ^ {i, j}, b ^ {i, j}
            assert {a, b}.isdisjoint({u, v}) and (len(a), len(b)) == (len(u), len(v))
            assert all((i in a)+(i in b) == (i in u)+(i in v) for i in range(m))
            continue
        pi = sorted(a & b)+sorted(a-b)+sorted(b-a)+sorted(set(range(m))-(a | b))
        p = vector(pi)
        if swap:
            k = len(a)
            pi[k-1], pi[k] = pi[k], pi[k-1]
            q = vector(pi)
            assert dot(p, p)*dot(q, q) > dot(p, q)**2
            z = tuple((x+y)//2 for x, y in zip(p, q))
            assert all(2*t == x+y for t, x, y in zip(z, p, q))
            for r in normals:
                assert dot(z, r) <= dot(z, z)
                assert (dot(z, r) == dot(z, z)) == (r in (p, q))
            p = z
        sizes = {len(s) for s in item}
        y = [-height(m, k)+(int(swap) if k in sizes else -1) for k in range(m+1)]
        val = scores(p, y)
        assert all(v <= 0 and (v == 0) == (u in item) for u, v in zip(atoms, val))
        assert losses(y) <= 4*len(sizes)
        exposed[frozenset(item)] = (val, 1+int(swap), losses(y))
    return exposed, varying


def rank_mod(rows, prime=101):
    """Full rank modulo a prime suffices to verify real independence."""
    basis = {}
    for row in rows:
        v = [x % prime for x in row]
        for i in range(len(v)):
            if v[i] == 0:
                continue
            if i not in basis:
                t = pow(v[i], -1, prime)
                basis[i] = [(x*t) % prime for x in v]
                break
            v = [(x-v[i]*y) % prime for x, y in zip(v, basis[i])]
    return len(basis)


def axes(m, r):
    """Check the deleted coordinates on explicit block and mass directions."""
    n = 3*(2*m+1)+r
    drop = {m-1, 3*m, 5*m+1, m}  # last bit in each block and the first size zero
    rows = []

    def add(data):
        row = [data.get(i, 0) for i in range(n)]
        assert sum(row[3*(2*m+1):]) + sum(sum(row[b+m:b+2*m+1])
                   for b in (0, 2*m+1, 4*m+2)) == 0
        for b in (0, 2*m+1, 4*m+2):
            assert sum(row[b:b+m]) == sum(k*row[b+m+k] for k in range(m+1))
        rows.append([x for i, x in enumerate(row) if i not in drop])

    for b in (0, 2*m+1, 4*m+2):
        for i in range(m-1):
            add({b+i: 1, b+m-1: -1})
        for j in range(m-2):
            add({b+m+j+h: c for h, c in enumerate((1, -3, 3, -1))})
        for k in (1, 2):
            add({b+m-1: k, b+m+k: 1, b+m: -1})
        if b:
            add({b+m: 1, m: -1})
    for j in range(r):
        add({3*(2*m+1)+j: 1, m: -1})
    assert len(rows) == n-4 == rank_mod(rows)


def joined(m, r, data):
    exposed, varying = data
    block = words(m)
    vertices = [(i, a) for i in range(3) for a in block] + [(3+i, None) for i in range(r)]
    edges = tests = 0
    for e in combinations(vertices, 2):
        ends = frozenset(e)
        if e[0][0] == e[1][0] and frozenset(a for _, a in e) not in exposed:
            continue
        edges += 1
        spare = next(i for i in range(3) if all(j != i for j, _ in e))
        anchor = {}
        xloss = yloss = 0
        for i in range(3):
            item = frozenset(a for j, a in e if j == i)
            if item:
                values, a, b = exposed[item]
                xloss += a
                yloss += b
            else:
                values = [0 if i == spare else -1]*len(block)
            anchor.update({(i, a): v for a, v in zip(block, values)})
        for v in vertices[3*len(block):]:
            anchor[v] = 0 if v in ends else -1
        assert all(t <= 0 and (t == 0) == (v in ends or v[0] == spare)
                   for v, t in anchor.items())
        assert any(t < 0 for t in anchor.values())
        assert xloss <= 2 and yloss <= 8 and xloss+1+yloss+8+r <= 24
        tied = set()
        for values in varying.values():
            # Twenty-nine times the anchor plus the spare score, optionally shifted by -1.
            for shift in (0, -1):
                near = {v: 29*t for v, t in anchor.items()}
                near.update({(spare, a): t+shift for a, t in zip(block, values)})
                assert all(t <= 0 for t in near.values())
                winners = frozenset(v for v, t in near.items() if t == 0)
                if shift:
                    assert winners == ends
                else:
                    assert ends <= winners and len(winners) == m+3
                    tied.add(winners)
                tests += 1
        assert len(tied) == factorial(m)//2
    return edges, tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for size in (4, 5, 6):
        data = layers(size)
        for padding in range(6):
            axes(size, padding)
        print("size, endpoint tests, orders up to reversal", size, len(data[0]), len(data[1]))
        if size == 4:
            for padding in (0, 2, 5):
                print("padding, edges, nearby prices", padding, *joined(size, padding, data))
