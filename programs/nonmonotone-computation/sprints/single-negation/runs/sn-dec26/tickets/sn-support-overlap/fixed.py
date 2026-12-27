"""Structural checks on the two physical cuts. Only uses the standard library."""
from itertools import product
from math import comb


def check(k):
    words = list(product((0, 1), repeat=k))
    labels = [(c, i, a) for c in "XRZY" for i in range(k) for a in (0, 1)]
    n = len(labels)
    p = 4*k+1
    universe = (1 << n) - 1

    def part(c, u):
        return sum(1 << labels.index((c, i, a)) for i, a in enumerate(u))

    X, R, Z, Y = ({u: part(c, u) for u in words} for c in "XRZY")
    F = {(u, v): X[u] | R[u] | Z[u] | Y[v] for u in words for v in words}
    E = {(u, v): X[u] | R[u] | Y[v] for u in words for v in words if u != v}
    bases = set(F.values()) | set(E.values())
    assert len(bases) == len(F) + len(E)
    minima = {v for v in bases if all(w == v or w & v != w for w in bases)}
    assert minima == {F[u, u] for u in words} | set(E.values())
    assert {v.bit_count() for v in minima} == {3*k, 4*k}

    def f(z):
        return any(z & m == m for m in minima)

    # Test the two mismatch products, including multiple choices of mismatch.
    for u, v in product(words, repeat=2):
        proofs = [j for j in range(k) if u[j] != v[j]]
        assert bool(proofs) == ((u, v) in E)
        for j in proofs:
            for left, right in (("X", "R"), ("R", "Z")):
                leaves = [(left, j, u[j]), (right, j, u[j]), ("Y", j, 1-u[j])]
                for i in range(k):
                    if i != j:
                        leaves.extend([(left, i, u[i]), (right, i, u[i]), ("Y", i, v[i])])
                assert len(set(leaves)) == len(leaves) == 3*k
                assert sum(1 << labels.index(e) for e in leaves) == (
                    part(left, u) | part(right, u) | Y[v])

    B = {}
    for w in words:
        for u, v in E:
            row, col = X[w] | Z[w], R[u] | Z[u] | Y[v]
            t = B[w, u, v] = row | col
            dist = sum(x != y for x, y in zip(w, u))
            assert (row & col).bit_count() == k-dist
            assert t.bit_count() == 4*k+dist
            assert f(t) == (w == u)
            assert t not in minima
            if w == u:
                assert t == F[u, v] and E[u, v] & t == E[u, v]
            else:
                assert t.bit_count() >= p

    a, b = words[:2]
    star = B[a, b, a]
    assert star.bit_count() == p and not f(star)
    assert all(z.bit_count() == 4*k for z in F.values())
    assert all(z.bit_count() == 3*k for z in E.values())

    if k <= 2:
        # The prefix recurrence enumerates exactly the p-element supports.
        D = [{0}] + [set() for _ in range(p)]
        for i in range(n):
            for j in range(p, 0, -1):
                D[j].update(z | (1 << i) for z in D[j-1])
        assert len(D[p]) == comb(n, p) and all(z.bit_count() == p for z in D[p])
        essential = set()
        for z in range(1 << n):
            high = z.bit_count() >= p
            arms = (any(m & z == m for m in F.values()),
                    any(m & z == m for m in E.values()),
                    any(m & z == m for m in B.values()),
                    high and bool(z & (universe ^ star)))
            assert any(arms) == (f(z) or high)
            assert arms[3] == (high and z != star)
            if sum(arms) == 1:
                essential.add(arms.index(True))
        assert essential == set(range(4))

        # All K choices on these tables. Other supports cannot change the test.
        off = list(E)
        for mask in range(1 << len(off)):
            accepted = minima | {F[uv] for i, uv in enumerate(off) if mask >> i & 1}
            left, right = [], {}
            for u in words:
                assert F[u, u] in accepted
                v = next((v for v in words if u != v and F[u, v] in accepted), None)
                if v is None:
                    left.append(u)
                else:
                    right[u] = v
            assert len(left) + len(right) == 2**k
            for u, w in product(left, repeat=2):
                assert (F[w, u] in accepted) == (w == u)
            for u, w in product(right, repeat=2):
                assert (B[w, u, right[u]] in accepted) == (w == u)
        print(k, 1 << n, "inputs,", 1 << len(off), "table choices")
    print(k, len(minima), "minima,", len(B), "second-cut fillings")


if __name__ == "__main__":
    for length in range(1, 5):
        check(length)
