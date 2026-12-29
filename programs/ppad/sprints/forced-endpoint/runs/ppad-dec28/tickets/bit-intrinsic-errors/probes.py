"""Finite replay for law.md. No search for an endpoint or separator."""
from itertools import permutations
from random import Random


M = 4
W = 2
V = range(M)
HEADER = "1" * W + "0" + "1" * W
BITS = 6 + 2 * W
N = len(HEADER) + 2 * M * BITS
ZERO, ONE = ((), "0"), ((), "1")


def bits(v, w):
    return format(v, f"0{w}b")


def record(names, table):
    assert len(set(names)) == len(names) <= 2 and len(table) == 2 ** len(names)
    return (bits(len(names), 2) +
            "".join(bits(i, W) for i in names).ljust(2*W, "0") + table.ljust(4, "0"))


def pack(s, p=(ZERO,)*M):
    word = HEADER + "".join(record(*r) for r in [*s, *p])
    assert len(word) == N
    return word


def read(word):
    out = []
    for start in range(len(HEADER), N, BITS):
        a = int(word[start:start+2], 2)
        args = tuple(int(word[start+2+j*W:start+2+(j+1)*W], 2) for j in range(a))
        table = word[start+BITS-4:start+BITS-4+2**a]
        out.append((args, table))
    assert pack(out[:M], out[M:]) == word
    return out


def renamed(word, perm):
    def side(rows):
        out = [None]*M
        for i, (names, table) in enumerate(rows):
            out[perm[i]] = tuple(perm[j] for j in names), table
        return out
    rows = read(word)
    return pack(side(rows[:M]), side(rows[M:]))


def graph(word):
    rows = read(word)

    def output(side, x):
        return "".join(table[int("0"+"".join(x[i] for i in args), 2)]
                       for args, table in side)

    vertices = [bits(x, M) for x in range(1 << M)]
    s = {x: output(rows[:M], x) for x in vertices}
    p = {x: output(rows[M:], x) for x in vertices}
    z = vertices[0]
    assert p[z] == z != s[z] and p[s[z]] == z
    edges = {(x, y) for x, y in s.items() if p[y] == x}
    ends = ({x for x, y in edges} ^ {y for x, y in edges}) - {z}
    return edges, {int(x[0]) for x in ends}


def essential(k, table):
    first = table[:2] != table[2:]
    second = table[::2] != table[1::2]
    names = ((k,) if first else ()) + ((0,) if second else ())
    return names, "".join(table[2*a+b] for a in range(1+first) for b in range(1+second))


def probes():
    def common(colour, t):
        return pack([colour] + [essential(i, bits(t, 4)) for i in range(1, M)])

    neg = ((0,), "10")
    anchors = [common(c, r) for c, r in ((ONE, 0), (neg, 0), (neg, 15), (ONE, 15))]
    fixed = iter(x for c in (ONE, neg) for t in range(16)
                 if (x := common(c, t)) not in anchors)
    singles = {i: iter([common(c, t) for c in [((i,), "10"), ((0, i), "1110")]
                        for t in range(16)]) for i in range(1, M)}
    unary = [next(fixed) if i == 0 else next(singles[i]) for _ in range(17) for i in V]
    pairs = {}
    for layer in range(4):
        pairs[layer, 0, 0] = next(fixed)
        for i in range(1, M):
            for a, b in ((0, i), (i, 0), (i, i)):
                pairs[layer, a, b] = next(singles[i])
            for j in range(1, M):
                if i != j:
                    pairs[layer, i, j] = common(((i, j), "1101"), layer)
    toks = [pack([ONE if j == i else ZERO for j in V]) for i in range(1, M)]
    return anchors + toks + unary + [pairs[k] for k in sorted(pairs)]


T = probes()
assert len(T) == len(set(T)) == 4*M*M + 18*M + 3
BASE = 4 + M - 1
REL = BASE + 17*M
NAME = (2, 3, 10, 11)


def controls():
    yield pack([ZERO]+[ONE]*(M-1)), 0, 1
    yield pack([ONE]*M, [ZERO]+[((i, 0), "0010") for i in range(1, M)]), 1, 1
    for b in range(2):
        # A source edge and another pair with forced colour b.
        c = ((), str(b))
        copy = ((1,), "01")
        yield pack([c, copy, ONE, ZERO],
                   [((1,), "0"+str(b)), copy, ZERO, ((1, 3), "0001")]), b, 2
        # Four disconnected two-cycles and a source edge.
        active = ((0, 1), str(b)+"1"+str(b)+"0")
        r = ((1, 2), "1101")
        z = ((1, 3), "0001")
        yield pack([active, copy, r, z],
                   [((0, 1), "0100"), copy, ((1, 2), "0001"), z]), b, 9


GROUP = [(0, *p) for p in permutations(range(1, M))]
EXT = sorted({renamed(word, g) for word, _, _ in controls() for g in GROUP})
assert set(EXT).isdisjoint(T)
D = T + EXT
COLS = list(zip(*D))
LO = ("0",)*len(D)
HI = ("1",)*len(D)


def flip(a):
    return tuple("0" if v == "1" else "1" for v in a)


def empty():
    return [None]*M, set()


def encode(state, star, outside):
    # Coordinate entry None is untouched, [] pending its first field.
    rows, marks = state
    col = list("010"+star+"0"*(len(T)-4)) + list(outside)
    for i, row in enumerate(rows):
        if row is None:
            continue
        status = 18 if i in marks else 1 + len(row)
        for j, x in enumerate(bits(status, 5) + "".join(
                v for k, v in enumerate(row) if k not in NAME)):
            col[BASE+j*M+i] = x
        for j, slot in enumerate(NAME):
            if slot < len(row):
                col[REL+(j*M+i)*M+int(row[slot], 2)] = "1"
    return tuple(col)


def decode(a):
    if a[:3] != tuple("010"):
        return None
    rows, marks = empty()
    for i in V:
        s = int("".join(a[BASE+i:BASE+5*M:M]), 2)
        if s > 18:
            return None
        if s == 0:
            continue
        if s == 18:
            marks.add(i)
        row = []
        values = iter(a[BASE+5*M+i:REL:M])
        for k in range(min(s-1, 16)):
            if k in NAME:
                q = REL + (NAME.index(k)*M+i)*M
                mask = a[q:q+M]
                if mask.count("1") != 1:
                    return None
                row.append(bits(mask.index("1"), W))
            else:
                row.append(next(values))
        rows[i] = row
    if sum(r is not None and len(r) < 16 for r in rows) > 1:
        return None
    if marks and any(r is None or len(r) < 16 for r in rows):
        return None
    if encode((rows, marks), "0", ())[BASE:] != a[BASE:len(T)]:
        return None
    return rows, marks

def step(a, b, op):
    x, y = decode(a), decode(b)
    if (x is None) == (y is None):
        return empty()
    (rows, marks), token = (x, b) if y is None else (y, a)
    choice = token[4:BASE]
    name = 1 + choice.index("1") if choice.count("1") == 1 else 0
    for row in rows:
        if row is not None and len(row) < 16:
            row.append(bits(name, W) if len(row) in NAME else op)
            return rows, marks
    if rows[name] is None:
        rows[name] = []
    elif None not in rows and name not in marks:
        marks.add(name)
    else:
        return empty()
    return rows, marks


def gate(a, b, op):
    state = step(a, b, op)
    rows, marks = state
    target = None
    if len(marks) == M:
        target = HEADER + "".join("".join(r[z:z+8]) for z in (0, 8) for r in rows)
    exact = tuple(map(min if op == "0" else max, a, b))
    outside = (str(int(x) ^ (word == target)) for x, word in zip(exact[len(T):], EXT))
    out = encode(state, flip(exact)[3], outside)
    assert decode(out) == state and decode(flip(out)) is None
    return out, {w for w, x, y in zip(D, exact, out) if x != y}


def token(i):
    return COLS[len(HEADER)+(i+1)*BITS-4] if i else LO


def chain(target, order):
    a, _ = gate(LO, LO, "0")
    calls = [(LO, LO, "0")]
    args = []
    for i in order:
        args.append((token(i), "0"))
        for row in (i, i+M):
            start = len(HEADER)+row*BITS
            text = target[start:start+BITS]
            args.extend((LO, x) for x in text[:2])
            args.extend((token(int(text[j:j+W], 2)), "0") for j in (2, 2+W))
            args.extend((LO, x) for x in text[-4:])
    args.extend((token(i), "1") for i in reversed(order))
    scores = set()
    for j, (b, op) in enumerate(args):
        calls.append((a, b, op))
        a, errors = gate(a, b, op)
        assert errors.difference(T) == ({target} if j+1 == len(args) else set())
        rows, marks = decode(a)
        if all(r is not None and len(r) == 16 for r in rows):
            scores.add(len(marks))
    assert scores == set(range(M+1)) and len(calls) == 18*M+1
    return calls


def run():
    for word in T:
        edges, colours = graph(word)
        assert len(edges) == 1 and colours == {int(word not in T[4:BASE])}
    for word, label, count in controls():
        for p in GROUP:
            edges, colours = graph(renamed(word, p))
            assert len(edges) == count and colours == {label}
    mixed = pack([((0,), "01"), ONE, ZERO, ZERO], [((0,), "01"), ZERO, ZERO, ZERO])
    for p in GROUP:
        assert graph(renamed(mixed, p))[1] == {0, 1}
    for x, _, _ in list(controls())[:2]:
        assert all(renamed(x, p) == x for p in GROUP)
    for a in [LO, HI, *COLS]:
        assert decode(a) is None and decode(flip(a)) is None
    assert gate(LO, LO, "0")[1] | gate(HI, HI, "1")[1] == set(T)
    pos = {w: i for i, w in enumerate(D)}
    pulls = []
    for p in GROUP:
        inv = [p.index(i) for i in V]
        pull = [pos[renamed(w, inv)] for w in D]
        assert sorted(pull[:len(T)]) == list(range(len(T)))
        pulls.append(pull)
    # Some transported binary name-bit columns cannot even be replaced
    # by a signed raw column on these rows.
    signed = set(COLS) | {flip(x) for x in COLS} | {LO, HI}
    assert any(tuple(a[i] for i in pull) not in signed
               for pull in pulls for j, a in enumerate(COLS)
               if j >= len(HEADER) and 2 <= (j-len(HEADER)) % BITS < 2+2*W)

    calls = []
    for i, x in enumerate(EXT):
        calls.extend(chain(x, GROUP[i % len(GROUP)]))
    rng = Random(891)
    for _ in range(48):
        a, b, op = rng.choice(calls)
        z = list(rng.choices("01", k=len(D)))
        z[:3] = "010"
        calls.extend([(tuple(z), a, op), (a, a, op), (flip(a), b, op)])
    for a, b, op in calls:
        out, errors = gate(a, b, op)
        assert (out, errors) == gate(b, a, op)
        assert T[3] in errors and len(errors.difference(T)) <= 1
        for pull in pulls:
            def act(col):
                return tuple(col[i] for i in pull)
            assert gate(act(a), act(b), op)[0] == act(out)
    print(f"m={M}, N={N}, probes={len(T)}, outside={len(EXT)}, chains={len(EXT)}")
    print(f"permutations={len(GROUP)}, gate checks={len(calls)*len(GROUP)}, mixed free")


if __name__ == "__main__":
    run()
