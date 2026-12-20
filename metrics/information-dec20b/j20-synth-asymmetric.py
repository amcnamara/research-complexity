"""Rational checks for anonymous independent asymmetric channels."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, prod


def one(n, N):
    c = [comb(N, k) for k in range(n+1)]
    Z = sum(c)
    signed = [(-1)**i*v for i, v in enumerate(c)] + [0]

    def emit(x):
        return [F((N-j)*x[j]+(j+1)*x[j+1], N) for j in range(n+1)]

    assert emit(signed) == [0]*n + [F((-1)**n*(N-n)*c[n], N)]
    for k in range(n+1):
        inv = [F((-1)**(k-j)*N*c[j], (N-k)*c[k]) if j <= k else 0
               for j in range(n+2)]
        assert emit(inv) == [int(i == k) for i in range(n+1)]
    p = F(N, 2*n)
    ratio = [F(c[k], Z)/(comb(n, k)*p**k*(1-p)**(n-k))
             for k in range(n+1)]
    assert ratio[(N+1)//2] == min(ratio)
    assert min(ratio) > F(7, 8)
    return float(min(ratio)), float(F((N-n)*c[n], N*Z))


def convolution(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j+k] += x*y
    return out


def direct(devices, k):
    # Average channel product over an input shell by coefficients.
    rows = [[F(1)]]
    for a, b in devices:
        new = [[F(0)]*(len(rows)+1) for _ in range(len(rows)+1)]
        for i, row in enumerate(rows):
            for j, x in enumerate(row):
                new[i][j] += (1-a)*x
                new[i][j+1] += a*x
                new[i+1][j] += b*x
                new[i+1][j+1] += (1-b)*x
        rows = new
    return [x/comb(len(devices), k) for x in rows[k]]


def near(n, m):
    b = F(1, 2)-F(1, n)
    p = F(7, 8)
    laws = [(F(0), b)]*m+[(F(0), F(0))]*(n-m)
    signed = [F(0)]*(n+1)
    for k in range(n+1):
        for j, v in enumerate(direct(laws, k)):
            signed[j] += (-1)**(j+k)*v*comb(n, k)*p**k*(1-p)**(n-k)
    poly = [F(1)]
    for _, q in laws:
        poly = convolution(poly, [1-p-p*q, p*(1-q)])
    assert poly == signed
    assert sum(signed) == (1-2*p*b)**m
    return float(sum(map(abs, signed)))


def subsets(elems):
    return [tuple(i for i, bit in zip(elems, mask) if bit)
            for mask in product(range(2), repeat=len(elems))]


def collision(slots, n):
    # Distinct devices deliberately do not commute on a shared site.
    # R_i = [1,-1]^T [i+1,-1] / (3n), ignoring the common denominator.
    marked = sorted(set(slots))
    first = {i: slots.index(i) for i in marked}
    w = [F(n**j*factorial(n-j), factorial(n)) for j in range(n+1)]
    count = different = 0
    exact = F(0)
    for sites in product(range(n), repeat=len(slots)):
        iso = [i for i in marked if sites.count(sites[first[i]]) == 1]
        assert len(iso) >= len(marked)-2*(len(slots)-len(set(sites)))

        def value(sub):
            ids = [first[i] for i in sub]
            if len(set(sites[j] for j in ids)) != len(ids):
                return 0
            # Evaluate the all-zero to all-zero entry of the ordered product.
            used = set()
            entry = 1
            for j in ids + [j for j in range(len(slots)) if j not in ids]:
                entry *= slots[j]+1+int(sites[j] in used)
                used.add(sites[j])
            return entry

        straight = sum((-1)**len(s)*w[len(s)]*value(s) for s in subsets(marked))
        grouped = F(0)
        for s in subsets([i for i in marked if i not in iso]):
            j = len(s)
            diff = sum((-1)**k*comb(len(iso), k)*w[j+k] for k in range(len(iso)+1))
            grouped += (-1)**j*value(s)*diff
        assert grouped == straight
        exact += straight
        different += value(()) != value((marked[-1],))
        count += 1
    # Independent sum over distinct placements for each front subset.
    by_front = F(0)
    for s in subsets(marked):
        ids = [first[i] for i in s]
        free = [j for j in range(len(slots)) if j not in ids]
        total = cases = 0
        for front in permutations(range(n), len(ids)):
            for rest in product(range(n), repeat=len(free)):
                sites = [None]*len(slots)
                for j, a in zip(ids+free, front+rest):
                    sites[j] = a
                total += value(s)
                cases += 1
        by_front += (-1)**len(s)*F(total, cases)
    assert by_front == exact/count
    return count, different


if __name__ == "__main__":
    for n in (10, 20, 40, 80, 160):
        for N in sorted({n+1, n+n//10}):
            print("n,N,minimum ratio,signed norm", n, N, *one(n, N))
    for n, m in ((8, 2), (12, 3), (16, 4)):
        print("near-half n,m,signed norm", n, m, near(n, m))
    tests = [collision(s, 4) for s in ((0, 1), (0, 0, 1), (0, 1, 2, 3),
                                       (0, 0, 1, 2, 3), (0, 1, 1, 2, 2))]
    print("assignments and order-sensitive controls", *map(sum, zip(*tests)))
