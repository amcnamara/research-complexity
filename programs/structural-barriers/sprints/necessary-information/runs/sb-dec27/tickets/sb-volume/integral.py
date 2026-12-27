"""Integer tests for the exact side sizes, using the Walsh blocks of weights.py."""
from weights import dot, make, mult, signed, transpose


def test(n, m, a, c):
    _, U, V = make(n, m, a)
    B, _, q = signed(n, m, a)
    S = sum(q)
    x = U[0][:a]+U[1][a:]
    y = V[-1][:a]+V[-2][a:]
    assert dot(U[0], x) == a and dot(U[2], x) == 0
    z0 = [0]*m
    z0[-1] = c*(a+1)
    for i in reversed(range(m-1)):
        z0[i] = n*z0[i+1]-c*(n+1)-(n*a if i == 1 else 0)

    def columns(z):
        return [sign*(c*b+u) for sign, b, u in zip(
            x, y, mult(transpose(U), z), strict=True)]+z

    R = sum(columns(z0))
    assert R <= c*S
    assert abs(R-c*a*a*n**(m-1)) <= 20*c*a*n**(m-1)
    cutoff = 3*4*(n+m)+2
    cases = 0
    for drop in (0, z0[0]//4):
        for residue in range(a+1):
            r = R-(a+1)*drop-residue
            assert r > c
            z = z0[:]
            z[0] -= drop
            z[2] -= residue
            counts = columns(z)
            assert sum(counts) == r and min(counts) > 0
            prices = mult(B, counts)
            assert max(prices) == c and min(r-v for v in prices) >= 0
            if a >= 16:
                assert min(counts[:-1]) >= cutoff
            cases += 1
    # Distinct omissions remain distinct after deleting the last block column.
    assert len({tuple(row[:-1]) for row in B}) == n+m
    assert all(0 in row[:-1] for row in B)
    return cases


if __name__ == "__main__":
    total = 0
    for n in (32, 64, 128):
        for m in sorted({4, n//4+1}):
            for a in sorted({8, n//2, n}):
                for c in (1, 3):
                    total += test(n, m, a, c)
        print("through", n, "integer checks", total)
