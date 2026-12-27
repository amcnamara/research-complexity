"""Test both edge sets of the rounded WIDTH grid at actual port level."""

class Components:
    def __init__(self, n):
        self.par = list(range(n))

    def root(self, u):
        while self.par[u] != u:
            self.par[u] = self.par[self.par[u]]
            u = self.par[u]
        return u

    def join(self, u, v):
        self.par[self.root(u)] = self.root(v)

def test(d, q):
    m = q // d
    r = lambda a: a*q // m
    lines = {r(a) for a in range(m)}
    node = lambda x,y,j: 8*((x % q)*q + (y % q)) + j % 8
    n = 8*q*q
    keep, free = Components(n), Components(n)
    retained = set()
    def record(u,v,inside):
        if inside:
            keep.join(u,v)
            retained.add((min(u,v), max(u,v)))
        else:
            free.join(u,v)
    for x in range(q):
        for y in range(q):
            row, col = y in lines, x in lines
            for j in range(8):
                spare = (col and not row and j == 4) or (row and not col and j == 6)
                record(node(x,y,j),node(x,y,j+1),(col or row) and not spare)
            for a in range(2):
                record(node(x,y,a),node(x+2*y+a,y,a+4),row)
                record(node(x,y,2+a),node(x,y+2*x+a,6+a),col)
    k = keep.root(node(0,0,0))
    f = free.root(node(1,1,0))
    for x in range(q):
        for y in range(q):
            for j in range(8):
                v = node(x,y,j)
                if x in lines or y in lines:
                    assert keep.root(v) == k
                else:
                    assert keep.root(v) == v and free.root(v) == f

    # Every coarse shear has a retained walk of the indicated length.
    max_steps = 0
    for a in range(m):
        for b in range(m):
            assert r(a+1)-r(a) in (d,d+1)
            for e in (0,1):
                z = r(a+2*b+e)-r(a)-2*r(b)
                assert 0 <= z <= d+3
                max_steps = max(max_steps, z)
            for u, off in [(1,0),(d-1,1)]:
                target = r(a)+u+2*(r(b)+3)
                assert r(a+2*b+off) < target < r(a+2*b+off+1)
    print('d q m free-vertices kept-edges max-offset', d,q,m,8*(q-m)**2,
          len(retained),max_steps)

if __name__ == '__main__':
    for d,q in [(9,81),(9,82),(9,89),(9,90),(9,99),(10,100),
                (10,103),(11,121),(11,127)]:
        test(d,q)
