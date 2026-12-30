"""Check the checkerboard and the charge for a separately affine section."""
from fractions import Fraction as F
from itertools import product


def groups(n, excess):
    h = max(1, (n-excess+1)//2)
    return [list(range(i, n, h)) for i in range(h)]


def sharp(m, excess):
    vals = [(n-2*len(groups(n, excess)), n) for n in {m//2, (m+1)//2}]
    delta, n = max(vals)
    C = m+max(0, delta)
    assert C <= m+excess
    # even sum of row and column indices takes lower cells
    a = int(n != (m+1)//2)
    unit = 2*m
    x = [(unit-1)*int(i == a) for i in range(m)]
    y = [m]*m
    z = [[0]*m for _ in range(m)]
    lo = [i for i in range(m) if (a+i) % 2 == 0]
    assert len(lo) == n
    z[a] = [m-1]*m
    for p in groups(n, excess):
        if len(p) >= 2:
            z[a][lo[p[0]]] += len(p)
    for u, v, mat in [(x, y, z), (y, x, list(zip(*z)))]:
        for i, t in enumerate(u):
            for color in range(2):
                indices = [b for b in range(m) if (i+b) % 2 == color]
                row = [mat[i][j] for j in indices]
                opp = [v[j] for j in indices]
                k = len(row)
                sizes = groups(k, excess)
                if color == 0:
                    assert all(r >= max(0, t+w-unit) for r, w in zip(row, opp))
                    assert sum(row) <= k*t
                    assert all(sum(row[j]-opp[j] for j in I) <= 0 for I in sizes)
                else:
                    assert all(r <= min(t, w) for r, w in zip(row, opp))
                    assert sum(row) >= sum(opp)+k*(t-unit)
                    assert all(sum(row[j] for j in I) >= 0 for I in sizes)
    assert sum(abs(r-v) for r, v in zip(z[a], y)) == C
    for i, j in product(range(m), repeat=2):
        assert max(0, x[i]+y[j]-unit) <= z[i][j] <= min(x[i], y[j]+unit)


def patterns():
    n = 0
    for r, s in product(range(1, 17), repeat=2):
        for a, b in product(range(r+1), range(s+1)):
            left = F(2+int(a > 0)+r*min(2, s-b), 2**r)
            right = F(2+int(b > 0)+s*min(2, r-a), 2**s)
            assert left + right <= 3
            n += 1
    return n


def charges():
    # Test the actual helpful entries, including one-sided vanishing.
    words = list(product([0, 1], repeat=2))
    n, hit = 0, 0
    for coeff in product([-1, 0, 1], repeat=8):
        if not any(coeff[4:]):
            continue
        M = [coeff[4:6], coeff[6:8]]
        data = {(x, y): sum(a*b for a, b in zip(x+y, coeff))
                + sum(M[i][j]*x[i]*y[j] for i, j in product(range(2), repeat=2))
                for x, y in product(words, repeat=2)}
        offset = min(data.values())
        score = 0
        for side, q in product(range(2), words):
            if any(data[(v, q) if side else (q, v)] > offset for v in words):
                continue
            rows = list(zip(*M)) if side else M
            R = int(any(bit and any(row) for bit, row in zip(q, rows)))
            H = sum(min(2, sum((1-2*bit)*a > 0 for a in row))
                    for bit, row in zip(q, rows))
            score += 2+R+H
        assert score <= 12
        hit += score == 12
        n += 1
    return n, hit


if __name__ == "__main__":
    cases = 0
    for m in range(2, 41):
        for excess in range(m+1):
            sharp(m, excess)
            cases += 1
    print("sharp matrices", cases)
    print("support patterns", patterns())
    print("mixed slacks and tight charges", charges())
