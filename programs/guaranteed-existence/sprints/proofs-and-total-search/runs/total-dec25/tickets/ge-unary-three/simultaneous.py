"""Check simultaneous upper-bound transfer to exactly four occurrences."""
from collections import Counter, deque
from itertools import combinations

from four import Regular
from split import Pool, bits, check_one, consistent, lift, needs, occurrence


class Resolution:
    """Clauses stored as falsifying words. Only weakening and resolution allowed."""
    def __init__(self, clauses):
        self.known = set(map(frozenset, clauses))
        self.steps = 0
        self.width = 3

    def add(self, u):
        assert consistent(u)
        self.known.add(u)
        self.steps += 1
        self.width = max(self.width, len(u))
        return u

    def weaken(self, u, target):
        s, t = frozenset(u), frozenset(target)
        assert s in self.known and s <= t
        return self.add(t)

    def resolve(self, first, second):
        u, v = frozenset(first), frozenset(second)
        assert u in self.known and v in self.known
        pivot, = u.intersection(-j for j in v)
        return self.add((u-{pivot}) | (v-{-pivot}))

    def implication(self, group):
        a, b, c, d, e, f, g = group
        r = self.resolve
        unit = r(r(r(r(d, e), c), b), r(f, g))
        assert len(unit) == 1
        assert r(unit, a) == frozenset(a[:2])

    def collapse(self, variables, leaves):
        row = list(leaves)
        for i in reversed(variables):
            assert len(row) % 2 == 0
            assert all(i in a or -i in a for a in row)
            row = [self.resolve(a, b) for a, b in zip(row[::2], row[1::2])]
        result, = row
        return result


def translate(reg):
    proofer = Resolution(reg.clauses)
    edges = {}
    for path in reg.triangles.values():
        for triangle in path:
            for g in triangle:
                proofer.implication(g)
                u, nv, _ = g[0]
                edges.setdefault(u, []).append(-nv)

    def along(x, y):
        pending = deque([x])
        seen = {x}
        while pending:
            u = pending.popleft()
            for v in edges[u]:
                if v in seen:
                    continue
                seen.add(v)
                if u != x:
                    proofer.resolve((x, -u), (u, -v))
                if v == y:
                    return x, -y
                pending.append(v)
        raise AssertionError("missing implication path")

    # The first clauses in the regularized instance are the copied originals.
    for base, copied in zip(reg.base, reg.clauses):
        current = frozenset(copied)
        for old, new in zip(base, copied):
            if old == new:
                continue
            arrow = along(old, new) if old > 0 else along(-new, -old)
            current = proofer.resolve(current, arrow)
        assert current == frozenset(base)
    it = iter(reg.base)
    for old, _, refinements, _ in reg.blocks:
        row = [next(it) for _ in refinements]
        if len(old) == 3:  # padded unit lift
            if old[-1] > 0:
                assert proofer.resolve(old, old[:-1]+(-old[-1],)) == frozenset(old[:-1])
            continue
        current = row[0]
        for other in row[1:]:
            current = proofer.resolve(current, other)
        assert current == frozenset(old)
    assert next(it, None) is None
    return proofer


def pyramid(n):
    vertices = {}
    raw = []
    for length in range(n):
        for i in range(n-length):
            j = i+length
            v = len(vertices)+1
            vertices[i, j] = v
            raw.append(((-v,) if i == j else
                        (vertices[i, j-1], vertices[i+1, j], -v), 1))
    top = len(vertices)
    raw.append(((top,), 1))
    assert max(occurrence(c for c, _ in raw).values()) <= 3
    reg = Regular(raw, top)
    proof = translate(reg)
    for word, _ in raw[:-1]:
        if len(word) == 1:
            continue
        a, b, nv = word
        parents = [2*a-1, 2*a, 2*b-1, 2*b]
        for target in lift((nv,)):
            leaves = []
            for choice in bits(4):
                fixed = tuple(needs(i, c) for i, c in zip(parents, choice))
                full = target + fixed
                if choice[0] == choice[1]:
                    base = fixed[:2]
                elif choice[2] == choice[3]:
                    base = fixed[2:]
                else:
                    base = full
                leaves.append(proof.weaken(base, full))
            assert proof.collapse(parents, leaves) == frozenset(target)
    apex = (2*top-1, 2*top)
    assert proof.collapse(apex, [tuple(needs(i, c) for i, c in zip(apex, z))
                                 for z in bits(2)]) == frozenset()
    assert proof.width == 6
    print("pyramid n, variables, steps incl. weakenings, width",
          n, reg.pool.last, proof.steps, proof.width)


def optional_link(n):
    pool = Pool()
    active = pool.fresh(n)
    L = [(True, *pool.fresh(n-1), False) for _ in range(n+1)]
    R = [(v, *pool.fresh(n), False) for v in active]
    terms = []

    def forbid(row, assignment, multiplier):
        if any(type(i) is bool and i != b for i, b in zip(row, assignment)):
            return
        terms.append((tuple(needs(i, b) for i, b in zip(row, assignment)
                            if type(i) is not bool), multiplier))

    for rows, sign in ((L, -1), (R, 1)):
        for row in rows:
            for pair in zip(row, row[1:]):
                forbid(pair, (0, 1), sign)
    for i, x in enumerate(L):
        for j, y in enumerate(R):
            for a, b, c, d in bits(4):
                sign = (a > b)-(c > d)
                if sign:
                    forbid(x[j:j+2]+y[i:i+2], (a, b, c, d), sign)
    slack = [((-v,), -1) for v in active]
    check_one(terms+slack)
    assert max(occurrence(c for c, _ in terms).values()) <= 21
    reg = Regular(terms, pool.last)
    assert Counter(reg.pushed()) == Counter(map(frozenset, reg.base))
    if n == 1:
        # Check after placing all negative coefficients on the slack side.
        proof = list(reg.proof())
        nonnegative = [(u, c) for u, c in proof if c > 0]
        sources = set(map(frozenset, reg.clauses))
        assert all(any(frozenset(s) in sources for s in combinations(u, 3))
                   for u, _ in nonnegative)
        conical = [(u, -c) for u, c in proof if c < 0]
        conical += [(u, 1) for v, _ in slack for u in lift(v)]
        assert all(c > 0 and len(u) <= 15 for u, c in nonnegative+conical)
        check_one(nonnegative+[(u, -c) for u, c in conical])
        print("optional regular n, positive units, slack units", n,
              sum(c for _, c in nonnegative), sum(c for _, c in conical))
    else:
        print("optional raw expansion and full projection", n, reg.pool.last)


if __name__ == "__main__":
    for size in (2, 3, 4):
        pyramid(size)
    for size in (1, 2):
        optional_link(size)
