"""Check the final binary tables on unrestricted pairs of words (Z3 CLI).
Only the three fixed synthetic fixtures below are used.
"""
from collections import Counter
from itertools import combinations, pairwise, product
from operator import and_, or_, xor, eq
import subprocess


def minus(a, b):
    return a and not b


def nor(a, b):
    return not (a or b)


class Fixture:
    """Two-input gate list with independent, explicit lists of legal words and links."""

    def __init__(self, width):
        self.w = width
        self.depth = [0] * width
        self.gates = {}

    def op(self, fn, i, j):
        k = len(self.depth)
        self.gates[k] = fn, i, j
        self.depth.append(1 + max(self.depth[i], self.depth[j]))
        return k

    def trace(self, word):
        a = list(word)
        for fn, i, j in self.gates.values():
            a.append(int(fn(a[i], a[j])))
        return a

    def validate(self):
        assert len(set(self.legal)) == len(self.legal)
        for x in product((0, 1), repeat=self.w):
            t = self.trace(x)
            assert (not any(t[k] for k in self.bad)) == (x in self.legal)
            if x not in self.legal:
                continue
            assert t[self.zero] == (not any(x))
            for port, pins, pos in ((self.out, self.f, 0), (self.inc, self.g, 1)):
                targets = [e[1-pos] for e in self.links if e[pos] == x]
                assert targets == ([tuple(t[k] for k in pins)] if t[port] else [])


def composed():
    # Original one-bit S=1, P=0, L=1. Trace A(x) has one layer above
    # the input: S, P, O=Z, masked label, unused XOR of repeated pins.
    # The reference uses unshifted trace prefixes and then translates H(0).
    def trace(x, j=1):
        return (x if j >= 0 else 0,) + ((1, 0, 1-x, x, 0) if j == 1 else (0,)*5)

    def word(f, r, j, left, right):
        return (f, r, int(j >= 0), int(j == 1)) + tuple(map(xor, left, trace(0))) + right

    N = Fixture(16)
    N.label, N.project = 8, [4]
    blank = (0,)*6
    path = [word(0, 0, -1, trace(0), blank)]
    path += [word(1, 0, j, trace(0), trace(1, j)) for j in (-1, 0, 1)]
    path += [word(0, 1, j, trace(0, j), trace(1)) for j in (1, 0, -1)]
    path += [word(0, 0, -1, trace(1), blank)]
    N.legal, N.links = path, list(pairwise(path))
    N.answers = [(path[-1], (1,), 1, "sink")]

    # Direct local equations on the translated layout. Positions 0,1
    # are tags, 2,3 are clock bits and 4 is the left input.
    g = N.op
    f, r, c, d, x = range(5)
    lo, hi = g(xor, x, x), g(eq, x, x)

    def data(f, r, c, d, x):
        home_one = g(and_, g(nor, f, r), x)
        erased = g(minus, r, d)
        full = g(or_, r, g(and_, f, d))
        return [home_one, erased, lo, g(or_, home_one, erased), home_one, lo,
                g(or_, r, g(and_, f, c)), full, lo, lo, full, lo]

    N.bad = [g(and_, f, r), g(minus, d, c), g(and_, g(nor, f, r), c)]
    N.bad += [g(xor, j, k) for j, k in enumerate(data(f, r, c, d, x), 4)]
    N.inc = g(or_, g(or_, f, r), x)
    N.zero = g(nor, N.inc, N.inc)
    N.out = g(or_, g(or_, f, r), g(nor, x, x))
    forward = [g(or_, N.zero, g(minus, f, d)), g(or_, g(and_, f, d), g(and_, r, c)),
               g(or_, f, g(and_, r, d)), g(and_, f, c)]
    reverse = [g(or_, g(and_, r, d), g(and_, f, c)),
               g(or_, g(and_, g(nor, f, r), x), g(minus, r, d)),
               g(or_, r, g(and_, f, d)), g(and_, r, c)]
    N.f = forward + data(*forward, hi)
    N.g = reverse + data(*reverse, lo)
    return N


def small(mixed):
    # Standalone interfaces. The third coordinate carries the masked label.
    N = Fixture(3)
    g = N.op
    h, l, label = range(3)
    N.label, N.project = label, [h, l]
    zero, one = g(xor, l, l), g(eq, h, h)
    N.zero, N.out = g(nor, h, l), g(nor, l, l)
    if mixed:
        a, b, c, d = N.legal = [(0,0,0), (0,1,1), (1,0,0), (1,1,0)]
        N.links = [(a,b), (c,d)]
        N.answers = [(b,(0,1),1,"sink"), (c,(1,0),0,"source"), (d,(1,1),0,"sink")]
        N.inc = l
        N.f, N.g = [h, one, g(nor, h, h)], [h, zero, zero]
        N.bad = [g(xor, label, g(minus, l, h))]
    else:
        a, b, c, d = N.legal = [(0,0,0), (0,1,0), (1,0,1), (1,1,1)]
        N.links, N.answers = [(a,b), (c,c)], [(b,(0,1),0,"sink")]
        N.inc = g(xor, h, l)
        N.f, N.g = [h, g(nor, h, h), h], [h, zero, h]
        N.bad = [g(xor, label, h)]
    return N


def fixture_tables(N):
    """Order the slots on a ring. Every slot stores its full side first."""
    N.validate()
    mask = N.trace((0,)*N.w)
    d = max(N.depth)
    size = 2*d + 5
    ring = range(size)  # B at 0, then ascending T and descending E
    middle = {d+2, d+3}
    cap = lambda k: min(k, size-k) - 2
    # Fresh coordinates. Full and partial register roles swap at the middle.
    U, z = "source", "marker"
    act = list(range(size))
    regs = {(k, partial, j) for k in ring for j, level in enumerate(N.depth)
            for partial in (False, True) if not partial or level <= cap(k)}
    full = lambda k, j: (k, False, j)
    lead = [full(0, i) for i in [N.label, *N.project]]
    names = lead + [U, z] + act + sorted(regs - set(lead))
    faults = [(and_, i, j) for i, j in combinations([U] + act, 2)]
    faults += [(minus, key, key[0]) for key in sorted(regs)] + [(minus, z, 0)]
    faults += [(and_, k, full(k, j)) for k in ring for j in N.bad]
    faults += [(and_, k, full(k, N.out)) if k <= d+2 else (minus, k, full(k, N.inc))
               for k in range(1, size)]
    faults.append((and_, z, full(0, N.zero)))
    names += [(i, j) for i in range(len(faults)) for j in range(3)]
    index = {v: i for i, v in enumerate(names)}
    assert len(index) == len(names)

    def rows(back):
        # Build actual four-entry rows, including the source translation.
        table = [None]*len(names)

        def put(dst, fn, i, j):
            assert table[index[dst]] is None
            vals = tuple(int(fn(a ^ (i == U), b ^ (j == U))) ^ (dst == U)
                         for a, b in product((0, 1), repeat=2))
            table[index[dst]] = (index[i], index[j], vals)

        def copy(dst, pin):
            put(dst, and_, pin, pin)

        if back:
            put(U, or_, U, z)
            put(z, minus, 1, full(1, N.zero))
        else:
            put(U, xor, U, U)
            copy(z, U)
        step = 1 if back else -1
        for k in ring:
            if not back and k == 0:
                put(k, or_, U, size-1)
            elif not back and k == 1:
                put(k, minus, 0, full(0, N.out))
            elif back and k == size-1:
                put(k, and_, 0, full(0, N.inc))
            else:
                copy(k, (k+step) % size)
        for dst in sorted(regs):
            k, partial, j = dst
            old = (k+step) % size
            from_partial = partial ^ ({k, old} == middle)
            if j >= N.w:
                fn, i, l = N.gates[j]
                put(dst, lambda a, b: fn(a ^ mask[i], b ^ mask[l]) ^ mask[j],
                    (old, from_partial, i), (old, from_partial, l))
            elif from_partial:
                pin = (N.f if old <= d+2 else N.g)[j]
                put(dst, minus if mask[pin] else and_, old, full(old, pin))
            else:
                copy(dst, full(old, j))
        for i, fault in enumerate(faults):
            put((i,0), *fault)
            put((i,1), minus, (i,0), (i,2))
            copy((i,2), (i,1))
        assert all(table)
        return table

    # Literal reference paths in the final coordinates. No proposal calls.
    def state(k, base, other=None):
        on = {index[U], index[k]}
        if k == 0 and not any(base):
            on.add(index[z])
        for part, x in enumerate([base, other]):
            if x is None:
                continue
            for j, bit in enumerate(N.trace(x)):
                if bit != mask[j] and (not part or N.depth[j] <= cap(k)):
                    on.add(index[(k, bool(part), j)])
        return frozenset(on)

    hub = lambda x: state(0, x)
    origin = hub((0,)*N.w)
    blank = frozenset([index[U]])
    edges = [(blank, blank), (frozenset(), origin)]
    for x, y in N.links:
        path = [hub(x)]
        path += [state(k, x, y) for k in range(1,d+3)]
        path += [state(k, y, x) for k in range(d+3,size)]
        path += [hub(y)]
        edges.extend(pairwise(path))
    answers = {hub(x): (proj, label, kind) for x, proj, label, kind in N.answers}
    assert len(answers) == len(N.answers)
    return rows(False), rows(True), edges, answers, index[z]


def apply(table, x):
    return frozenset(k for k, (i,j,q) in enumerate(table) if q[2*(i in x) + (j in x)])


def round_trip(S, P):
    """Serialize with a gamma width header and two one-based pins per row."""
    m = len(S)
    width = m.bit_length()
    header = "0" * (width - 1) + format(m, "b")
    stream = header + "".join(
        f"{i+1:0{width}b}{j+1:0{width}b}" + "".join(map(str, q))
        for i, j, q in S + P
    )
    w = stream.index("1") + 1
    size = int(stream[w-1:2*w-1], 2)
    assert size == m and len(stream) == 2*w-1 + 2*size*(2*w+4)
    rows = []
    for k in range(2*w-1, len(stream), 2*w+4):
        first = int(stream[k:k+w], 2) - 1
        second = int(stream[k+w:k+2*w], 2) - 1
        values = tuple(map(int, stream[k+2*w:k+2*w+4]))
        rows.append((first, second, values))
    assert rows == S + P
    return rows[:size], rows[size:], len(stream)


def exclude_extra(S, P, tails):
    # X,Y are unrestricted. Factor common zero coordinates out of the
    # list of forbidden X assignments, including every guard coordinate.
    m = len(S)
    smt = ["(set-logic QF_UF)"]
    for letter in "xy":
        smt.extend(f"(declare-const {letter}{i} Bool)" for i in range(m))
    for source, target, table in (("x","y",S), ("y","x",P)):
        for k, (i,j,q) in enumerate(table):
            a,b,c,d = ["true" if v else "false" for v in q]
            rhs = f"(ite {source}{i} (ite {source}{j} {d} {c}) (ite {source}{j} {b} {a}))"
            smt.append(f"(assert (= {target}{k} {rhs}))")
    live = sorted(set.union(set(), *tails))
    fixed = sorted(set(range(m)) - set(live))
    smt.append("(define-fun outside () Bool (or " + " ".join(f"x{i}" for i in fixed) + "))")
    for tail in tails:
        differs = (f"(not x{i})" if i in tail else f"x{i}" for i in live)
        smt.append("(assert (or outside " + " ".join(differs) + "))")
    smt.append("(check-sat)")
    run = subprocess.run(["z3", "-in"], input="\n".join(smt), capture_output=True,
                         text=True, check=True, timeout=90)
    assert run.stdout.strip() == "unsat", (run.stdout, run.stderr)


def verify(name, N):
    S, P, edges, answers, z = fixture_tables(N)
    m = len(S)
    assert m == len(P)
    assert all(0 <= i < m and 0 <= j < m and len(q) == 4 and set(q) <= {0,1}
               for i,j,q in S + P)
    S, P, length = round_trip(S, P)
    src = frozenset()
    y = apply(S, src)
    assert apply(P, src) == src and y != src and apply(P, y) == src
    for x, y in edges:
        assert apply(S, x) == y and apply(P, y) == x
    incoming, outgoing = Counter(y for _,y in edges), Counter(x for x,_ in edges)
    assert max(incoming.values()) == max(outgoing.values()) == 1
    exclude_extra(S, P, outgoing.keys())
    endpoints = {x for x in incoming.keys() | outgoing.keys() if x and incoming[x] != outgoing[x]}
    assert endpoints == answers.keys()
    for x, (proj, label, kind) in answers.items():
        assert (0 in x) == label and ("source" if outgoing[x] else "sink") == kind
        assert tuple(int(i in x) for i in range(1,len(proj)+1)) == proj
    print(name, "width", m, "printed bits", length, "edges", len(edges),
          "answers", len(answers), "extra edge: unsat")

    if name == "composed":
        # Erase only the backward marker output. The two B words over
        # interface zero should now split into a source and a sink.
        broken = P.copy()
        broken[z] = (0, 0, (0,0,0,0))
        marked = apply(S, src)
        twin = marked - {z}
        assert twin and twin != marked and apply(broken, marked) == src
        assert apply(broken, apply(S, marked)) == twin
        assert apply(broken, apply(S, twin)) == twin
        assert apply(S, apply(broken, twin)) != twin
        assert 0 not in marked and 0 not in twin
        print("erased marker: extra blue source and sink verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify("composed", composed())
    verify("detached", small(True))
    verify("loop and isolate", small(False))
