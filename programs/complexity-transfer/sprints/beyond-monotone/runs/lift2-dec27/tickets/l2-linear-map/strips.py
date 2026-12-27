"""Bit-parallel gate replay on strips and direct checks of their two closures."""
from itertools import product
from random import Random

pairs = list(product(range(4), repeat=2))
rng = Random(270122)
cases = 256


class Gates:
    def __init__(self):
        self.count = 0

    def both(self, a, b):
        self.count += 1
        return a & b

    def any(self, values):
        result = values[0]
        for x in values[1:]:
            self.count += 1
            result |= x
        return result

    def join(self, a, b):
        return [[self.any([self.both(a[x][k], b[k][y]) for k in range(4)])
                 for y in range(4)] for x in range(4)]

    def cell(self, rows):
        # Rail position bits are left, right, rung, request, in that order.
        # Entries are bitsets of cases. Only both and any build circuit gates.
        start = self.count
        col = {}
        for i, req in pairs:
            def entry(x, y):
                def port(j, rung):
                    return ((x >> j & 1) + 2*(y >> j & 1) + 4*rung + 8*(req >> j & 1))
                return self.any([self.both(rows[i][port(0,a)], rows[i+4][port(1,a)])
                                 for a in range(2)])
            col[i, req] = [[entry(x, y) for y in range(4)] for x in range(4)]
        halves = {(i,a,b): self.join(col[i,a], col[i+1,b]) for i in (0, 2) for a, b in pairs}
        values = {(x,y): [] for x,y in pairs}
        for r in product(range(4), repeat=4):
            z = self.join(halves[0,r[0],r[1]], halves[2,r[2],r[3]])
            top, bottom = [sum((x >> lane & 1) << i for i,x in enumerate(r))
                           for lane in (0,1)]
            ok = self.both(rows[8][top],rows[9][bottom])
            for x, y in pairs:
                values[x,y].append(self.both(ok,z[x][y]))
        result = [[self.any(values[x,y]) for y in range(4)] for x in range(4)]
        assert self.count-start == 41456
        return result


def graph(b):
    # Edge indices below four are the open legs. Others have two endpoints.
    rows = []
    for i in range(b):
        l = 4+20*i
        for j in (0,1):
            for k in range(4):
                a = 2*k+j
                left = j if not i and not k else l-20+6+j if not k else l-2+a
                right = 2+j if i==b-1 and k==3 else l+a
                rows.append([left, right, l+8+k, l+12+4*j+k])
        for j in (0,1):
            rows.append(list(range(l+12+4*j,l+16+4*j)))
    # The final right pair used the two open indices instead of two internal
    # ones. Close the resulting gap before sampling edge bits.
    gap = 4+20*(b-1)+6
    rows = [[e-2 if e>gap+1 else e for e in star] for star in rows]
    assert sorted(sum(rows,[])) == sorted(list(range(4))+list(range(4,2+20*b))*2)
    return rows


def trial(b):
    rows = graph(b)
    gates = Gates()
    inputs = [[0]*16 for _ in rows]
    should, masks = [], []
    for case in range(cases):
        # Positive points with arbitrary additions, or a subset of a Bob list.
        # Put a charge on the first cell. Summed demands give the boundary sign.
        bits = rng.getrandbits(2+20*b)
        offset = rng.getrandbits(2+20*b)
        slope = rng.getrandbits(2+20*b)
        if case%2:
            masks.append((case,slope&15,1 ^ ((offset&15).bit_count() & 1)))
        else:
            should.append((case,bits&15))
        for v, star in enumerate(rows):
            pt = sum(((bits >> k) & 1) << j for j,k in enumerate(star))
            for z in range(16):
                if case%2:
                    eq = sum((offset >> k & 1) ^ ((slope >> k & 1)*(z >> j & 1))
                             for j,k in enumerate(star)) % 2
                    keep = (eq == (v==0)) and rng.randrange(10) != 0
                else:
                    keep = z==pt or rng.randrange(12)==0
                inputs[v][z] |= int(keep)<<case
    transfer = gates.cell(inputs[:10])
    for i in range(1,b):
        transfer = gates.join(transfer, gates.cell(inputs[10*i:10*i+10]))
    assert gates.count == 41568*b-112
    for i, z in should:
        assert transfer[z&3][z>>2] >> i & 1
    for i, m, sign in masks:
        for x,y in pairs:
            if transfer[x][y] >> i & 1:
                assert ((x+4*y)&m).bit_count()%2 == sign
    # Four paths start at top requester 8 and use disjoint internal vertices.
    paths = [[0], [1,5,4], [2,6,7], [3]]
    for i in range(1,b):
        paths[2] += list(range(10*i+4,10*i+8))
        paths[3] += list(range(10*i,10*i+4))
    assert len(set(sum(paths,[])))==sum(map(len,paths)) and 8 not in sum(paths,[])
    for endpoint, path in zip([0,1,3,2],paths,strict=True):
        assert endpoint in rows[path[-1]]
        for v,w in zip([8]+path,path):
            assert len(set(rows[v]) & set(rows[w]))==1
    print("cells", b, "cases", cases, "gates", gates.count, "paths", list(map(len,paths)))


if __name__ == "__main__":
    for length in (1,2,5):
        trial(length)
