"""Exact restrictions, symmetric coefficients, and small unsigned controls."""
from fractions import Fraction
from itertools import combinations, product
from math import comb
from faces import empty, inspect


def subs(items):
    for i in range(len(items)+1):
        for sub in combinations(items, i):
            yield frozenset(sub)


def weight(n, k):
    return (-1)**k*2**(n-k)


def restrictions():
    # Test every consistent transcript in an eight-element universe on up to
    # three addresses. Include cases where no positive completion is possible.
    world = frozenset(range(8))
    num = 0
    for n in (1, 2, 3, 4):
        tops = [s for s in subs(world) if len(s) == n]
        parts = [(a, [(b, weight(n, len(b))) for b in subs(a)]) for a in tops]
        for touched in subs(world):
            if len(touched) > 3:
                continue
            for u in subs(touched):
                v = touched-u
                raw = active = 0
                for a, pieces in parts:
                    t = sum(w for b, w in pieces if u <= b and not b & v)
                    assert t == (0 if not u <= a else (-1)**len(u)*2**len(v & a))
                    raw += abs(t)
                    active += int(u <= a and not v & a)
                    num += 1
                e = Fraction(n*len(touched), len(world)-n)
                if e < 1:
                    assert (1-e)**2*raw <= active
    print("fixed transcript restrictions", num)


def coefficients(values):
    v = [x ^ values[0] for x in values]
    return [0]+[3*sum((-1)**(j-i)*comb(j, i)*v[i] for i in range(j+1))
                + (-1)**j for j in range(1, len(values))]


def layout(start, pairs):
    # Geometry for the general predicate, using a compact list of the
    # active pairs for inspection. Inserting blank slots just adds space.
    board = empty(1+len(pairs)//8)
    w = len(board)-1
    if start:
        board[1][w] = 0
    for i, direction in enumerate(pairs):
        z = int(direction > 0)
        board[4*i+4][w], board[4*i+5][w] = z, 1-z
    faces, boxes, _ = inspect(board)
    address = (w, 0, 1) if start else (w-1, 0, 0)
    assert faces[address] == 1
    assert len(faces) == 1+2*len(pairs)
    assert boxes[2, 0] == start+sum(pairs)


def predicates():
    trials = boards = 0
    for n in range(10):
        worst = 0
        for values in product((0, 1), repeat=n+1):
            coeff = coefficients(values)
            for j, a in enumerate(coeff[1:], 1):
                assert abs(a) <= 3*2**(j-1)-1
            for k in range(n+1):
                active = [comb(k, i)*coeff[i]*(-1)**values[0] for i in range(k+1)]
                d = values[0]+sum(active)
                f = 1+2*sum(map(abs, active))
                assert d == (values[0] if not k else 3*values[k]-1)
                assert f <= 3**(k+1)-2**(k+1)
                worst = max(worst, f)
                if n <= 2:
                    layout(values[0], [1 if a > 0 else -1 for a in active
                                       for _ in range(abs(a))])
                    boards += 1
                trials += 1
        assert worst == 3**(n+1)-2**(n+1)
    print("predicate and layer checks", trials, "compact boards", boards)


def prices():
    for n in range(41):
        f = sum(comb(n, k)*weight(n, k)*(1-2*(3*(k % 2)-int(k > 0)))
                for k in range(n+1))
        assert f == 3**(n+1)-2**(n+1)
        assert sum(comb(n, k)*2**(k-1) for k in range(1, n+1)) == (3**n-1)//2
        assert sum(comb(n, k)*abs(weight(n, k)) for k in range(n+1)) == 3**n
        for a in range(-2, 4):
            for c in (0, 1):
                assert sum(comb(n, k)*weight(n, k)*(c if k else a)
                           for k in range(n+1)) == c+2**n*(a-c)
    print("cost identities through n = 40")


if __name__ == "__main__":
    restrictions()
    predicates()
    prices()
