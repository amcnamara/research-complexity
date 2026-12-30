"""Exact finite checks of the row obstruction, its chart, and a matching control."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "one-host"))
from dictionary import Face, binary_reading, switch, switch_score
from test_dictionary import config, dot


# (first flag, third flag, pair, signed bit)
local = dict(O=(0,0,0,0), H=(1,0,0,0), Y=(0,1,0,1), E=(0,0,1,0),
             M=(0,0,1,1), N=(1,1,0,0))


def host():
    I = range(1, 5)
    old = Face(22, I, {(i, j) for i in I for j in (3*i+2, 3*i+3)})
    new = Face(22, I, {(i, j) for i in I for j in range(3*i+2, 3*i+5)})
    # Literals, including the exit used when not taking the designated one.
    def read(signs, letters):
        mate = {j: 1 for j in old.J}
        bits = {}
        for i, sign, symbol in zip(I, signs, letters):
            h, y, e, t = local[symbol]
            a, c = 3*i+2, 3*i+4
            bits[i] = t if sign == 1 else 1-t
            mate[a], mate[c] = (c, a) if e else (i if h else i%4+1, i if y else i%4+1)
            mate[a+1] = i if i%2 else i%4+1
        full = binary_reading(new.h, config(new, bits, mate))
        visible = new.project(full)
        prior = old.project(visible)
        return prior, visible

    words = list(product("OHYE", repeat=4))
    for signs in product((-1, 1), repeat=4):
        price = {}
        for i, s in zip(I, signs):
            price['x', i] = price['y', 3*i+4, i] = -s
            price['w', i, 3*i+4] = 2*s
        price = new.expand_score(price)
        scale, xor = switch_score(price, to_xor=True)
        best = signs.count(-1)
        rows = {}
        for i in I:
            for symbol in local:
                word = ['O']*4
                word[i-1] = symbol
                p, v = read(signs, word)
                rows[i, symbol] = p
                h, y, e, t = local[symbol]
                assert dot(price, v) == best - (t != y)
                assert dot(xor, switch(v, to_xor=True)) == scale * dot(price, v)
                d = old.reduce(p)
                a, c = 3*i+2, 3*i+4
                assert (d['y', a, i], d['y', c, i], d['e', a, c]) == (h,y,e)
                w = d['w', i, a]
                assert (w if signs[i-1] == 1 else h-w) == t*h == 0
            # Twice the bad point equals H+Y+E-O in every old coordinate.
            for k in p:
                assert sum(rows[i, z][k] for z in "MNO") == sum(rows[i, z][k] for z in "HYE")
        base = rows[1, 'O']
        varying = [k for k in base if any(v[k] != base[k] for v in rows.values())]
        fixed = base.keys() - set(varying)
        for word in words:
            p, v = read(signs, word)
            assert dot(price, v) == best
            assert all(p[k] == base[k] for k in fixed)
            assert all(p[k] + 3*base[k] == sum(rows[i, z][k] for i,z in zip(I,word))
                       for k in varying)
    print("signs", 16, "tetrahedron words per sign", len(words),
          "old coordinates", len(p), "new", len(v), "bad mixtures", 16*4)


def matching():
    # Two old square blocks provide four slots for a single active block.
    # Scale barycentric masses by 4 to test mixtures including the center.
    weights = [u for u in product(range(5), repeat=4) if sum(u) == 4]
    seen = 0
    for mask in range(1, 16):
        for v in weights:
            if any(u and not mask & (1 << j) for j,u in enumerate(v)):
                continue
            a, b, c, d = v
            x, y, w = c+d, b+d, d
            assert (4-x-y+w, y-w, x-w, w) == v
            seen += 1
        # Exact triangle cut from a single old nonnegative variable.
        if mask.bit_count() == 3:
            u = next(j for j in range(4) if not mask & (1 << j))
            for x, y in product(range(5), repeat=2):
                a = x if u & 2 else 4-x
                b = y if u & 1 else 4-y
                assert ((x,y) in {(c+d,b+d) for a0,b,c,d in weights
                                   if (a0,b,c,d)[u] == 0}) == (4-a-b >= 0)
    print("matching masks", 15, "quarter-grid lifts", seen, "triangle grid tests", 4*25)


def chart():
    # A sum with oblique variation in the distinguished slack coordinates.
    # Generic dot products select a Q vertex depending on the pattern.
    gens = [(1,2,-1), (2,-1,3), (3,1,1)]
    B = {tuple(sum(g[i]*b for g,b in zip(gens,bits)) for i in range(3))
         for bits in product(range(2), repeat=3)}
    used = set()
    hits = 0
    for signs in product((-1,1), repeat=3):
        price = tuple(s*11**i for i,s in enumerate(signs))
        def val(v):
            return sum(x*y for x,y in zip(v,price))
        target = tuple(int(t > 0) for t in signs)
        q = max(B, key=val)
        assert sum(val(v) == val(q) for v in B) == 1
        used.add(q)
        sums = [(tuple(a+b for a,b in zip(w,v)), w)
                for w in product(range(2), repeat=3) for v in B]
        top = max(val(s) for s,w in sums)
        assert [(s,w) for s,w in sums if val(s) == top] == [
            (tuple(a+b for a,b in zip(target,q)), target)]
        hits += 1
    assert len(used) > 1
    print("slack chart sign tests", hits, "different summand choices", len(used))


if __name__ == "__main__":
    matching()
    chart()
    host()
