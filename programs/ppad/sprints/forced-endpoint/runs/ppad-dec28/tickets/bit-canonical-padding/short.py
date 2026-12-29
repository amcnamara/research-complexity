"""Exact integer check of the shorter second list for the affine case."""
from collections import Counter


def sign(mask, x):
    return 1-2*((mask & x).bit_count() % 2)


def choose(t, A):
    q = 1 << t
    B = (2+t)*A*A
    weights = [(1, 1)]*q
    cap = 2*(q-1)
    result = Counter()
    for _ in range(B):
        y = 0
        for j in range(t):
            # Only masks with j as their highest bit become determined.
            delta = sum(sign(v, y)*(weights[v][0]-weights[v][1])
                        for v in range(1 << j, 2 << j))
            if delta > 0:
                y |= 1 << j
        after = 0
        for v in range(1, q):
            plus, minus = weights[v]
            h = sign(v, y)
            weights[v] = (plus*(A+h), minus*(A-h))
            after += sum(weights[v])
        assert after <= cap*A
        cap = after
        result[y] += 1
    assert sum(result.values()) == B
    peak = max(abs(sum(n*sign(v, y) for y, n in result.items())) for v in range(1, q))
    assert A*peak <= 2*B
    return B, len(result), peak


if __name__ == "__main__":
    for t, A in ((4, 32), (8, 4), (10, 4)):
        print("dimension, A, length, distinct symbols, maximum absolute sign sum",
              t, A, *choose(t, A))
