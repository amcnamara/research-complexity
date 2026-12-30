"""Exact local tests for Hamming distances, weight probes and permutation masks."""
from itertools import permutations, product
from math import factorial, prod

T = list(product((0, 1), repeat=4))
SIGNS = list(product((-1, 1), repeat=4))
BASE = (11, 12, 9, 13)
ROWS = (23, 22)
TRIPLES = tuple((i, a, j) for i in range(2) for a in range(2) for j in range(2))
M = 512


def height(A, W):
    # A segment that reads the total of two left charges, minus 15.
    return (1-A[0])*sum(W[:2]) + (1-A[3])*sum(W[2:]) - 15


def old(A, B, W, Y):
    h = height(A, W)
    z = int(height(B, BASE) > 0)
    assert (h > 0) == (height(A, BASE) > 0)
    # Sum over two selectors. Each Y entry is a sign, so the means are bits.
    gap = max(0, h) - z*h
    pay = sum((A[2*i+a]-B[2*i+a])*W[2*a+j] *
              ((1+Y[2*i+j])//2-B[2*i+a]) for i, a, j in TRIPLES)
    assert pay >= 0 and gap >= 0
    return pay + 2*gap


def check_kernel():
    count = 0
    for A, B in product(T, repeat=2):
        d = sum(a != b for a, b in zip(A, B))
        za, zb = (int(height(c, BASE) > 0) for c in (A, B))
        reverse = 4*(max(0, height(B, BASE))-za*height(B, BASE))
        pad = 0
        for k in range(4):
            sign = A[k]-B[k]
            if not sign:
                continue
            r = ROWS[k % 2]
            h = 4*sign*(-r if k in (0, 3) else 0)
            row = M//2-h*za
            col = M//2-r+h*zb
            assert min(row, col) >= 0
            pad += row+col
        for X, Y in product(SIGNS, repeat=2):
            plus = tuple(w+x for w, x in zip(BASE, X))
            minus = tuple(w-x for w, x in zip(BASE, X))
            new = old(A, B, plus, Y) + old(A, B, minus, tuple(-y for y in Y))
            val = sum((A[2*i+a]-B[2*i+a])*X[2*a+j]*Y[2*i+j]
                      for i, a, j in TRIPLES)
            assert new+reverse+pad == M*d+val
            # The elementary two orientations per bit per right label.
            # Twice the baseline f, g scaled to integers. Use e = 1/2.
            tot = 0
            for i, a, j in TRIPLES:
                for c in range(2):
                    f, g = int(A[2*i+a] == c), int(B[2*i+a] != c)
                    u = f*X[2*a+j]
                    v = (2*c-1)*g*Y[2*i+j]
                    for s in (-1, 1):
                        assert min(f+s*u, 2*g+s*v) >= 0
                        tot += (f+s*u)*(2*g+s*v)
            assert tot == 8*d + 2*val
            count += 1
    print(count, "forward transfers and supported products")


def check_box():
    count = 0
    for A, B, X in product(T, T, ((8, 9, 12, 8), (14, 9, 8, 12), BASE)):
        # K has rho = 1/M. Alpha = 14*M. The box dilation is L = 500.
        alpha, L = 14*M, 500
        for bits in product((0, 1), repeat=6):
            y, x, v = bits[:2], bits[2:4], bits[4:]
            def target(C):
                return 60*(sum(y)-1)**2 + sum(
                    X[2*a+j]*(y[i]*((1-C[2*i+a])*x[a]+C[2*i+a]*v[j])
                               -(i == 0)*x[a]*v[j]) for i, a, j in TRIPLES)
            H = sum(a != b for a, b in zip(A, B))
            K = alpha*H + sum((A[2*i+a]-B[2*i+a])*X[2*a+j]*y[i]*v[j]
                              for i, a, j in TRIPLES)
            pay = deficit = 0
            for k in range(4):
                sign = A[k]-B[k]
                if sign:
                    i, a = divmod(k, 2)
                    r = sum(X[2*a:2*a+2])
                    c = L-sign*y[i]*x[a]
                    p1, p2 = c*(r-16), c*16-alpha
                    assert min(p1, p2) >= 0
                    pay += p1+p2
                    deficit += L*r
            assert K+pay+target(B) == target(A)+deficit
            count += 1
    print(count, "box transfers")


def cycles(p):
    seen, count = set(), 0
    for v in range(len(p)):
        if v not in seen:
            count += 1
            while v not in seen:
                seen.add(v)
                v = p[v]
    return count


def check_distances():
    for m in range(2, 9):
        total = 0
        for p in permutations(range(m)):
            c = cycles(p)
            total += m**c
            moved = sum(i != j for i, j in enumerate(p))
            assert m-c <= moved
            if (m-c) % 2 == 0:
                for on, off in product((0, 1), repeat=2):
                    diff = sum((on if a == b else off) != (on if p[a] == b else off)
                               for a in range(m) for b in range(m))
                    assert diff == 2*moved*(on != off)
        assert total == prod(range(m, 2*m)) <= factorial(m)*4**m
    print("cycle moments through 8 labels and even permutation masks")


if __name__ == "__main__":
    check_kernel()
    check_box()
    check_distances()
