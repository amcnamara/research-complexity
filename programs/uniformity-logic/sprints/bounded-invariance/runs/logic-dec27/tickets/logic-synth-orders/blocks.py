"""An ordinary two-name sentence for a finite automaton on F/R events.

The root is a conjunction of universally closed formulas. A child of ex
has one of the two names rebound. All other constructors are Boolean or
atomic. States, sides, and letters occur in generation only.
"""
from functools import cache
from itertools import permutations, product


def size(q):
    return 7 + 3 * max(1, (q - 1).bit_length())


def marks(k, i):
    return {2, 4} | {7 + 3 * j for j in range((k - 7) // 3) if i >> j & 1}


def compile_trace(arcs, initial, finals, *, compare=True):
    """arcs is a nonempty list of (source, side, symbol, target)."""
    assert arcs and all(e[1] in 'FR' and len(e[1]) == 1 for e in arcs)
    k = size(len(arcs))
    nodes = []
    # Names 0 and 1 represent x and y.
    @cache
    def node(op, *args):
        nodes.append((op, args))
        return len(nodes) - 1

    def conj(*fs): return node('and', *fs)
    def disj(*fs): return node('or', *fs)
    def neg(f): return node('not', f)
    def imp(f, g): return disj(neg(f), g)
    def eqv(f, g): return conj(imp(f, g), imp(g, f))
    def ex(z, f): return node('ex', z, f)
    def next_to(i, x, y): return node('S' + str(i), x, y)
    def truth(z): return node('=', z, z)

    def walk(i, d, f, z):
        if not d:
            return f(z)
        w = 1 - z
        edge = next_to(i, z, w) if d > 0 else next_to(i, w, z)
        return ex(w, conj(edge, walk(i, d - (1 if d > 0 else -1), f, w)))

    def first(i, z): return neg(walk(i, -1, truth, z))

    def down(z):
        w = 1 - z
        return ex(w, conj(next_to(1, z, w), next_to(2, w, z)))

    def start(z): return conj(walk(1, 2, down, z), walk(1, 4, down, z))

    @cache
    def code(a, z):
        m = marks(k, a)
        return conj(start(z), *(walk(1, j, down if j in m else
                                      lambda v: neg(down(v)), z) for j in range(k)))

    def choose(ok):
        return lambda z: disj(*(code(i, z) for i, e in enumerate(arcs) if ok(e)))

    def side(s, z):
        return disj(*(walk(1, -j, choose(lambda e: e[1] == s), z) for j in range(k)))

    x, y = 0, 1
    guards = [imp(first(1, x), conj(first(2, x), choose(
        lambda e: e[0] == initial and e[1] == 'F')(x)))]
    content = [choose(lambda _: True)(x)]
    for i in (1, 2):
        content.extend(walk(i, j, lambda v: neg(start(v)), x) for j in range(1, k))
    for a, (_, s, c, q) in enumerate(arcs):
        more = walk(1, k, choose(lambda e: e[0] == q), x)
        if q in finals:
            more = disj(more, neg(walk(1, k, truth, x)))
        if s == 'F':
            step = walk(2, k, choose(lambda e: e[1:3] == ('R', c)), x)
        else:
            step = disj(neg(walk(2, k, truth, x)),
                        walk(2, k, choose(lambda e: e[1] == 'F'), x))
        content.append(imp(code(a, x), conj(more, step, *(
            walk(2, j, lambda v: side(s, v), x) for j in range(k)))))
    guards.append(imp(start(x), conj(*content)))
    root = neg(ex(x, neg(conj(*guards))))
    if compare:
        same = disj(*(conj(side(s, x), side(s, y)) for s in 'FR'))
        pair = imp(conj(node('<1', x, y), same),
                   eqv(node('<2', y, x), conj(next_to(1, x, y), down(x))))
        root = conj(root, neg(ex(x, ex(y, neg(pair)))))
    return nodes, root


def encode(q, events, sequence):
    """sequence permutes the events. The first order is always natural."""
    k = size(q)
    order = []
    for a in sequence:
        cells = list(range(a * k, (a + 1) * k))
        for j in marks(k, events[a]):
            cells[j], cells[j + 1] = cells[j + 1], cells[j]
        order.extend(cells)
    return tuple(order)


def interleave(arcs, events):
    f, r = ([i for i, a in enumerate(events) if arcs[a][1] == s] for s in 'FR')
    assert len(f) == len(r)
    return [a for pair in zip(f, r) for a in pair]


def evaluate(formula, order):
    """Every bit of row i is a y-value for the assignment x=i."""
    n = len(order)
    assert n and sorted(order) == list(range(n))
    mask = (1 << n) - 1
    rows = range(n)
    rank = [0] * n
    for j, i in enumerate(order):
        rank[i] = j
    values = []
    for op, args in formula[0]:
        if op in ('and', 'or'):
            r = [mask if op == 'and' else 0] * n
            for a in args:
                v = values[a]
                if op == 'and':
                    for i in rows:
                        r[i] &= v[i]
                else:
                    for i in rows:
                        r[i] |= v[i]
        elif op == 'not':
            r = [mask ^ s for s in values[args[0]]]
        elif op == 'ex':
            z, a = args
            if z == 0:
                total = 0
                for s in values[a]:
                    total |= s
                r = [total] * n
            else:
                assert z == 1
                r = [mask if s else 0 for s in values[a]]
        else:
            x, y = args
            assert x in (0, 1) and y in (0, 1)
            assert op in ('=', '<1', '<2', 'S1', 'S2')
            table = rows if op[-1] != '2' else rank
            r = []
            for i in rows:
                line = 0
                for j in rows:
                    a, b = table[(i, j)[x]], table[(i, j)[y]]
                    yes = a == b if op == '=' else a < b if op[0] == '<' else a + 1 == b
                    if yes:
                        line |= 1 << j
                r.append(line)
        values.append(r)
    out = values[formula[1]]
    assert out in ([0] * n, [mask] * n)
    return out[0] != 0


def erase(order, point):
    return tuple(v - (v > point) for v in order if v != point)


def check():
    # Every event sequence beginning in F is allowed by the underlying DFA.
    arcs = [(0, s, a, 0) for s in 'FR' for a in 'ab']
    full, weak = (compile_trace(arcs, 0, {0}, compare=b) for b in (True, False))
    q = len(arcs)
    k = size(q)
    assert k == 13
    assert not evaluate(full, (0,))
    # Every choice of four projected letters and both permutations of rear events.
    trials = good = forged = 0
    for letters in product(range(2), repeat=4):
        events = (*letters[:2], 2 + letters[2], 2 + letters[3])
        for r, s in permutations((2, 3)):
            order = encode(q, events, (0, r, 1, s))
            same = letters[0] == letters[r] and letters[1] == letters[s]
            assert evaluate(weak, order) == same
            ok = evaluate(full, order)
            assert ok == (same and r == 2)
            good += ok
            forged += same and letters[:2] != letters[2:]
            trials += 1
    # Additional DFA checks, including a noninitial first and a nonfinal last.
    path = [(0, 'F', 'a', 1), (1, 'R', 'a', 2),
            (2, 'F', 'a', 3), (3, 'R', 'a', 4)]
    formula = compile_trace(path, 0, {4})
    events = (0, 1, 2, 3)
    base = encode(q, events, range(4))
    assert evaluate(formula, base)
    assert not evaluate(formula, encode(q, (0, 1), range(2)))
    assert not evaluate(formula, encode(q, (2, 3), range(2)))
    assert not evaluate(formula, encode(q, (0, 3), range(2)))
    for i in range(len(base)):
        assert not evaluate(formula, erase(base, i))
        if i:
            a = list(base)
            a[i - 1], a[i] = a[i], a[i - 1]
            assert not evaluate(formula, tuple(a))
    # Split the two front blocks by exchanging silent final offsets. An
    # anchor-only side-order test misses this change. No D-bit changes.
    a = list(base)
    i, j = k - 1, 3 * k - 1
    a[i], a[j] = a[j], a[i]
    assert evaluate(compile_trace(path, 0, {4}, compare=False), tuple(a))
    assert not evaluate(formula, tuple(a))
    # All block permutations on a trace with a nontrivial equal projection.
    events = (0, 1, 2, 3)
    hits = [perm for perm in permutations(range(4))
            if evaluate(full, encode(q, events, perm))]
    assert hits == [tuple(interleave(arcs, events))]
    # Every pair of adjacent codes, including out-of-order blocks.
    patterns = 0
    for q in range(1, 18):
        k = size(q)
        for e in product(range(q), repeat=2):
            for perm in ((0, 1), (1, 0)):
                w = encode(q, e, perm)
                d = {x for x, y in zip(w[1:], w) if y == x + 1}
                assert d == marks(k, e[0]) | {x + k for x in marks(k, e[1])}
                assert [i for i in range(2*k) if {i+2, i+4} <= d] == [0, k]
                patterns += 1
    print(f"syntax nodes {len(full[0])}, paired words {trials}, exact {good}, "
          f"false matches without comparison {forged}, all permutations {len(hits)}/24, "
          f"cuts {len(base)}, flips {len(base)-1}, marker contexts {patterns}")


if __name__ == '__main__':
    check()
