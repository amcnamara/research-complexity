"""Finite checks for the signed block construction. No optimizer or sampling."""
from math import isqrt


def dot(v, w):
    return sum(x*y for x, y in zip(v, w, strict=True))


def mult(A, v):
    return [dot(row, v) for row in A]


def transpose(A):
    return list(map(list, zip(*A, strict=True)))


def alternating(n, a, block):
    return [block[i % 4] if i < a else 0 for i in range(n)]


def make(n, m, a):
    assert n >= 8 and n & (n-1) == 0
    assert 2 <= m <= n//4 + 1 and 4 <= a <= n and a % 4 == 0
    U = [alternating(n, a, (1, -1, 1, -1))]
    U += [[(-1)**((i//4 & j).bit_count()) for i in range(n)] for j in range(m-1)]
    V = U[1:] + [alternating(n, a, (1, 1, -1, -1))]
    assert all(dot(v, u) == n*int(i+1 == j)
               for i, v in enumerate(V) for j, u in enumerate(U))
    A = [[int(i == j) for j in range(n+m)] for i in range(n+m)]
    for j in range(m):
        for i in range(n):
            A[i][n+j] = -U[j][i]
            A[n+j][i] = -V[j][i]
    return A, U, V


def signed(n, m, a):
    A, U, V = make(n, m, a)
    x = U[0][:a] + U[1][a:] + [1]*m
    y = V[-1][:a] + V[-2][a:] + [1]*m
    z = [1+dot(v, y[:n]) for v in V]
    t = [1+dot(u, x[:n]) for u in U]
    for i in range(1, m):
        z[-1-i] += n*z[-i]
        t[i] += n*t[i-1]
    assert all(b > 1+sum(seq[:j]) for seq in (t, z[::-1]) for j, b in enumerate(seq))
    right = [u+v for u, v in zip(y, mult(transpose(U), z))]+z
    left = [u+v for u, v in zip(x, mult(transpose(V), t))]+t
    assert mult(A, right) == y and mult(transpose(A), left) == x
    p = [b*c for b, c in zip(y, left)]
    q = [b*c for b, c in zip(x, right)]
    S = sum(p)
    assert min(p+q) > 0 and sum(q) == S
    B = [[b*y[i]*x[j] for j, b in enumerate(row)] for i, row in enumerate(A)]
    assert mult(B, q) == mult(transpose(B), p) == [1]*(n+m)
    assert abs(S-a*a*n**(m-1)) <= 20*a*n**(m-1)
    return B, p, q


def block(bit, i, j):
    return bit if bit else (-1)**(i+j)


def check_game(n, m, a):
    B, p, q = signed(n, m, a)
    S = sum(p)
    # Either of two diagonal copies, either duplicate index.
    for C, v in ((B, q), (transpose(B), p)):
        for row in C:
            for i in range(2):
                omitted = sum(u for u, b in zip(v, row)
                              for j in range(2) if block(b, i, j) == -1)
                assert omitted == S-1
    # An aligned size with integral column counts and a sufficient label count:
    # (1+1/(3S))^(3Sb) >= 2^b > k ln(4(n+m)) by the binomial theorem.
    b = 2*S.bit_length()+4
    k = 3*S*b
    assert 2**b > k * (4*(n+m)).bit_length()
    assert 4*S*b - (S-1)*b == k+b
    return S


if __name__ == "__main__":
    for n in (8, 16, 32, 64):
        sizes = [check_game(n, m, a) for m in range(2, 2+n//4)
                 for a in range(4, n+1, 4)]
        print("order, cases, min S, max S", n, len(sizes), min(sizes), max(sizes))
    for n in (128, 256):
        m = n//4
        for a in (4*((isqrt(n)+3)//4), n//2, n):
            print("large check", n, m, a, "S bits", check_game(n, m, a).bit_length())
