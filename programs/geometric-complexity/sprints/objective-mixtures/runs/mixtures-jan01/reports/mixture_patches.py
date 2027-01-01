"""Exact controls at r=3. The only price rows are mixtures of triples."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

k, r = 9, 3
edges = list(combinations(range(k), 2))
masks = [sum(1 << j for j in s) for s in combinations(range(k), r)]
bits = {A: tuple((A >> j) & 1 for j in range(k)) for A in masks}
pure = {A: tuple(bits[A][i]*bits[A][j] for i, j in edges) for A in masks}
price = {A: F(A, 1 << k) for A in masks}
rng = Random(142)


def fold(x, n):
    for _ in range(n):
        x = 2*min(x, 1-x)
    return x


def center(lo, hi, n, code, width):
    # A complete dyadic interval strictly inside the allowed range.
    p = int(lo*(1 << n)) + 1
    assert lo < F(p, 1 << n) < F(p+1, 1 << n) < hi
    t = F(2*code+1, 2 << width)
    x = (p + (1-t if p % 2 else t))/(1 << n)
    assert fold(x, n) == t
    return x


def read(x, width):
    result = 0
    for j in range(width-1, -1, -1):
        threshold = 1 << j
        b = min(1, max(0, 4*(x-threshold)+1))
        assert b == 0 or b == 1
        result += int(b)*threshold
        x -= threshold*b
    return result


def pack(L):
    return sum(A << (i*k) for i, A in enumerate(L))


def loss(A, W):
    j = (A & W).bit_count()
    return (j-1)*(j-2)//2


def pair_cases():
    count = tied = invalid = 0
    beta = F(1, 1 << 90)
    for A, B in combinations(sorted(masks), 2):
        code, width = pack((A, B, A, B)), 4*k
        lo, hi = price[A], price[B]
        p = center((3*lo+hi)/4, (lo+3*hi)/4, k+6, code, width)
        t = (p-lo)/(hi-lo)
        assert F(1, 4) < t < F(3, 4)
        z = [(1-t)*a+t*b for a, b in zip(pure[A], pure[B])]
        y = [(1-beta)*(a+b)/2+beta*c for a, b, c in zip(pure[A], pure[B], z)]
        C = [read(2*w+F(1, 2), 2) for w in y]
        assert C == [a+b for a, b in zip(pure[A], pure[B])]
        residual = [(w-(1-beta)*c/2)/beta for w, c in zip(y, C)]
        recovered = sum(v*((1 << i)+(1 << j)) for v, (i, j)
                        in zip(residual, edges))/((r-1) << k)
        assert read(fold(recovered, k+6)*(1 << width), width) == code
        assert abs((1-beta)/2+beta*t-F(1, 2)) <= beta
        # The unperturbed pair price yields a folded reading of zero.
        assert fold((lo+hi)/2, k+6) == 0
        invalid += 1
        tied += sum(loss(A, W) == loss(B, W) == 0 for W in range(1 << k))
        count += 1
    print("pair laws, preserved 01 ties, invalid unperturbed codes", count, tied, invalid)


def square_cases():
    changes = 0
    for N in (2, 5, 14, 38, 100):
        # Distinct powers for different unordered pairs, including diagonals.
        u = [(4*N+5)**(1 << i) for i in range(k)]
        for _ in range(12):
            data = rng.choices(masks, k=N)
            diag = [sum(bits[A][i] for A in data) for i in range(k)]
            C = [sum(pure[A][e] for A in data) for e in range(len(edges))]
            actual = sum(sum(a*b for a, b in zip(u, bits[A]))**2 for A in data)
            expanded = sum(x*t*t for x, t in zip(diag, u))
            expanded += sum(2*c*u[i]*u[j] for c, (i, j) in zip(C, edges))
            assert actual == expanded
            for i, j in edges:
                # Diagonal modifications dictated by an altered edge count.
                assert actual != expanded + 4*u[i]*u[j]+u[i]**2+u[j]**2
                changes += 1
    print("single-edge aggregate errors rejected", changes)


def neighborhood():
    # Each positive support here can itself be the list. The theorem also
    # allows a different sparse representation of a point in its hull.
    count = 0
    for h in (2, 4, 12, 36):
        for s in (3, 31, 127):
            eps = F(1, 1 << s)
            for _ in range(12):
                atoms = sorted(rng.sample(masks, h))
                weights = [rng.randrange(1, 10**15) for _ in atoms]
                x = sum(price[A]*w for A, w in zip(atoms, weights))/sum(weights)
                index = max((0, h-1), key=lambda i: abs(price[atoms[i]]-x))
                extreme = price[atoms[index]]
                assert abs(extreme-x) >= F(1, 2 << k)
                x0 = (1-eps/8)*x+(eps/8)*extreme
                x1 = (1-eps/4)*x+(eps/4)*extreme
                lo, hi = sorted((x0, x1))
                v = center(lo, hi, k+s+8, pack(atoms), k*h)
                assert read(fold(v, k+s+8)*(1 << (k*h)), k*h) == pack(atoms)
                assert eps/8 < (v-x)/(extreme-x) < eps/4
                count += 1
    print("relative-neighborhood controls", count)


if __name__ == "__main__":
    pair_cases()
    square_cases()
    neighborhood()
