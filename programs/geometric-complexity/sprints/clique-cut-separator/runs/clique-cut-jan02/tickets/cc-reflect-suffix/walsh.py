"""Exact signed-rank and literal checks. See walsh.md for the argument."""
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cc-reflect"))
import cycles
from switch import rank


def sign(a, b):
    return 1-2*((a & b).bit_count() % 2)


def supports():
    count = tight = 0
    for side in (-1, 1):
        cells = [(i,j) for i,j in product(range(4), repeat=2) if sign(i, j) == side]
        for mask in range(1, 1 << len(cells)):
            for variant in (0, 1):
                a = [[0]*4 for _ in range(4)]
                for k,(i,j) in enumerate(cells):
                    if mask >> k & 1:
                        a[i][j] = (-1)**(variant*((i ^ (3*j)) >> 1))
                cap = 4*rank(a)**2
                assert mask.bit_count() <= cap
                tight += mask.bit_count() == cap
                count += 1
    return count, tight


def projections():
    # A rational projection onto the functions depending on the first block.
    tests = 0
    for m in (2, 3, 4, 5):
        n = 1 << m
        for j in range(m+1):
            d = 1 << j
            p = [[F(d,n) if (x-y) % d == 0 else 0 for y in range(n)]
                 for x in range(n)]
            total = 0
            for z in range(n):
                val = sum(sign(x,z)*sign(y,z)*p[x][y]**2
                          for x,y in product(range(n), repeat=2))
                assert val == d*(z < d)
                total += val
                tests += 1
            assert total == d*d
    return tests


def masks(m):
    rows = list(product(range(2), repeat=2*m))
    data = {x: cycles.network(m, 2, x) for x in rows}
    r = (5*m+2)//2
    assert 5*m <= 2*r-1
    width = (8*r**3).bit_length()
    h = 2*m
    variables = range(5*m)
    edges = list(combinations([cycles.PIN,*variables,*range(2*r, 3*r)], 2))
    # Include any unused labels as constant zeros conceptually.
    blank = cycles.edges({():1}, r)
    top = cycles.edges({(cycles.PIN,):3}, r)
    potential = sorted(set().union(*(v[1] for v in data.values())))
    assert len(potential) == 7*m
    field = (1+h*len(potential))*width
    weighted = {}
    for j, e in enumerate(potential):
        b = cycles.edges(cycles.bundle(e, variables),r)
        assert max(b.values()) < 1 << (width-1)
        multiplier = sum(1 << ((1+j*h+k)*width) for k in range(h))
        weighted[e] = {pair:val*multiplier for pair,val in b.items()}
    raw = {}
    packed = {}
    for x,(_, present, _, _) in data.items():
        raw_bits = []
        decoded = []
        for e in edges:
            a = top.get(e,0)+sum(weighted[j].get(e,0) for j in present)
            b = blank.get(e,0)
            assert 0 <= a-b <= a < 1 << field
            raw_bits.extend([format(a, f"0{field}b"),format(b,f"0{field}b")])
            decoded.append('1'+format(a-b,f"0{field}b"))
        raw[x] = int(''.join(raw_bits),2)
        loc = int(''.join(decoded),2)
        packed[x] = loc ^ (loc >> 1)  # constant complements do not affect checks
    counts = []
    z = rows[0]
    for code in (raw, packed):
        changes = [code[z]^code[tuple(int(i == k) for i in range(2*m))]
                   for k in range(2*m)]
        assert all((x & y) == 0 for x, y in combinations(changes,2))
        counts.append(min(a.bit_count() for a in changes))
        assert counts[-1] >= h
        for x in rows:
            assert code[x] ^ code[z] == sum(a for k,a in enumerate(changes) if x[k])
    return counts


def check(m):
    words = list(product(range(2), repeat=2*m))
    def bits(x):
        return [x[2*j]*x[2*j+1] for j in range(m)]
    def half(x, y):
        xs, ys = bits(x), bits(y)
        total = 0
        end_signs = []
        for J in (range(m//2), range(m//2,m)):
            s = 1
            for j in J:
                t = s*(-1)**(xs[j]+ys[j])
                change = (s-t)//2
                assert change <= (x[2*j] ^ y[2*j])+(x[2*j+1] ^ y[2*j+1])
                s = t
                total += change
            end_signs.append(s)
        assert 2-2*total == sum(end_signs)
        return total

    it = 0
    for x, y in product(words, repeat=2):
        pay = half(x, y)
        a,b = sum(bits(x)),sum(bits(y))
        if a%2 != 1 or b%2 != 0:
            continue
        assert pay == 1
        for e in (F(1),F(1, 2**131)):
            fixed = 0
            for i,(u,v) in enumerate(zip(x,y)):
                if u == v:
                    continue
                factor = x[i+1] if i%2 == 0 else y[i-1]
                pair = [m] if not factor else ([m-e*a, e*b] if u else [m-e*b, e*a])
                assert min(pair) >= 0
                fixed += sum(pair)
            excess = e*((a-b)**2-1)
            assert excess >= 0
            assert fixed+excess == m*sum(u^v for u,v in zip(x,y))-e
            it += 1
    return it


if __name__ == "__main__":
    print("Supports and tight cases", supports())
    print("Projection traces", projections())
    print("Minimum differing digits on raw and packed codes", masks(3))
    print("Half and count checks on opposite lists", check(3)+check(4))
