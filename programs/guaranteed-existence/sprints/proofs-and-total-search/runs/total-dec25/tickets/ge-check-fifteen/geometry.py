"""Enumerate mixed differences up to side four modulo row and column
relabeling. Compare a direct Boolean transform with (17) using a regular
triangulation and exact support dimensions. All arithmetic is integral.
"""

from itertools import combinations, permutations


def subsets(mask):
    t = mask
    while t:
        yield t
        t = (t-1) & mask
    yield 0


def bits(mask):
    while mask:
        t = mask & -mask
        yield t
        mask -= t


class Square:
    def __init__(self, n):
        self.n = n
        self.endpoints = {1 << (n*i+j): (i, n+j) for i in range(n) for j in range(n)}
        self.full = (1 << (n*n))-1
        self.rows = [sum(1 << (n*i+j) for j in range(n)) for i in range(n)]
        pm = [sum(1 << (n*i+j) for i, j in enumerate(cols))
              for cols in permutations(range(n))]
        self.has = []
        self.sign = []
        self.rank = []
        for m in range(self.full+1):
            union = 0
            for p in pm:
                if p & m == p:
                    union |= p
            self.has.append(int(bool(union)))
            r = self.forest_rank(m)
            self.rank.append(r)
            self.sign.append((-1)**(m.bit_count()-r) if union and union == m else 0)

    def forest_rank(self, m):
        labels = list(range(2*self.n))
        r = 0
        for b in bits(m):
            u, v = self.endpoints[b]
            i, j = labels[u], labels[v]
            if i != j:
                labels = [i if x == j else x for x in labels]
                r += 1
        return r

    def representatives(self):
        # Close positive sets under adjacent row and column swaps.
        seen = set()
        n = self.n
        swaps = []
        for row in range(n-1):
            swaps.append((self.rows[row], n))
            swaps.append((sum(1 << (i*n+row) for i in range(n)), 1))
        for m in range(self.full+1):
            if m in seen:
                continue
            orbit = [m]
            seen.add(m)
            for a in orbit:
                for select, step in swaps:
                    flip = (a ^ (a >> step)) & select
                    t = a ^ flip ^ (flip << step)
                    if t not in seen:
                        orbit.append(t)
                        seen.add(t)
            yield m, len(orbit)

    def lower(self, tree, rest):
        # The height of edge b is b itself, a distinct power of two.
        # On each tree solve u_row + u_col = height. Test the other edges.
        adj = [[] for _ in range(2*self.n)]
        for b in tree:
            i, j = self.endpoints[b]
            adj[i].append((j, b))
            adj[j].append((i, b))
        value = {}
        for i in range(len(adj)):
            if i not in value:
                value[i] = 0
                todo = [i]
                for u in todo:
                    for v, b in adj[u]:
                        if v not in value:
                            value[v] = b-value[u]
                            todo.append(v)
                        else:
                            assert value[v]+value[u] == b
        for b in bits(rest):
            i, j = self.endpoints[b]
            assert value[i]+value[j] != b
            if value[i]+value[j] > b:
                return False
        return True

    def triangulate(self, p):
        r = self.rank[p]
        maximal = []
        for tree in combinations(bits(p), r):
            mask = sum(tree)
            if self.rank[mask] == r and self.lower(tree, p ^ mask):
                maximal.append(mask)
        assert maximal
        faces = {f for s in maximal for f in subsets(s)}
        assert all(b in faces for b in bits(p))
        assert len(maximal) <= 2**max(r-1, 0)
        assert len(faces) <= 16**self.n
        return maximal, faces

    def differences(self, p):
        optional = self.full ^ p
        v = {n: (-1)**n.bit_count()*self.has[p | n] for n in subsets(optional)}
        for e in bits(optional):
            for s in subsets(optional ^ e):
                v[s | e] += v[s]
        return v

    def atoms(self):
        v = self.has.copy()
        for e in bits(self.full):
            for s in subsets(self.full ^ e):
                v[s] -= v[s | e]
        return v

    def ordered(self, a):
        rows = [(a & r) >> (self.n*i) for i, r in enumerate(self.rows)]
        return all((x & y) in (x, y) for x, y in combinations(rows, 2))

    def winner(self, a):
        return any(a & r == r for r in self.rows)


def audit(n):
    sq = Square(n)
    atoms = sq.atoms()
    assert sum(atoms) == 0
    assert sum(w for a, w in enumerate(atoms) if sq.winner(a)) == (-1)**(n+1)
    assert all(not w or sq.ordered(a) for a, w in enumerate(atoms))
    orbits = tested = labelled = 0
    peak = mixed = row = 0
    example = None
    max_top = max_faces = 0
    for p, mult in sq.representatives():
        top, faces = sq.triangulate(p)
        max_top = max(len(top), max_top)
        max_faces = max(len(faces), max_faces)
        orbits += 1
        for z, d in sq.differences(p).items():
            tested += 1
            labelled += mult
            geometric = sum(sq.sign[z | f] for f in faces)*(-1)**z.bit_count()
            assert geometric == d
            assert not d or sq.has[p | z]
            if z == sq.full ^ p:
                assert d == atoms[p]
            peak = max(peak, abs(d))
            if p and z and (p | z) != sq.full and abs(d) > mixed:
                mixed, example = abs(d), (p, z, d)
            if sq.winner(p):
                row = max(row, abs(d))
                if d:
                    assert (p | z).bit_count() >= 2*n-1
    assert labelled == 3**(n*n)
    print("m", n, "P orbits", orbits, "pairs", tested, "labelled", labelled,
          "maximal simplices", max_top, "cone parts", max_faces,
          "peaks all/mixed/row", peak, mixed, row, "mixed example", example)


if __name__ == "__main__":
    for size in range(1, 5):
        audit(size)
