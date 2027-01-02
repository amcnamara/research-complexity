"""Small exact checks of the outside history construction. No input law
is used to choose or compress the list. Laws below are replay oracles only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product


def coordinates(k):
    return [frozenset(t) for j in (0, 1, 2) for t in combinations(range(k), j)]


def relation(rows):
    pivots = {}
    for i, (_, _, col, _) in enumerate(rows):
        z = {j: v for j, v in enumerate(col) if v}
        h = {i: F(1)}
        while z:
            j = min(z)
            if j not in pivots:
                pivots[j] = z, h
                break
            old, expr = pivots[j]
            scale = z[j]/old[j]
            for buf, terms in ((z, old), (h, expr)):
                for key, val in terms.items():
                    buf[key] = buf.get(key, 0)-scale*val
                    if not buf[key]:
                        del buf[key]
        else:
            return h
    return {}


def summary(rows):
    return tuple(sum(w*col[i] for _, _, col, w in rows) for i in range(len(rows[0][2])))


def compress(rows, dim):
    merged = {}
    for outside, path, col, w in rows:
        key = (outside, col)
        if key in merged:
            merged[key][-1] += w
        else:
            merged[key] = [outside, path, col, w]
    rows = list(merged.values())
    cuts = 0
    while len(rows) > dim:
        h = relation(rows[:dim+1])
        step = min(rows[i][-1]/v for i, v in h.items() if v > 0)
        for i, v in h.items():
            rows[i][-1] -= step*v
        assert all(row[-1] >= 0 for row in rows)
        rows = [row for row in rows if row[-1]]
        cuts += 1
    return rows, cuts


def generate(U, steps, J):
    rows = [(frozenset(), (), (F(1),)*len(J), F(1))]
    cuts = 0
    for R, h in steps:
        new = []
        for W, history, c, p in rows:
            O = R-U-W
            D = len(R)-h
            a = D-len(O)
            assert 0 <= a <= D and D > 0
            for v in sorted(O):
                coeff = tuple(b if v not in S else F(0) for S, b in zip(J, c))
                new.append((W | {v}, history+(v,), coeff, p/D))
            if a:
                coeff = tuple(b*F(max(a-len(S & R & U), 0), a)
                              for S, b in zip(J, c))
                new.append((W, history+(None,), coeff, p*a/D))
        before = summary(new)
        rows, n = compress(new, len(J))
        assert before == summary(rows) and before[0] == 1
        cuts += n
    return rows, cuts


def expand(law, steps, U, path=None):
    for i, (R, h) in enumerate(steps):
        after = defaultdict(F)
        for A, w in law.items():
            assert len(R & A) == h
            available = R-A
            if path is not None:
                available = available & (U if path[i] is None else {path[i]})
            assert available
            for v in available:
                after[A | {v}] += w/len(available)
        law = after
    return law


def miss(law, J):
    return [sum(p for A, p in law.items() if not (S & A)) for S in J]


def replay(k, U, steps, laws):
    J = coordinates(k)
    rows, n = generate(U, steps, J)
    for law in laws:
        orig = miss(law, J)
        baseline = miss(expand(law, steps, U), J)
        assert [a*b for a, b in zip(orig, summary(rows))] == baseline
        for W, path, c, _ in rows:
            new = expand(law, steps, U, path)
            assert miss(new, J) == [a*b for a, b in zip(orig, c)]
            assert set().union(*new) == U | W
            for i in U:
                assert sum(w for A, w in new.items() if i in A) >= sum(
                    w for A, w in law.items() if i in A)
    print("steps, laws, coordinates, histories, deletions", len(steps), len(laws), len(J), len(rows), n)
    return n


if __name__ == "__main__":
    # Three equal-pair laws, one known support. Later regions contain earlier ones.
    U = frozenset(range(6))
    laws = [{frozenset(2*i+x for i, x in enumerate(t)): F(1, 4)
             for t in product(range(2), repeat=3) if sum(t) % 2 == b} for b in (0, 1)]
    assert miss(laws[0], coordinates(6)) == miss(laws[1], coordinates(6))
    laws.append({a: v/2 for law in laws for a, v in law.items()})
    replay(10, U, [(frozenset((0, 1, 6, 7)), 1), (frozenset((2, 3, 8)), 1),
                   (frozenset(range(10)), 5)], laws)
    # A boundary with no inside choice, then no outside choice.
    replay(4, frozenset((0, 1)), [(frozenset((2,)), 0), (frozenset((0, 1)), 1)],
           [{frozenset((i,)): F(1, 2) for i in (0, 1)}])
    assert replay(10, frozenset((0, 1)), [(frozenset(range(10)), h) for h in (1, 2, 3)],
                  [{frozenset((0,)): F(1, 3), frozenset((1,)): F(2, 3)}]) > 0
    # If the hit count varies, seeing the outside addition can bias the old law.
    assert F(1, 2)*F(1, 2)/(F(1, 2)+F(1, 4)) == F(1, 3) < F(1, 2)
