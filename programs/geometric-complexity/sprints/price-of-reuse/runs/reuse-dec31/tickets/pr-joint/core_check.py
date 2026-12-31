"""Small incidence gadget, actual raw payments multiplied by 2*N0."""
from collections import Counter
from itertools import combinations, permutations, product

d, m, t, r = 8, 3, 3, 4
n = d + m + t*r
U = (1 << r) - 1
K = 2*d + 2*U + 1
M = 3*t*(d*K + 2*(d+U+1)**2)
scale = n**9
J = range(3)
pairs = list(combinations(J, 2))
z, w = 3, 4
tails = range(1 << (d-5))
words = [sum(1 << i for i in X)
         for k in range(3) for X in combinations(range(d), k)]
N = len(words)
unit = 2*N
sources = list(product(range(t), range(m)))


def bit(A, i):
    return (A >> i) & 1


def masks(tail, pair):
    end = (tail << 5) | (1 << w)
    return end | (1 << z) | sum(1 << i for i in pair), end


def start(h, order, j, A):
    # Local multipliers, with factor 2 absorbed on this side.
    k = order.index(j)
    coeff = {order[a]: 3**(k-a) for a in range(k+1)}
    c2 = sum(coeff.values())
    row = {}
    for i in range(d):
        if not bit(A, i):
            continue
        row["box", h, i] = M*c2
        row["current", h, i] = (M-K)*c2
        for v in range(d):
            row["data", i, v, bit(A, v)] = c2
        row["code", i] = c2
        row["register", h, i] = 2*c2
        for y, a in coeff.items():
            row["payload", i, y] = a
    return row, c2


def end_column(h, V):
    # End data vary over all sets of size at most two. Registers match V.
    right = {}
    for i in range(d):
        if bit(V, i):
            continue
        right["box", h, i] = N
        right["current", h, i] = scale*N
        for v in range(d):
            for e in (0, 1):
                right["data", i, v, e] = scale*sum(1 + e*bit(X, i)*bit(X, v) for X in words)
        right["code", i] = scale*sum(d + bit(X, i)*(X & V).bit_count() for X in words)
        right["register", h, i] = scale*sum(U - bit(X, i)*(X & V).bit_count() for X in words)
        for y in range(m):
            right["payload", i, y] = scale*sum(1 + bit(X, i) for X in words)
    return right


def main():
    tested = 0
    supports = []
    for order0 in permutations(range(m)):
        loads = {src: Counter() for src in sources}
        for h, j in sources:
            order = order0[h:] + order0[:h]
            for tail in tails:
                available = set()
                for pair in pairs:
                    A, V = masks(tail, pair)
                    assert not bit(V, z) and bit(A, z) and bit(A, w) and bit(V, w)
                    # End mark: the probe has register one and payload e_j.
                    for b in (A, V):
                        q = bit(b, z) - 1
                        gaps = [q*(q+1)//2 - q*int(y == j) for y in order]
                        assert gaps == [int(b == V and y == j) for y in order]
                    row, c2 = start(h, order, j, A)
                    col = end_column(h, V)
                    Y = {i: row[i]*col[i] for i in row.keys() & col.keys()}
                    assert min(Y.values()) >= unit
                    # Direct support gap for 2q + word with general scale.
                    u = [(X & A).bit_count() - (X & V).bit_count() for X in words]
                    expected = ((1+scale)*M*c2*(A ^ V).bit_count()*N
                                + scale*c2*sum(q*(q+1) for q in u))
                    assert sum(Y.values()) == expected
                    for i, v in pairs:
                        assert Y.get(("data", i, v, 1), 0) == (
                            scale*c2*(N+1) if pair == (i, v) else 0)
                    available.update(Y)
                    tested += 1
                # At most one alternative per block for each tested recipient.
                loads[h, j].update(available)
        tags = set().union(*(set(row) for row in loads.values()))
        assert all(sum(row[tag] >= len(tails)//2 for row in loads.values()) >= min(t, m)
                   for tag in tags)
        supports.append(len(tags))
    # Independent small cut check with all choices of X and active sources.
    checks = 0
    for X, S in product(range(64), repeat=2):
        for cap, quota, width in product(range(1, 4), range(1, 5), range(1, 9)):
            if quota*(6-X.bit_count()) <= cap*width <= quota*(S.bit_count()-cap):
                assert (X & S).bit_count() >= cap
                checks += 1
    print("Raw alternatives:", tested, "active tag counts:", supports, "cut tests:", checks)


if __name__ == "__main__":
    main()
