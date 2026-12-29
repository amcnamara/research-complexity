"""Enumerate the actual control and match addresses at width four."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[8]
SRC = Path(__file__).resolve().parent.parent / "bit-intrinsic-errors/probes.py"
PIN = "166f70161083fa02389c381a32c7529a979a3090"
assert SRC.read_bytes() == check_output(
    ["git", "show", f"{PIN}:{SRC.relative_to(ROOT)}"], cwd=ROOT)
spec = spec_from_file_location("printed", SRC)
p = module_from_spec(spec)
spec.loader.exec_module(p)
m, V, I = p.M, p.V, range(1, p.M)
n = m-1
Z, O, E, NEG = p.ZERO, p.ONE, ((0,), "01"), ((0,), "10")
F = range(16)
NAME = p.NAME
BIT = tuple(h for h in F if h not in NAME)
BINARY = [v for i in range(16) if (v := p.bits(i, 4))[:2] != v[2:]
          and v[::2] != v[1::2]]
assert len(BINARY) == 10


def palette(i):
    return [Z, O] + [((j,), t) for j in (i, 0) for t in ("01", "10")] + [
        (args, t) for args in ((i, 0), (0, i)) for t in BINARY]


def common(c, j):
    return p.pack([c]+[palette(i)[j] for i in I])


def change(U):
    return p.pack([O]+[Z]*n,
                  [Z]+[((i, 0), "0001" if i in U else "0010") for i in I])


A0 = p.pack([Z]+[O]*n)
B0 = p.pack([Z]+[O]*n, [E]+[Z]*n)
TOKEN_TEST = [change([]), change(I), A0, B0]
TAGS = [common(Z, 3), common(E, 3), common(E, 1)]
fixed = [common(c, j) for c in [Z, E] for j, (_, t) in enumerate(palette(1))
         if t[0] == "1"] + [common(O, 1)]
fixed = iter(x for x in fixed if x not in TAGS+[A0])
T = {("tag", i): v for i, v in enumerate(TAGS)}
T.update({("test", j): x for j, x in enumerate(TOKEN_TEST)})
T.update({("token", i): change([i]) for i in I})
T["flip", 0] = next(fixed)
T.update({("phase", k): next(fixed) for k in range(5)})
for i in V:
    group = iter([common(((i,), "10"), j) for j in range(25)]) if i else fixed
    T["pending", i] = next(group)
    for h in BIT:
        T["bit", i, h] = next(group)
    for h in NAME:
        for a, b in ([(0, i), (i, 0), (i, i)] if i else [(0, 0)]):
            T["name", a, h, b] = next(group)
    assert next(group, None) is None
for i, j in product(I, repeat=2):
    if i != j:
        for k, h in enumerate(NAME):
            T["name", i, h, j] = common(((i, j), "1101"), k)
assert len(T) == 4*m*m+14*m+12


def match(h, fs):
    records = [O if h in NAME else NEG]+[Z]*n
    for i, j in fs:
        if h in NAME:
            records[i] = ((j, 0) if j else (0, i)), BINARY[NAME.index(h)]
        else:
            records[i] = palette(i)[1+2*BIT.index(h)+j]
    return p.pack(records)


W = {}
for h in F:
    for f in product([None]+list(V if h in NAME else range(2)), repeat=n):
        pattern = tuple((i, v) for i, v in zip(I, f) if v is not None)
        if pattern:
            W["match", h, pattern] = match(h, pattern)
assert len(W) == 12*(3**n-1)+4*((m+1)**n-1)
assert len(set(T.values()) | set(W.values())) == len(T)+len(W)

# Outside examples include a trivial stabilizer and two fixed prints.
SYMM = [p.pack([Z]+[((i,), "10") for i in I],
               [Z]+[((i, 0), "0001") for i in I]),
        p.pack([NEG]+[O]*n, [Z]+[((i, 0), "0010") for i in I])]
asym = p.pack([O, ((1,), "01"), ((1,), "01"), ((2,), "01")])
orbit = {p.renamed(asym, g) for g in p.GROUP}
outside = (set(p.EXT) | orbit | set(SYMM)) - set(T.values()) - set(W.values())
assert len(orbit) == len(p.GROUP) and (orbit | set(SYMM)) <= outside
X = {("out", x): x for x in sorted(outside)}
D = T | W | X
index = {word: key for key, word in D.items()}
assert len(index) == len(D)
ZERO = {x: 0 for x in D}
ONE = {x: 1 for x in D}
RAW = [{x: int(row[j]) for x, row in D.items()} for j in range(p.N)]
first = len(p.HEADER)+m*p.BITS
POSITIONS = [first+1, first+p.BITS-3]+[first+i*p.BITS+p.BITS-1 for i in I]
TOK = [RAW[j] for j in POSITIONS[1:]]


def signature(a):
    return tuple(a["test", i] for i in range(4))


def tag(a):
    return tuple(a["tag", i] for i in range(3))


def flip(a):
    return {x: 1-b for x, b in a.items()}


def check():
    for key, x in D.items():
        edges, colours = p.graph(x)
        assert len(colours) == 1
        if key not in X:
            assert len(edges) == 1
            assert colours == {int(x[len(p.HEADER)+p.BITS-4])}
        for g in p.GROUP:
            y = index[p.renamed(x, g)]
            assert key[0] == y[0]
            if key in W:
                _, h, f = key
                new = tuple(sorted((g[i], g[b] if h in NAME else b) for i, b in f))
                assert y == ("match", h, new)
    for c, x in enumerate(SYMM):
        assert p.graph(x)[1] == {c}
        assert all(p.renamed(x, g) == x for g in p.GROUP)
    for x, b, k in p.controls():
        assert p.graph(x)[1] == {b} and len(p.graph(x)[0]) == k
    mixed = p.pack([E, O, Z, Z], [E, Z, Z, Z])
    for g in p.GROUP:
        assert p.graph(p.renamed(mixed, g))[1] == {0, 1}
    eligible = []
    for j, a in enumerate(RAW+[ZERO, ONE]):
        for neg, v in enumerate([a, flip(a)]):
            assert tag(v) not in [(0, 1, 0), (1, 0, 1)]
            sig = signature(v)
            if sig in ((0, 1, 0, 0), (0, 0, 0, 1)):
                eligible.append((j, neg))
                mask = [sig[-1]]+[v["token", i] for i in I]
                assert sum(mask) == 1 and not any(v[x] for x in W)
                assert mask.index(1) == max(0, POSITIONS.index(j)-1)
    assert eligible == [(j, 0) for j in POSITIONS]
    print(f"m={m}, N={p.N}, T={len(T)}, W={len(W)}, outside={len(X)}")
    print(f"{len(D)*len(p.GROUP)} renamings, {len(eligible)} unsigned tokens, "
          f"{2*(p.N+2)} signed terminals, both colours and mixed controls")


if __name__ == "__main__":
    check()
