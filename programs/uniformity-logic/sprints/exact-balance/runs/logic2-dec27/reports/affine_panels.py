"""Exact counts for affine-panels.md, including the all-equal row.
Use the same small fields and binary encoding as CLOCK. No source decision calls.
"""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path


base = run_path(str(Path(__file__).resolve().parents[1] /
                    "tickets/l2-clock-moving/amplify.py"))


def translated(hist, H):
    out = Counter()
    for shifts, count in hist.items():
        for z in range(H):
            out[tuple(sorted(z ^ x for x in shifts))] += count
    return out


def compare(m, j):
    H, D = 1 << m, 1 << j
    s = (j+1)//2 + (m-1).bit_length() + 1
    Q, small = 1 << (2*s), 1 << s
    K = Q*Q//D
    f = base["field"](2*s)
    mul = base["mul"]
    psi = base["shifts"](m, s)
    shift = [psi[i >> s][i % small] for i in range(Q)]
    for mask in range(1,H):
        a = sum((-1)**((v & mask).bit_count()) for v in shift)
        assert 4*D*a*a <= Q*Q
    full, reduced = Counter(), Counter()
    # The comparison depends on multiplicities, also when shifts repeat.
    for c in range(Q):
        linear = tuple(mul(c, u, f) for u in range(D))
        for b in range(Q):
            full[tuple(sorted(shift[b ^ x] for x in linear))] += 1
        for h in range(0,Q,D):
            t = mul(c,h,f)
            reduced[tuple(sorted(shift[t ^ x] for x in linear))] += 1
    assert sum(full.values()) == Q*Q and sum(reduced.values()) == K
    assert full != Counter({a:D*n for a,n in reduced.items()})
    full_rows, rows = translated(full,H), translated(reduced,H)
    assert full_rows == Counter({a:D*n for a,n in rows.items()})
    assert rows[(0,)*D] > 0 and K*(4*D+H-1) >= 4*D*H
    # Each translation remains regular at a fixed suffix.
    for w in set(shift):
        assert sorted(z ^ w for z in range(H)) == list(range(H))
    tests = repeats = 0
    for mask in range(1 << H):
        if H > 8 and mask.bit_count() not in (1,2,8):
            continue
        if H > 8 and mask.bit_count() == 8 and mask%101 != 0:
            continue
        x = mask.bit_count()
        first = second = single = 0
        for row, mass in rows.items():
            v = sum((mask >> i) & 1 for i in row)
            first += mass*v
            second += mass*v*(v-1)
            single += mass*(v == 1)
        assert first == K*D*x
        assert 4*H*second <= K*(D-1)*(4*D*x*x + x*(H-x))
        if 0 < 4*D*x <= H:
            assert 2*single >= first
        tests += 1
    repeats = sum(c for r,c in rows.items() if len(set(r)) < D)
    print((m,j,s), "reference", H*Q*Q, "reduced", H*K,
          "with repeats", repeats, "subset checks", tests)
    return H*Q*Q, H*K, repeats, tests


def prices():
    count = 0
    for j,m in product(range(2,130),range(1,90)):
        s = (j+1)//2 + (m-1).bit_length() + 1
        assert 4*s-j == j + 4*(m-1).bit_length() + 4 + 2*(j%2)
        assert 2*s >= j
        count += 1
    for f in (0,1):
        denom = 18 + 5*f
        assert 5*((7+2*f)*128+1) < 2*128*denom
        assert 6+2*f < 9+2*f < denom < 64
    print("field budgets", count, "two literal modes")


if __name__ == "__main__":
    rows = [compare(m,j) for m,j in ((2,2),(2,3),(3,2),(4,2),(2,4))]
    print("totals", tuple(map(sum,zip(*rows))))
    prices()
