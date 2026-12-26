"""Finite checks of the path replacements and the history convention."""

from collections import Counter
from itertools import product
from random import Random


def bits(k):
    return product((0, 1), repeat=k)


def path(ops, sides, value):
    for op, side in zip(ops, sides, strict=True):
        value = value & side if op == 0 else value | side
    return value


def paths():
    extensions = recoveries = 0
    for n in range(1, 9):
        for ops in bits(n):
            for a, b in bits(2):
                # AND-only and OR-only segments need just one of the two bits.
                if all(ops):
                    term = lambda v: a | v
                    sides = [a] * n
                elif not any(ops):
                    term = lambda v: b & v
                    sides = [b] * n
                else:
                    term = lambda v: a | (b & v)
                    sides = [a if op else a | b for op in ops]
                for v in range(2):
                    assert path(ops, sides, v) == term(v)
                    extensions += 1
            for sides in bits(n):
                a, b = (path(ops, sides, v) for v in range(2))
                assert a <= b
                for v in range(2):
                    assert (a | (b & v)) == path(ops, sides, v)
                    recoveries += 1
    return extensions, recoveries


def histories():
    # Enumerate every pair of comparable formal words and positive guard vectors.
    # A single decrease would require a fall with both histories valid.
    tests = 0
    for p in range(5):
        for rows in product(((0, 0), (0, 1), (1, 1)), repeat=2 * p):
            lower, upper = [], []
            for side, outcome in enumerate((lower, upper)):
                u = [r[side] for r in rows[:p]]
                g = [r[side] for r in rows[p:]]
                wires = list(zip(u, g, strict=True))
                conflict = any(a and b for a, b in wires)
                occupied = all(a or b for a, b in wires)
                outcome.extend((u, g, [conflict or (occupied and y) for y in (0, 1)]))
                if all(a != b for a, b in wires):
                    assert outcome[2] == [0, 1]
            for a, b in bits(2):
                if lower[2][a] > upper[2][b]:
                    assert a > b
                    assert lower == upper
                    assert all(x != y for x, y in zip(*lower[:2], strict=True))
                tests += 1
    # Retained guard x, valid history u = not x. Dropping either test
    # permits a decrease even for a constant answer on the valid histories.
    without_conflict = lambda x, u: (x | u) & (1 - (x & u))
    without_occupancy = lambda x, u: (x & u) | (1 - (x | u))
    for x in (0, 1):
        assert without_conflict(x, 1 - x) == 1
        assert without_occupancy(x, 1 - x) == 0
    assert without_conflict(0, 1) > without_conflict(1, 1)
    assert without_occupancy(0, 0) > without_occupancy(0, 1)
    return tests


# Local end-to-end check on a sample of rooted acyclic binary circuits.


def sample(n, d, rand):
    dag = [("x", i) for i in range(n)]
    for i in range(n, n + d):
        if rand.randrange(5) == 0:
            dag.append(("!", rand.randrange(i)))
        else:
            dag.append((rand.choice(["&", "|"]), rand.randrange(i), rand.randrange(i)))
    return dag


def check(dag):
    uses = Counter()
    seen = {len(dag) - 1}
    for i in reversed(range(len(dag))):
        if i not in seen or dag[i][0] == "x":
            continue
        uses.update(dag[i][1:])
        seen.update(dag[i][1:])
    n = sum(dag[i][0] == "x" for i in seen)
    b = sum(dag[i][0] in "&|" for i in seen)
    q = len(seen) - n - b
    if not q:
        return None
    k = b + q - n + 1
    assert k == sum(d - 1 for d in uses.values()) + q
    roots = sorted(
        i for i in seen if uses[i] > 1 or dag[i][0] == "!" or i == len(dag) - 1
    )
    private = {}
    transfers = []
    gates = 0

    # A tagged leaf '#' names a cut wire. Other variables are private.
    # transfers lists the cofactor formulas in E. private gives the indices
    # to OR for each original variable in the reverse map R.
    def raw(t):
        if t[0] == "x":
            return [t[1]]
        assert t[0] in ("&", "|")
        return raw(t[1]) + raw(t[2])

    def expand(i, top=False):
        if i in roots and not top:
            return ("#", i), True
        h, *inp = dag[i]
        if h == "x":
            return dag[i], False
        assert h != "!"
        a, p = expand(inp[0])
        b, r = expand(inp[1])
        return (h, a, b), p or r

    def contains(t):
        return t[0] == "#" or t[0] != "x" and (contains(t[1]) or contains(t[2]))

    def allocation(t, variables):
        pos = len(transfers)
        transfers.append(t)
        for v in variables:
            assert v not in private
            private[v] = (pos,)
        return ("x", pos)

    def pack(t):
        # Descend to a fork or leaf, consuming a maximal path in one step.
        nonlocal gates
        if t[0] == "#":
            return t
        if not contains(t):
            return allocation(t, raw(t))
        ops = []
        while t[0] != "#":
            a, c = t[1:]
            if contains(a) and contains(c):
                break
            if contains(c):
                a, c = c, a
            ops.append((t[0], c))
            t = a
        if t[0] == "#":
            arg = t
        else:
            gates += 1
            arg = (t[0], pack(t[1]), pack(t[2]))
        if not ops:
            return arg

        def side(y):
            for op, r in reversed(ops):
                y = (op, y, r)
            return y

        orVars = [v for op, r in ops if op == "|" for v in raw(r)]
        andVars = [v for op, r in ops if op == "&" for v in raw(r)]
        if andVars:
            gates += 1
            hi = allocation(side(("const", 1)), andVars)
            arg = ("&", hi, arg)
        if orVars:
            gates += 1
            lo = allocation(side(("const", 0)), orVars)
            arg = ("|", lo, arg)
            for v in andVars:
                private[v] += (lo[1],)
        return arg

    core = []
    for i in roots:
        h = dag[i][0]
        if h == "!":
            t, _ = expand(dag[i][1])
            core.append((i, ("!", pack(t))))
        else:
            core.append((i, pack(expand(i, True)[0])))
    assert len(private) == n and len(transfers) <= 9 * k + 1 and gates + q <= 10 * k

    def eval_expr(t, x, flags):
        op, u, *r = t
        if op == "x":
            return x[u]
        if op == "#":
            return flags[u]
        if op == "const":
            return u
        a = eval_expr(u, x, flags)
        if op == "!":
            return 1 - a
        c = eval_expr(r[0], x, flags)
        return a & c if op == "&" else a | c

    def small(y):
        flags = {}
        for i, t in core:
            flags[i] = eval_expr(t, y, flags)
        return flags[roots[-1]]

    def big(x):
        w = {}
        for i in sorted(seen):
            h, j, *r = dag[i]
            if h == "x":
                w[i] = x[j]
            elif h == "!":
                w[i] = 1 - w[j]
            elif h == "&":
                w[i] = w[j] & w[r[0]]
            else:
                w[i] = w[j] | w[r[0]]
        return w[roots[-1]]

    for word in bits(n):
        x = dict(zip(private, word, strict=True))
        y = [eval_expr(t, x, None) for t in transfers]
        assert big(x) == small(y)
    for y in bits(len(transfers)):
        x = {v: int(any(y[j] for j in js)) for v, js in private.items()}
        assert big(x) == small(y)
    return 2**n, 2 ** len(transfers), q


def check_dags():
    rand = Random(672091)
    results = [
        z
        for _ in range(3500)
        if (z := check(sample(rand.randint(1, 8), rand.randint(2, 22), rand)))
    ]
    print(
        "DAGs",
        len(results),
        "input tests",
        sum(x for x, y, q in results),
        "reduced tests",
        sum(y for x, y, q in results),
        "max NOTs",
        max(q for x, y, q in results),
    )


if __name__ == "__main__":
    print("representative, cofactor checks", paths())
    print("history comparisons", histories())
    check_dags()
