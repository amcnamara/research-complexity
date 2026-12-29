"""Read the parity support and verify its six symbolic leading coefficients."""

from collections import Counter
from math import comb
from pathlib import Path
import re


def table(name):
    code = Path(__file__).with_name("Bands.lean").read_text()
    text = code.split("def " + name + " :", 1)[1].split("[", 1)[1].split("]", 1)[0]
    return [tuple(map(int, t.split(","))) for t in re.findall(r"\(([0-9,]+)\)", text)]


def bands(q):
    for a,b,c,d,e,f,g,h in table("bands"):
        yield a*q+b-3, c*q+d-6, e*q+f-2, g*q+h-5


def rows(q):
    if q == 4:
        return set(table("small"))
    result = set()
    for b, s, w, k in bands(q):
        for x in range(k+1):
            if comb(k, x) % 2:
                result ^= {(b+x, s-b-x, w)}
    return result


def slacks(q):
    for b, s, w, k in bands(q):
        # Margin side is stable on the entire band and along q.
        right = w >= 4*q
        excess = w-4*q if right else 4*q-1-w
        yield right, (b, s-b-k-1, 3*q-1-s, w-4*q+1+s-b-k,
                      b-w+4*q, excess, 3*excess+1-s)


def support(n):
    return [i for i in range(n+1) if comb(n, i) % 2]


def symbolic():
    assert len(table("bands")) == 60 and len(table("small")) == 76
    for (r, a), (t, b) in zip(slacks(8), slacks(9), strict=True):
        assert r == t and all(0 <= x <= y for x, y in zip(a, b, strict=True))
    assert sum(w >= 32 and k == 0 for _, _, w, k in bands(8)) == 5
    p = set()
    for a,b,c,d,e,f,g,h in table("bands"):
        assert (g, h) in ((0,5), (1,0), (1,1))
        for i in support(a):
            for j in support(c):
                for l in support(e):
                    for x in support(b):
                        for y in support(d):
                            for t in support(f):
                                p ^= {(g+i, j, l, h+x, y, t)}
    assert len(p) == 1224 and min(sum(r[:3]) for r in p) == 3
    seen = {r for r in p if sum(r[:3]) == 3 and sum(r[3:]) <= 5}
    expected = {(2,1,0,0,1,3), (2,1,0,1,0,1), (2,1,0,2,0,1),
                (2,1,0,2,1,1), (3,0,0,0,1,1), (3,0,0,0,1,3)}
    assert expected == seen
    print("symbolic support by high degree", sorted(Counter(sum(r[:3]) for r in p).items()))
    print("retained", sorted(seen))


def direct(q):
    pts = rows(q)
    for B,F,W in pts:
        z = W-4*q
        assert 0 <= B and 1 <= F and B+F < 3*q and -F-1 <= z <= B
        assert 3*abs(2*z+1) >= 2*(B+F)+1
    ones = sum(w >= 4*q for _, _, w in pts)
    assert ones % 2
    masks = [[sum((comb(r[k], i) % 2) << h for h, r in enumerate(pts))
              for i in range(3*q+1)] for k in range(3)]
    count = 0
    for i in range(3*q+1):
        for j in range(3*q-i+1):
            v = masks[0][i] & masks[1][j]
            for l in range(3*q+1-i-j):
                if l % 2 == 0 or i+j <= 3*q-5:
                    assert (v & masks[2][l]).bit_count() % 2 == 0
                    count += 1
    print(q, len(pts), "rows,", ones, "ones,", count, "columns")


if __name__ == "__main__":
    symbolic()
    for q in (4, 8, 16, 32, 64):
        direct(q)
