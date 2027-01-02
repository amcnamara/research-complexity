"""Disjoint physical fields with shared endpoints. Replay using exact integers."""
from itertools import combinations, product
from math import comb, isqrt, prod
from pathlib import Path
import sys

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parents[1] / "cc-rational-overlap"))
from slice import evaluate, transfer  # noqa: E402


def types(s):
    a, b = 3*s, 3*s+1
    return [(x, y, scale) for x, y, scale in (
        (None, None, 2), (a, None, -2), (None, b, -2), (a, b, 2),
        ("i", a, s), ("i", b, s), ("i", None, -s),
        (a, "j", s), (b, "j", s), (None, "j", -s),
        ("i", "j", s*(s-1)),
    )]


def route(s):
    D = sum(abs(c).bit_count() for _, _, c in types(s))
    d = isqrt(D-1)+1
    used = set()
    fan = {}
    for i, j in combinations(range(3*s), 2):
        occ = 0
        addresses = {"i": i, "j": j}
        for t, (x, y, c) in enumerate(types(s)):
            u, v = addresses.get(x, x), addresses.get(y, y)
            for k, b in enumerate(u0 for u0 in range(abs(c).bit_length()) if abs(c) >> u0 & 1):
                L, R = (t, i, k//d), (t, j, k % d)
                assert max(k//d, k % d) < d
                for a, h in product((0, 1), repeat=2):
                    # Left and right endpoints have separate label sets.
                    key = (L, a, R, h)
                    assert key not in used
                    used.add(key)
                occ += 1
                fan.setdefault((i, j), []).append((u, v, b, 1 if c > 0 else -1))
        assert occ == D
    assert len(used) == 4*D*comb(3*s, 2)
    return fan, len(used)


def replay(s):
    fan, size = route(s)
    left = {e: (a*11 % 43, a*29 % 37) for a, e in enumerate(fan)}
    Y = {e: p-q for e, (p, q) in left.items()}
    coeff = {}
    width = 7
    other = {e: (p+3, q+3) for e, (p, q) in left.items()}
    diff = 0
    for e, rows in fan.items():
        for x, y, b, sign in rows:
            key = tuple(sorted(i for i in (x, y) if i is not None))
            coeff[key] = coeff.get(key, 0)+(sign*Y[e] << b)
            # Carry-free affine copies onto four distinct pairs.
            for orientation in (sign, sign, -sign, -sign):
                words = []
                for name in (left, other):
                    p, q = name[e][::orientation]
                    base = (1 << (width+2*s.bit_length()+25))*73
                    out = (base | (p << b), q << b)
                    assert out[0]-out[1] == base+orientation*(Y[e] << b)
                    words.append(out)
                diff += sum((u ^ v).bit_count() for u, v in zip(*words))
    if s <= 5:
        P, _ = transfer(s, Y)
        assert coeff == P
    distances = sum((u ^ v).bit_count() for e in fan for u, v in zip(left[e], other[e]))
    assert diff == 4*len(next(iter(fan.values())))*distances
    if s <= 4:
        for i in range(1 << (3*s+2)):
            S = {j for j in range(3*s+2) if i >> j & 1}
            m = sum(j in S for j in (3*s, 3*s+1))
            z = sum(y*(2*(m == 0)+(m-1)*s*((a in S)+(b in S))
                       +s*(s-1)*((a in S) and (b in S))) for (a, b), y in Y.items())
            assert evaluate(coeff, S) == z
    return size


def normalized():
    tested = 0
    for R in (16, 29, 32, 61, 93, 155, 509):
        for p in (R+2, 2*R, 3*R-6):
            L = p*(p-1)*prod(p-R+u for u in range(1, 5))
            for k, a in product(range(1, 5), range(3)):
                z, rem = divmod(L*comb(p-a, R-k-a), comb(p, R))
                assert not rem and 1 <= z <= (3*R)**6
                tested += 1
    return tested


if __name__ == "__main__":
    print("cleared ratios", normalized())
    print("disjoint fields", [replay(s) for s in (3, 4, 5, 7, 8, 13, 16)])
