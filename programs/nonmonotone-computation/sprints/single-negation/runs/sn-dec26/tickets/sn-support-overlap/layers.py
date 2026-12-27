"""Checks of the adjacent-layer construction, using no extra inputs."""
from itertools import product


def paired(k):
    return [tuple(x for bit in w for x in (bit, bit))
            for w in product((0, 1), repeat=k//2)]


def check(k):
    words = paired(k)
    n = 8*k
    p = 4*k+1
    universe = (1 << n)-1

    def block(group, u):
        base = "XRZY".index(group)*2*k
        return sum(1 << (base + 2*i + a) for i, a in enumerate(u))

    x, r, z, y = ({u: block(c, u) for u in words} for c in "XRZY")
    F = {(u, v): x[u] | r[u] | z[u] | y[v] for u, v in product(words, repeat=2)}
    E = {(u, v): F[u, v] & ~(3 << (4*k)) for u, v in F if u != v}
    Q = {u: x[u] | z[u] for u in words}
    D = {(u, v): r[u] | z[u] | y[v] for u, v in E}
    zero = words[0]
    special = r[zero] | y[zero] | (2 << (2*k))
    star = Q[words[-1]] | special
    bases = set(E.values()) | {F[u, u] for u in words}
    assert len(bases) == len(F)
    assert all(t.bit_count() == p-2 for t in E.values())
    assert all(t.bit_count() == p-1 for t in F.values())
    assert all(a == b or a & b != a for a, b in product(bases, repeat=2))

    def f(v):
        return any(v & a == a for a in bases)

    assert not f(star) and star.bit_count() == p
    for w in words:
        assert Q[w] & special == 0
        assert (Q[w] | special).bit_count() == p
        assert f(Q[w] | special) == (w == zero)
        for (u, v), col in D.items():
            t = Q[w] | col
            assert t not in bases
            assert f(t) == (u == w)
            if w != u:
                assert t.bit_count() > p
            else:
                assert t == F[u, v] and E[u, v] & t == E[u, v]
    if k == 2:
        # Exact p-subsets meeting the complement of star.
        table = [[set(), set()] for _ in range(p+1)]
        table[0][0].add(0)
        for i in range(n):
            e = 1 << i
            outside = int(not (star & e))
            for j in range(p, 0, -1):
                for bit in (0, 1):
                    for s in table[j-1][bit]:
                        assert not s & e
                        table[j][bit | outside].add(s | e)
        assert table[p][0] == {star}
        high = table[p][1]
        assert high == {v for v in range(1 << n) if v.bit_count() == p and v != star}
        essential = set()
        min_l = set()
        for v in range(1 << n):
            arms = (any(v & a == a for a in F.values()),
                    any(v & a == a for a in E.values()),
                    any(v & a == a for a in Q.values()) and
                    any(v & a == a for a in [*D.values(), special]),
                    v.bit_count() >= p and bool(v & (universe ^ star)))
            assert any(arms) == (f(v) or v.bit_count() >= p)
            if sum(arms) == 1:
                essential.add(arms.index(True))
            if any(arms) and (v in bases or (v.bit_count() == p and not f(v))):
                min_l.add(v)
        assert essential == set(range(4))
        # The only possible repeated labels are on ordinary arm 3 products.
        assert all(Q[w] | t not in min_l for w in words for t in D.values())

    # Diagnostic only. Prefix classes attain the balanced disagreement bound.
    N = len(words)
    for j in range(k//2+1):
        q = 1 << j
        conflict = {F[u, v] for u, v in E if u[:2*j] == v[:2*j]}
        assert len(conflict) == N*N//q - N
    print(n, "labels,", N, "diagonal words,", len(bases), "minima of f")


if __name__ == "__main__":
    for k in range(2, 9, 2):
        check(k)
