"""Finite generated-pair replay. Run with python3 -B replay.py."""
from itertools import product
from random import Random
from prints import (D, F, I, NAME, ONE, POSITIONS, RAW, T, TOK, V, W, X, ZERO,
                    flip, index, m, n, p, signature, tag)

CONTROL = ({("test", i) for i in range(4)} | {("phase", i) for i in range(5)}
           | {("tag", i) for i in range(3)})
READY, ACTIVE = 0, 17


def extract(word):
    data = {}
    for i in V:
        for g in (0, 1):
            a = len(p.HEADER)+(i+m*g)*p.BITS
            r = word[a:a+p.BITS]
            record = [*map(int, r[:2]), int(r[2:2+p.W], 2),
                      int(r[2+p.W:-4], 2), *map(int, r[-4:])]
            for h, v in enumerate(record):
                data[i, h+8*g] = v
    return data


def condition(i, h, v):
    if h in NAME:
        return ("name", i, h, v), 1
    return ("bit", i, h), v


def target(word):
    data = extract(word)
    return ([condition(0, h, data[0, h]) for h in F] +
            [(("match", h, tuple((i, data[i, h]) for i in I)), 1) for h in F])


def splits(h, f):
    return [(("match", h, (pair,)), ("match", h, f[:j]+f[j+1:]))
            for j, pair in enumerate(f)]


CHECK = {x: target(x[1]) for x in X}
SINGLE = {x: condition(x[2][0][0], x[1], x[2][0][1]) for x in W if len(x[2]) == 1}
PAIRS = {x: splits(x[1], x[2]) for x in W if x not in SINGLE}


def other(x):
    out = set(CONTROL)
    if x in CHECK:
        out.update(q for q, _ in CHECK[x])
    elif x in SINGLE:
        out.add(SINGLE[x][0])
    elif x in PAIRS:
        out.update(PAIRS[x][0])
    elif x[0] in ("name", "bit"):
        out.add(("pending", x[1]))
        if x[0] == "name" and x[3]:
            out.add(("token", x[3]))
    elif x[0] == "pending" and x[1]:
        out.add(("token", x[1]))
    assert out <= D.keys()
    return out-{x}


OTHER = {x: other(x) for x in D}
assert max(map(len, OTHER.values())) == 44
assert all(q in W for pairs in PAIRS.values() for split in pairs for q in split)


def decode(a, b, op):
    # Exactly the twelve control reads. Neither column's history is supplied.
    if tag(a) != (0, 1, 0):
        a, b = b, a
    if tag(a) != (0, 1, 0) or tag(b) in [(0, 1, 0), (1, 0, 1)]:
        return None
    sig = signature(b)
    if sig not in [(0, 1, 0, 0), (0, 0, 0, 1)]:
        return None
    old = sum(a["phase", j] << (4-j) for j in range(5))
    if old == READY:
        new = 1 if op else ACTIVE
    elif old in range(1, 17):
        new = (old+1) % 17
    elif old == ACTIVE and not op:
        new = ACTIVE
    else:
        return None
    return a, b, old, new, sig[-1]


def gate(a, b, op, *, total=False, audit=False):
    z = decode(a, b, op)
    merge = max if op else min
    c = {x: merge(a[x], b[x]) for x in D}
    plain = c.copy()
    # All accesses beyond decode and the two local bits are checked
    # against a fixed set made before seeing either operand.
    def read(src, x, q):
        assert total or x == q or q in OTHER[x]
        return src[q]

    def selected(x, j):
        return (1-colour)*read(u, x, ("token", j)) if j else colour

    phase = READY
    if z is not None:
        base, u, old, phase, colour = z
    for x in T:
        t, i = x[:2]
        if t == "tag":
            c[x] = int(i == 1)
        elif t == "flip":
            c[x] = 1-c[x]
        elif t == "phase":
            c[x] = (phase >> (4-i)) & 1
        elif t in ("test", "token") or z is None:
            c[x] = 0
        elif t == "pending":
            if phase == 1:
                c[x] = selected(x, i)
            else:
                c[x] = 0 if old == 16 else base[x]
        elif old == x[2]+1 and read(base, x, ("pending", i)):
            c[x] = selected(x, x[3]) if t == "name" else op
        else:
            c[x] = base[x]

    if phase == ACTIVE:
        for x, (q, val) in SINGLE.items():
            c[x] = int(read(base, x, q) == val)
        for x, pairs in PAIRS.items():
            if old != ACTIVE:
                c[x] = 0
            elif total:
                c[x] = int(all(base[i] and base[j] for i, j in pairs))
            else:
                i, j = pairs[0]
                c[x] = read(base, x, i) & read(base, x, j)
                if audit:
                    # Test oracle only, never used for selecting an output.
                    assert all((base[q] & base[r]) == c[x] for q, r in pairs)
        if old == ACTIVE:
            for x, tests in CHECK.items():
                if all(read(base, x, q) == v for q, v in tests):
                    c[x] = 1-c[x]
    err = {x for x in D if c[x] != plain[x]}
    assert ("flip", 0) in err
    if audit:
        assert len(err & X.keys()) <= 1
        assert len(err & W.keys()) <= 16*(2**n-1)
        if phase == ACTIVE:
            assert all(plain[x] == 0 for x in W)
        else:
            assert not err & W.keys()
    return c, err


def writes(data):
    for i in V:
        yield 1, TOK[i]
        for h in F:
            v = data[i, h]
            yield (0, TOK[v]) if h in NAME else (v, TOK[0])


def chain(data, rounds=n+1):
    a, _ = gate(ZERO, ZERO, 0, audit=True)
    errors = set()
    for op, b in writes(data):
        a, e = gate(a, b, op, audit=True)
        assert e <= T.keys()
    for r in range(1, rounds+1):
        a, e = gate(a, TOK[0], 0, audit=True)
        errors |= e
        for x in W:
            _, h, f = x
            want = len(f) <= r and all(v == data[i, h] for i, v in f)
            assert a[x] == want
        if r <= n:
            assert not e & X.keys()
    return a, errors

def splice():
    # Last OR writes the same bit on both sides.
    field = NAME[0]
    row = ("match", field, tuple((i, i) for i in I))
    yes = {(i, h): (i if h == field else int(h == 15)) for i in V for h in F}
    no = {(i, h): (0 if h == field else v) for (i, h), v in yes.items()}
    a, _ = chain(yes, n-1)
    b, _ = chain(no, n-1)
    fixed = {x for x, word in D.items()
             if all(p.renamed(word, g) == word for g in p.GROUP)}
    assert row in fixed and all(a[x] == b[x] for x in fixed)
    left, right = PAIRS[row][:2]
    assert not set(left) & set(right)
    assert not (set(left) | set(right)) & fixed
    assert all(a[x] and not b[x] for x in left+right)
    fake = dict(b)
    for x in left:
        fake[x] = a[x]
    short = gate(fake, TOK[0], 0)[0][row]
    full = gate(fake, TOK[0], 0, total=True)[0][row]
    assert short == 1 and full == 0
    assert gate(a, TOK[0], 0, audit=True)[0][row] == 1
    assert gate(b, TOK[0], 0, audit=True)[0][row] == 0
    print(f"splice agrees on {len(fixed)} fixed rows, short={short}, total={full}")


def histories():
    # Exercise signed parents, repeated uses, restarts and overwrites.
    rnd = Random(20261229)
    data = extract(next(iter(X))[1])
    a, _ = chain(data)
    old = a
    for _ in range(2):
        a, e = gate(a, a, 1, audit=True)
        assert e <= T.keys()
        for op, b in list(writes(data))*2:
            a, _ = gate(a, b, op, audit=True)
        a, _ = gate(a, TOK[0], 0, audit=True)
        assert not any(a[x] for x in PAIRS)
    parents = [ZERO, ONE, a, old, flip(a), flip(old), *TOK, *map(flip, TOK)]
    for _ in range(180):
        op = rnd.randrange(2)
        u = rnd.choice(parents)
        v = rnd.choice(parents) if rnd.randrange(2) else rnd.choice(RAW)
        c, e = gate(u, v, op, audit=True)
        assert (c, e) == gate(v, u, op, total=True)
        parents.append(flip(c) if rnd.randrange(2) else c)

    # The unrestricted total operation must also commute on malformed columns.
    pulls = [{x: index[p.renamed(word, g)] for x, word in D.items()} for g in p.GROUP]
    for _ in range(24):
        base, token = ({x: rnd.randrange(2) for x in D} for _ in range(2))
        for k in CONTROL:
            base[k], token[k] = old[k], TOK[1][k]
        assert decode(base, token, 0)[3] == ACTIVE
        out, _ = gate(base, token, 0, total=True)
        for pull in pulls:
            def act(a):
                return {x: a[pull[x]] for x in D}
            assert act(out) == gate(act(token), act(base), 0, total=True)[0]
    print("180 generated pairs, 144 malformed equivariance checks")


def redesign():
    target = next(iter(X))
    seq = [(0, "zero", "zero")]
    raw = {id(a): j for j, a in enumerate(TOK)}
    for op, u in writes(extract(target[1])):
        seq.append((op, len(seq)-1, ("token", raw[id(u)])))
    for _ in range(2):
        seq.append((2, len(seq)-1, None))
    for _ in range(n+1):
        seq.append((0, len(seq)-1, ("token", 0)))
    for _ in range(16):
        i = len(seq)-1
        seq.extend([(0, i, ("token", 0)), (1, i, ("token", 1)), (0, i+1, i+2)])

    def run(rewrite):
        approx = {"zero": ZERO}
        exact = {"zero": ZERO}
        cuts, hit = 0, set()
        for i, u in enumerate(TOK):
            q = ("token", i)
            approx[q] = exact[q] = u
            if rewrite:
                approx[q], e = gate(u, u, 1, audit=True)
                assert e <= T.keys()
                exact[q] = {x: u[x] | u[x] for x in D}
                cuts += 1
        for j, (op, i, k) in enumerate(seq):
            if op == 2:
                approx[j], exact[j] = flip(approx[i]), flip(exact[i])
            else:
                approx[j], e = gate(approx[i], approx[k], op, audit=True)
                hit |= e
                merge = max if op else min
                exact[j] = {x: merge(exact[i][x], exact[k][x]) for x in D}
        return exact, cuts, hit

    old, _, hit = run(False)
    new, copies, clean = run(True)
    assert old == new and copies <= len(POSITIONS)
    assert hit & X.keys() == {target} and hit & W.keys()
    assert clean <= T.keys()
    print(f"{len(seq)} physical gates, {copies} shared copies, "
          f"off-control errors {len(hit-T.keys())} to {len(clean-T.keys())}")


def main():
    hit = gate(ZERO, ZERO, 0)[1] | gate(ONE, ONE, 1)[1]
    assert hit == T.keys()
    for x in X:
        _, e = chain(extract(x[1]))
        assert e & X.keys() == {x}
        hit |= e
    for values in product(V, repeat=n):
        data = {(i, h): (values[i-1] if h in NAME else values[i-1] % 2)
                for i in V for h in F}
        _, e = chain(data)
        hit |= e
    assert hit == D.keys()
    print(f"{len(X)+m**n} chains of {18*m+1} gates cover all {len(hit)} rows, "
          f"max other probes {max(map(len, OTHER.values()))}")
    splice()
    histories()
    redesign()


if __name__ == "__main__":
    main()
