"""Explicit short Hurwitz words. Letters and ports are numbered from one."""

from functools import reduce
from pathlib import Path
from runpy import run_path

parent = Path(__file__).resolve().parents[1] / "connected-period"
data = run_path(str(parent / "examples.py"))
mul, inv, power, frame, perm, cycles, pairs, reverse, trace = (
    data[k] for k in ("mul", "inv", "power", "frame", "perm", "cycles",
                      "pairs", "reverse", "trace")
)


def at(g, a):
    return g[a - 1] + 1


def product(k, gs):
    return reduce(mul, gs, perm(k))


def even(p):
    return (len(p) - len(cycles(p))) % 2 == 0


def triple(p):
    (c,) = [r for r in cycles(p) if len(r) > 1]
    assert len(c) == 3
    return c


def split(p):
    """At most the support size many 3-cycles in multiplication order."""
    k = len(p)
    edges = [(c[0], a) for c in cycles(p) for a in c[:0:-1]]
    assert len(edges) % 2 == 0
    result = []
    for (a, b), (c, d) in zip(edges[::2], edges[1::2]):
        union = {a, b, c, d}
        if len(union) == 4:
            result.extend([(a, c, b), (a, c, d)])
        elif len(union) == 3:
            result.append(triple(mul(perm(k, (a, b)), perm(k, (c, d)))))
    assert product(k, (perm(k, t) for t in result)) == p
    return result


def rename(k, source, target):
    """An even conjugator source^g=target on triples, moving at most 8."""
    g = list(range(k))
    for i, j in zip(target, source):
        g[i-1] = j-1
    for i, j in zip(sorted(set(source)-set(target)), sorted(set(target)-set(source))):
        g[i-1] = j-1
    g = tuple(g)
    if not even(g):
        spare = tuple(i for i in range(1, k+1) if i not in source)[:2]
        g = mul(perm(k, spare), g)
    assert frame(perm(k, source), g) == perm(k, target)
    assert len(split(g)) <= 8
    return g


def conjugator(p, q):
    """These equal cycle types include a transposition."""
    g = list(range(len(p)))
    for row, col in zip(sorted(cycles(p), key=len), sorted(cycles(q), key=len)):
        assert len(row) == len(col)
        for a, b in zip(row, col):
            g[b-1] = a-1
    g = tuple(g)
    if not even(g):
        g = mul(perm(len(p), next(c for c in cycles(p) if len(c) == 2)), g)
    assert even(g) and frame(p, g) == q
    return g


def stars(t):
    """Write a triple as at most four signed star triples."""
    def anchored(a, b):
        return [b] if a == 2 else [-a] if b == 2 else [b, -a]
    if 1 in t:
        j = t.index(1)
        return anchored(t[(j+1) % 3], t[(j+2) % 3])
    a, b, c = t
    return anchored(a, b) + anchored(b, c)


def star_data(x):
    """(a_i,b_i) and short conjugators from x for every star triple."""
    k = len(x)
    edge = next(c for c in cycles(x) if len(c) == 2)
    four = next((c for c in cycles(x) if len(c) == 4), None)
    swap = four[:2] if four else (edge[0], next(c[0] for c in cycles(x) if len(c) == 1))
    d = mul(perm(k, edge), perm(k, swap))
    base = triple(mul(x, inv(frame(x, d))))
    for i in range(3, k+1):
        g = rename(k, base, (1, 2, i))
        f = mul(d, g)
        a, b = frame(x, g), frame(x, f)
        assert mul(a, inv(b)) == perm(k, (1, 2, i))
        assert even(g) and even(f) and max(len(split(g)), len(split(f))) <= 12
        yield a, b, g, f


def comm(a, b):
    return a + b + reverse(a) + reverse(b)


def signed(w, i):
    return w if i > 0 else reverse(w)


def port(i):
    return 7 + 4 * (abs(i)-3)


def stock(t, offset=0):
    return [v for i in stars(t)
            for v in signed([port(i) + offset, -(port(i) + offset + 2)], i)]


def triple_access(x, xp):
    """Obtain any (triple,1) as a word in the head and diagonal stock."""
    k = len(x)
    delta = mul(x, inv(xp))
    a = next(i for i in range(1, k+1) if at(delta, i) != i)
    b = at(delta, a)
    c = next(i for i in range(1, k+1) if i not in (a, b, at(delta, b)))
    t = (a, b, c)

    def bracket(d, t):
        return mul(frame(perm(k, t), inv(d)), inv(perm(k, t)))

    # Read [delta,t] = delta t delta^-1 t^-1 on the first coordinate.
    eta = bracket(delta, t)
    word = comm([2, -5], stock(t))
    moved = [row for row in cycles(eta) if len(row) != 1]
    if len(moved) == 2:
        assert list(map(len, moved)) == [2, 2]
        spare = next(i for i in range(1, k+1) if at(eta, i) == i)
        t = moved[0] + (spare,)
    elif len(moved[0]) == 5:
        t = moved[0][:3]
    else:
        t = None
    if t:
        eta = bracket(eta, t)
        word = comm(word, stock(t))
    base = triple(eta)
    assert len(word) <= 56

    def access(target):
        g = rename(k, base, target)
        w = [s for row in split(g) for s in stock(row)]
        result = reverse(w) + word + w
        assert len(result) <= 184
        return result

    return access


def as_commutator(k, row):
    c, a, d = row
    b, e = [i for i in range(1, k+1) if i not in row][:2]
    return comm(stars((a, b, c)), stars((c, d, e)))


def cross(start, m, n):
    """Positive crossing of m left strands under n right strands."""
    return [j for a in range(start+m-1, start-1, -1) for j in range(a, a+n)]


def lift(pos, s, width=1):
    """Move the two-strand block next to the control, loop, undo the route."""
    j = abs(s)
    if j > pos+1:
        route = reverse(cross(pos, j-pos-2, 2))
        a = j-2
        loop = cross(a, 2, width) + cross(a, width, 2)
    else:
        assert j+width <= pos
        route = cross(j+width, pos-j-width, 2)
        loop = cross(j, width, 2) + cross(j, 2, width)
    return route + signed(loop, s) + reverse(route)


def propagate(top, word):
    """Only geometric colors. trace() in the checks also tracks paths."""
    labels = list(top)
    for letter in word:
        j = abs(letter)-1
        a, b = labels[j:j+2]
        if letter > 0:
            labels[j], labels[j+1] = b, frame(a, b)
        else:
            labels[j], labels[j+1] = frame(b, inv(a)), a
    return labels


def sample(k, r):
    x, z = data["even_case"](r) if r % 2 == 0 else data["odd_case"](r)
    assert k >= len(x)
    tail = tuple(range(len(x), k))
    return x + tail, z + tail


def route(k, r, period, audit=False):
    """Return v, W, free-reduced and raw lengths for a selected missing order."""
    assert period % 2 == 0 and (period // 2) % r
    x, z = sample(k, r)
    p = period % (2*r)
    xp, _ = propagate([x, z], [1] * p)
    assert xp != x
    basis = list(star_data(x))
    diag = [item for a, b, _, _ in basis for item in (a, b)]
    v = pairs(inv(x), z, xp, *diag, *([x] * len(diag)))
    size = len(v)
    assert size == 8*k-10
    offset = 4*(k-2)
    first = 7+offset
    access = triple_access(x, xp)
    start = [v, propagate(v, [2] * p)]
    word = []
    raw = 0

    def emit(letters):
        nonlocal raw
        raw += len(letters)
        for letter in letters:
            if word and word[-1] == -letter:
                word.pop()
            else:
                word.append(letter)

    def act(pos, g, reader):
        for row in split(g):
            for s in reader(row):
                move = lift(pos, s)
                assert len(move) <= 4*size
                emit(move)

    changes = [item for _, _, g, f in basis for item in (g, f)]
    for j, g in enumerate(changes):
        act(first + 2*j, g, access)
    if audit:
        assert propagate(start[0], word) == v[:first-1] + pairs(*diag)
        assert propagate(start[1], word) == start[1]
    nest = [j for i in range(3, k+1) for p0 in [port(i)+offset]
            for j in [p0+2, p0+1, p0+2]]
    emit(nest)
    for row in split(conjugator(x, inv(z))):
        for i in as_commutator(k, row):
            emit(lift(1, (1 if i > 0 else -1)*(port(i)+offset), 2))
    emit(reverse(nest))
    emit([-2] * p)
    if audit:
        assert propagate(start[0], word) == pairs(z, z, xp, *diag, *diag)
        assert propagate(start[1], word) == v

    reset = [conjugator(g, x) for g in (z, z, xp)] + [inv(g) for g in changes]
    for j, g in enumerate(reset):
        act(1 + 2*j, g, lambda t: stock(t, offset))
    emit(range(1, first-1))
    assert raw <= 150000*k*k
    if audit:
        u, w = [propagate(top, word) for top in start]
        assert u == pairs(*([inv(x)] * len(reset)), *diag)
        moved = propagate(w, list(range(1, size)))
        assert all(moved[i] == inv(moved[i+1]) for i in range(0, size, 2))
        assert propagate(u, reverse(word) + [2]*p + word) == w
    return v, word, raw


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    for k, r, P in [(5, 3, 10), (5, 5, 6), (6, 4, 60), (7, 7, 60),
                    (9, 9, 6), (10, 8, 120), (11, 11, 50), (13, 13, 24)]:
        v, w, raw = route(k, r, P, audit=True)
        print("degree, order, P, ports, reduced, raw:", k, r, P, len(v), len(w), raw)
