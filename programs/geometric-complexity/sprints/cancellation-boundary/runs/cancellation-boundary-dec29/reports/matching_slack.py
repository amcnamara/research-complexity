"""Finite slack checks on matching examples with fractional columns and rows."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def pairings(vertices):
    if not vertices:
        yield ()
        return
    v = vertices[0]
    for i, u in enumerate(vertices[1:], start=1):
        for rest in pairings(vertices[1:i] + vertices[i+1:]):
            yield ((v, u), *rest)


def cut(mask, e):
    x, y = e
    return ((mask >> x) ^ (mask >> y)) & 1


def odd_rows(n):
    return [i for i in range(1 << n) if i.bit_count() % 2]


def vertices(n):
    rows = odd_rows(n)
    found = Counter()
    for matching in pairings(tuple(range(n))):
        for row in rows:
            k = sum(cut(row, e) for e in matching)
            h = k*(k-1)//2
            assert k % 2 and k-1 <= h and 4*h <= n*(k-1)
            found[k] += 1
    return found


def mixed(n):
    cols = list(pairings(tuple(range(n))))
    pairs = list(combinations(combinations(range(n), 2), 2))
    rows = odd_rows(n)
    # Coefficients are deliberately not normalized. Zero includes the cone tip.
    values = []
    for s in range(6):
        x = {p: F((i*s + s*s) % 13, s+3) for i,p in enumerate(cols)}
        x = {p: w for p,w in x.items() if w}
        atom = Counter()
        for p, w in x.items():
            for pair in combinations(p, 2):
                atom[pair] += w
        for t in range(6):
            y = {q: F((q*t + 3*t) % 11, t+1) for q in rows}
            y = {q: w for q,w in y.items() if w}
            # Compute the two sides of the factored pairing separately.
            dual = {p: sum(w for q,w in y.items() if all(cut(q,e) for e in p))
                    for p in pairs}
            joined = sum(atom[p]*dual[p] for p in pairs)
            by_rows = sum(b*sum(w*(sum(cut(q,e) for e in p)-1)
                                for p,w in x.items()) for q,b in y.items())
            assert by_rows <= joined and 4*joined <= n*by_rows
            values.append((by_rows, joined))
    assert any(z != h for z,h in values)
    return len(values)


def false_pair():
    # Each matching crosses {0,1,2} only once. Their two-edge marginal
    # product is positive although the joint probability vanishes.
    rows = [((0,3), (1,2), (4,5)), ((0,2), (1,4), (3,5))]
    u, v = (0,3), (1,4)
    assert all(sum(cut(7,e) for e in p) == 1 for p in rows)
    marginal = lambda e: F(sum(e in p for p in rows), 2)
    assert marginal(u)*marginal(v) == F(1,4)
    assert not any(u in p and v in p for p in rows)
    return marginal(u)*marginal(v)


def terminal():
    # Check the constants for the two promises on a fixed range.
    count = 0
    for n, D in product(range(3, 200), range(1, 35)):
        E = 2 + 4*n + 2*n*n
        T = 8*D*E
        error = F(E,T)
        assert F(1,2)*(1-error) - D*error >= F(5,16)
        assert D*(1+error) <= F(9,8)*D
        count += 1
    return count


if __name__ == "__main__":
    for size in (4, 6, 8, 10):
        hist = vertices(size)
        print("vertices", size, sum(hist.values()), sorted(hist.items()))
    print("fractional and dual mixtures", mixed(6)+mixed(8))
    print("false product of edge marginals", false_pair())
    print("terminal constants", terminal())
