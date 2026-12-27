"""Integer bounds and adverse examples for simultaneous substitutions."""

from itertools import combinations, product
from math import isqrt
from collections import Counter


def sizes():
    cases = 0
    # Use mu = 1/d0, n a multiple of d0, so the roots are integral.
    for d0, ell, r in product((9, 16), (1024, 2048), (32, 64, 128)):
        d = 4*d0
        n = d0*ell
        b = 1 << (n-1)
        z = ell << ell
        q = 1 << ((z.bit_length()-1)//2-8)
        w = q**2//r**8
        v = r**3*w
        h = q*(w//(r**3*q))
        post = b*w//r**12
        m = (32*z+h-1)//h
        assert r <= n and b % q == 0 and 0 < h <= w <= z
        assert v <= 2*r**6*h and v*r**5 <= q**2
        assert 7*v//8 - d*(v//q)**2//2 >= 3*v//4
        fresh = h - d*(h//q)**2 - 3*d*r*(h//q)*(v//q)
        assert 4*fresh >= 3*h
        assert 2*r*w + 256*n*(1+v//q) <= v//16
        assert r*h*w + 2*r*r*b*h <= b*w//8
        assert b >= 2*m*(h+r*v) and 32*z <= m*h <= 33*z
        assert post >= b*z//((1 << 20)*r**20) > b
        period = q*(q//(64*d))
        assert b//(2*period) > (32*z+period-1)//period
        for k in (1, 32):
            width, mult = q**2//(1 << k), 1 << (k+25)
            slab = mult*q**2
            assert slab > 33*z and b % slab == slab % width == 0
            assert b + (b//width-b//slab)*(width-1) < 2*b
        cases += 1
    print("scale cases", cases)


def trade():
    cases = 0
    for d0, ell, c in ((9, 640, 64), (16, 640, 128)):
        n = ell*d0
        d = 4*d0
        b = 1 << (n-1)
        z = ell << ell
        q = 1 << ((z.bit_length()-1)//2-8)
        for t in (c**13, (4*c)**13, isqrt(q*q//n)):
            h = q*(q//t)
            fresh = h - d*(h//q)**2
            header = n*n*b//h
            lost = (n+1)*h
            conflict = 1
            used = 0
            for i in range(1, n+1):
                j = c*i
                if j**13 > t:
                    break
                used += 1
                w = q*q//j**8
                v = j**3*w
                read, post = b*t//j**12, b*h//j**10
                assert h <= v and v*j**5 <= 2*t*h
                assert read >= b and post >= read
                assert 2*i*w + 256*n*(1+v//q) <= v//16
                assert 7*v//8-d*(v//q)**2//2 >= 3*v//4
                assert 2*read*h*j**4 <= 4*b*w
                assert v*n*read*j**9 <= 2*b*h*w
                assert v*i*post*j**6 <= b*h*w
                lost += 2*read*h//w + 1 + 256*(z+q*(3+read//w+b//v))
                header += v*(n*(2+read//w)+i*(2+post//w))//h + 1
                fresh -= 3*d*(h//q)*(v//q)
                conflict += v//h
            m = (32*z+h-1)//h
            assert used in (1, 4, n)
            assert lost + 16*256*header < b//2 and 4*fresh >= 3*h
            assert b >= 2*h*conflict*m and 32*z <= m*h <= 33*z
            cases += 1
    print("tradeoff cases", cases)


def spans():
    cases = 0
    for walk in product((-1, 0, 1), repeat=6):
        path = [0]
        for step in walk:
            path.append(path[-1]+step)
        for lo, hi in combinations(range(1, len(walk)), 2):
            periods = [set(path[:lo+1]), set(path[lo:hi+1]), set(path[hi:])]
            hits = Counter(x for p in periods for x in p)
            overlap = sum(b for b in hits.values() if b >= 2)
            assert overlap <= 2*(sum(map(abs, walk))+len(periods)-len(hits))
            for w in range(1, 5):
                for offset in range(w):
                    tiles = [{(x-offset)//w for x in p} for p in periods]
                    many = Counter(t for part in tiles for t in part)
                    for p, part in zip(periods, tiles):
                        charged = w*sum(many[t] > 1 for t in part)
                        assert charged <= sum(hits[x] > 1 for x in p)+4*w
                    cases += 1
    print("walks with cuts and shifts", cases)


def times(a, b):
    # GF(4), polynomial X^2+X+1.
    return (a if b & 1 else 0) ^ (((a << 1) ^ (7 if a & 2 else 0)) if b & 2 else 0)


def fold():
    q, mult = 4, 2
    slab = q*q*mult
    checks = 0
    for order in (False, True):
        data = []
        for position in range(2*slab):
            high, x = divmod(position, q)
            a, b = divmod(high, q)
            if order:
                a, b = b, a
            data.append((x, a ^ times(b, x)))
        for start in (0, slab):
            assert min(Counter(data[start:start+slab]).values()) >= mult
        for w in (2, 4, 8):
            cell = [(p//slab, p % w) for p in range(2*slab)]
            for a in range(2*slab):
                for b in range(a+1, min(a+slab, 2*slab)+1):
                    inside = set(data[a:b])
                    touched = set(cell[a:b])
                    fixed = {coord for j, coord in enumerate(data)
                             if cell[j] in touched and not a <= j < b}
                    assert mult*len(inside-fixed) <= b-a + 2*w*mult
                    checks += 1
    print("folded intervals", checks)


def contextual():
    # The vector-sum label and the single-change norm labels.
    alphabet = tuple(product((0, 1), repeat=3))
    same_sum = compatible = 0
    groups = {}
    for row in product(alphabet, repeat=3):
        groups.setdefault(tuple(map(sum, zip(*row))), []).append(row)
    for total, rows in groups.items():
        norm = sum(x*x for x in total)
        for u, v in product(rows, repeat=2):
            same_sum += 1
            if all(sum((s-a+b)**2 for s, a, b in zip(total, p, q)) == norm
                   for p, q in zip(u, v)):
                compatible += 1
                assert u == v
    assert compatible < same_sum
    print("same sum, also same single-change norms", same_sum, compatible)


if __name__ == "__main__":
    sizes()
    trade()
    spans()
    fold()
    contextual()
