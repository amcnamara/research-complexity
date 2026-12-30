"""Small exhaustive tests for the block face, its order facets and sorted support."""
from itertools import combinations, permutations, product
from math import factorial


def bits(n):
    return product((0, 1), repeat=n)


def rows(r, m):
    return tuple((i, j, a) for i, j in combinations(range(r), 2) for a in range(m))


def check_face(r, m):
    width = m.bit_length()
    groups = range(r)
    n = r * (m + width + 2)
    table = rows(r, m)
    seen = set()
    for word in bits(n):
        y, z = word[:r], word[r:2*r]
        if sum(y) != 1 or sum(z) != 1 or y.index(1) >= z.index(1):
            continue  # exactly the zeros of the first three nonnegative penalties
        x = [word[2*r+i*m:2*r+(i+1)*m] for i in groups]
        u = [word[n-(r-i)*width:n-(r-i-1)*width] for i in groups]
        s = [sum(block) for block in x]
        if any((1-z[i])*sum(u[i]) or s[i] != y[i]+sum(2**b*v for b,v in enumerate(u[i]))
               for i in groups):
            continue
        h = sum(k*k for k in s)-1
        q = tuple(x[i][a]*b for i,j,a in table for b in x[j])
        seen.add((q,h))
    expected = {(tuple(v if i == j else 0 for i in table for v in payload), sum(payload)**2)
                for j in table for payload in bits(m)}
    assert seen == expected
    print(n, "bits,", len(seen), "distinct images")


def check_orders(r, m):
    size = len(rows(r, m))
    orders = list(permutations(range(m)))
    seen = set()
    for family in product(orders, repeat=size):
        wins = []
        for i, order in enumerate(family):
            for x in bits(m):
                gap = sum((2*k+1)*x[a] for k,a in enumerate(order))-sum(x)**2
                assert gap >= 0
                if gap == 0 and any(x):
                    wins.append((i,x))
        assert len(wins) == m*size
        seen.add(tuple(wins))
    assert len(seen) == factorial(m)**size
    print(r, m, len(seen), "distinct facets")


def check_prices(m):
    for w in product(range(-2, 3), repeat=m):
        sorted_w = sorted(w, reverse=True)
        for c in range(-2, 3):
            direct = max(sum(a*b for a,b in zip(w,x))+c*sum(x)**2 for x in bits(m))
            assert direct == max(sum(sorted_w[:k])+c*k*k for k in range(m+1))
    print(5**(m+1), "row prices")


if __name__ == "__main__":
    check_face(2, 3)
    check_face(3, 2)
    check_orders(3, 2)
    check_orders(2, 3)
    check_prices(5)
