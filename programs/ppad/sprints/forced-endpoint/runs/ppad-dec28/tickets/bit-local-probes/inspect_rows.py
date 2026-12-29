"""Check row-specific access using the exact earlier printed controls and law."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from random import Random
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[8]
PARENT = Path(__file__).resolve().parent.parent / "bit-intrinsic-errors/probes.py"
PIN = "166f70161083fa02389c381a32c7529a979a3090"
assert PARENT.read_bytes() == check_output(
    ["git", "show", f"{PIN}:{PARENT.relative_to(ROOT)}"], cwd=ROOT)
spec = spec_from_file_location("base", PARENT)
p = module_from_spec(spec)
spec.loader.exec_module(p)
m = p.M
V = p.V

# Include a print with trivial stabilizer and all its translates.
chain_row = p.pack([p.ONE, ((1,), "01"), ((1,), "01"), ((2,), "01")])
orbit = {p.renamed(chain_row, g) for g in p.GROUP}
assert len(orbit) == len(p.GROUP) and orbit.isdisjoint(p.T)
# Extra orbits of nonuniform first entries for the sharp-constant test.
Q = []
for colour in [((0,), "01"), p.ONE]:
    for count in (1, m-2):
        q = p.pack([colour] + [p.ONE]*count + [p.ZERO]*(m-1-count))
        qs = {p.renamed(q, g) for g in p.GROUP}
        assert len(qs) == m-1 and qs.isdisjoint(p.T)
        Q.append(qs)
p.EXT = sorted(set.union(set(p.EXT), orbit, *Q))
p.D = p.T + p.EXT
p.LO, p.HI = ("0",)*len(p.D), ("1",)*len(p.D)
p.COLS = list(zip(*p.D))
ID = {x: i for i, x in enumerate(p.D)}
NT = len(p.T)
SLOTS = [j for j in range(16) if j not in p.NAME]
ANCHORS = (1, 2)
TOKENS = tuple(range(4, p.BASE))
CONTROL = ANCHORS + TOKENS


def unary(layer, i):
    return p.BASE + layer*m+i


def rel(h, i, j):
    return p.REL+(h*m+i)*m+j


def unpack(word):
    # Padded slots are names too, read as zero.
    for i in V:
        r = []
        for j in (i, i+m):
            start = len(p.HEADER)+j*p.BITS
            q = word[start:start+p.BITS]
            r.extend(list(q[:2])+[q[2:2+p.W], q[2+p.W:-4]]+list(q[-4:]))
        yield r


def requested(word):
    r = list(unpack(word))
    return ([(unary(5+h, i), r[i][j]) for h, j in enumerate(SLOTS) for i in V] +
            [(rel(h, i, int(r[i][j], 2)), "1") for h, j in enumerate(p.NAME) for i in V])


WANT = {ID[x]: requested(x) for x in p.EXT}


def budget(x):
    keys = {x}
    if p.BASE <= x < NT:
        keys.update(CONTROL)
        keys.update(range(p.BASE, p.BASE+5*m))
    elif x >= NT:
        keys.update(CONTROL)
        keys.update(unary(3, i) for i in V)
        keys.update(j for j, _ in WANT[x])
    return keys


READ = [budget(x) for x in range(len(p.D))]
assert max(map(len, READ)) == 18*m+2


def rule(x, a, b, op):
    # These arguments are dictionaries with exactly the permitted bits.
    exact = min(a[x], b[x]) if op == "0" else max(a[x], b[x])
    if x < p.BASE:
        return p.flip(exact)[0] if x == 3 else ("010"[x] if x < 3 else "0")
    left, right = [v[1] == "1" and v[2] == "0" and all(v[t] == "0" for t in TOKENS)
                   for v in (a, b)]
    if left == right:
        return exact if x >= NT else "0"
    data, cmd = (a, b) if left else (b, a)
    chosen = [i+1 for i, t in enumerate(TOKENS) if cmd[t] == "1"]
    name = chosen[0] if len(chosen) == 1 else 0
    if x >= NT:
        ready = all((data[unary(3, i)] == "1") == (i != name) for i in V)
        match = ready and all(data[j] == bit for j, bit in WANT[x])
        return str(int(exact) ^ match)

    s = [int("".join(data[unary(h, i)] for h in range(5)), 2) for i in V]
    pending = [i for i in V if 1 <= s[i] <= 16]
    if max(s) > 18 or len(pending) > 1 or (18 in s and min(s) < 17):
        return "0"
    write = None
    if pending:
        i = pending[0]
        write = (i, s[i]-1)
        s[i] += 1
    elif s[name] == 0:
        s[name] = 1
    elif min(s) >= 17 and s[name] == 17:
        s[name] = 18
    else:
        return "0"
    if x < p.REL:
        layer, i = divmod(x-p.BASE, m)
        if layer < 5:
            return p.bits(s[i], 5)[layer]
        return op if write == (i, SLOTS[layer-5]) else data[x]
    h, z = divmod(x-p.REL, m*m)
    i, j = divmod(z, m)
    return str(int(name == j)) if write == (i, p.NAME[h]) else data[x]


def reduced(a, b, op):
    return tuple(rule(x, {i: a[i] for i in per}, {i: b[i] for i in per}, op)
                 for x, per in enumerate(READ))


def mark_test():
    # One real prepared word and each of the one-field/one-mark deviations.
    target = list(p.controls())[1][0]
    assert all(p.renamed(target, g) == target for g in p.GROUP)
    ix = ID[target]

    def make(last, k, changed=None, omit=None):
        a, _ = p.gate(p.LO, p.LO, "0")
        for i, r in enumerate(unpack(target)):
            a, _ = p.gate(a, p.token(i), "0")
            for j, val in enumerate(r):
                if (i, j) == changed:
                    val = p.bits(int(val, 2) ^ 1, len(val))
                cmd, op = (p.token(int(val, 2)), "0") if j in p.NAME else (p.LO, val)
                a, _ = p.gate(a, cmd, op)
        for i in V:
            if i not in (last, k, omit):
                a, _ = p.gate(a, p.token(i), "0")
        a, _ = p.gate(a, p.token(k), "1")
        b = p.token(last)
        out, e = p.gate(a, b, "0")
        assert out == reduced(a, b, "0")
        assert (target in e) == (changed is None and omit is None)
        return a, out[ix]

    def contrast(pair, other):
        a, fa = pair
        b, fb = other
        assert a[ix] == b[ix] and fa != fb
        return {z for z, (x, y) in enumerate(zip(a, b)) if x != y}

    base = make(1, 2)
    groups = []
    for i in V:
        for j in range(16):
            sites = contrast(base, make(1, 2, changed=(i, j)))
            if j in p.NAME:
                val = int(list(unpack(target))[i][j], 2)
                assert sites == {rel(p.NAME.index(j), i, v) for v in (val, val ^ 1)}
            else:
                assert sites == {unary(5+SLOTS.index(j), i)}
            groups.append(sites)
        last, k = [z for z in V if z not in (0, i)][:2]
        sites = contrast(make(last, k), make(last, k, omit=i))
        assert sites == {unary(3, i), unary(4, i)}
        groups.append(sites)
    assert len(groups) == 17*m
    assert sum(map(len, groups)) == len(set.union(*groups))
    for j in set.union(*groups):
        assert len({p.token(i)[j] for i in range(1, m)}) == 1
    assert p.gate(base[0], p.token(1), "0")[0][ix] != p.gate(base[0], p.token(2), "0")[0][ix]

    # Forge a second selected cell. It is invisible at the target under the
    # new law and makes the previous parser reset under the full law.
    y = list(base[0])
    y[rel(0, 0, 1)] = "1"
    assert rel(0, 0, 1) not in READ[ix]
    fake = tuple(y)
    assert reduced(fake, p.token(1), "0")[ix] != p.gate(fake, p.token(1), "0")[0][ix]
    return len(groups)

def sharp_test():
    x = list(p.controls())[1][0]
    ix = ID[x]
    colour = p.COLS[len(p.HEADER)+p.BITS-4]
    assert colour[ix] == "1" and all(colour[t] == "0" for t in TOKENS)
    zero = p.gate(p.LO, p.LO, "0")[0]
    reset = p.gate(zero, zero, "0")[0]
    assert [j for j, v in enumerate(reset) if v == "1"] == [1]
    prepare = p.chain(x, p.GROUP[0])
    a, b, op = prepare[-1]  # the last mark is colour
    assert b == p.LO
    assert p.gate(a, b, op)[0][ix] != p.gate(a, reset, op)[0][ix]

    def filled(last):
        z = zero
        for i, row in enumerate(unpack(x)):
            z = p.gate(z, p.token(i), "0")[0]
            for j, cell in enumerate(row):
                if j in p.NAME:
                    cmd, bit = p.token(int(cell, 2)), "0"
                else:
                    cmd = last if (i, j) == (m-1, 15) else p.LO
                    bit = "1"
                z = p.gate(z, cmd, bit)[0]
        return z

    tests = 0
    for qs in [set(p.T[4:p.BASE]), *Q]:
        qrows = {ID[v] for v in qs}
        constant = {colour[r] for r in qrows}
        assert len(constant) == 1
        qbit = next(iter(constant))
        for c, others in ((0, 0), (0, 1), (1, 0), (1, 1)):
            # A status bit of weight two requires a mark, weight one does not.
            rows = {1, ix} | qrows | {j for j, _ in WANT[ix]}
            rows |= {unary(4-(c if i == 0 else others), i) for i in V}
            assert len(rows - {ix}) == 18*m
            last = p.LO if c else (p.HI if others else colour)
            z = filled(last)
            if others:
                for i in range(1, m):
                    z = p.gate(z, p.token(i), "0" if c else qbit)[0]
            if c:
                z = p.gate(z, colour, "1")[0]
            assert p.decode(z) is not None and p.decode(colour) is None
            assert all(z[j] == colour[j] for j in rows)
            assert p.gate(a, z, op)[0][ix] != p.gate(a, colour, op)[0][ix]
            tests += 1
    return tests


def reset_test():
    # A single completed address feeds a sequence of 16 reconverging
    # diamonds. The stored left input index is shared at each branch.
    target = list(p.controls())[1][0]
    path = p.chain(target, p.GROUP[0])
    dag = [(op, prev if j == 0 else j-1, token)
           for j, (prev, token, op) in enumerate(path)]
    for _ in range(16):
        i = len(dag)-1
        dag.extend([("0", i, p.HI), ("1", i, p.LO), ("0", i+1, i+2)])
    depth = []
    for op, a, b in dag:
        # No NOTs in this example. Terminal tuple arguments are invalid
        # as states, and binary results (integer references) are positive.
        parents = [q for q in (a, b) if isinstance(q, int)]
        depth.append(1+depth[parents[0]] if len(parents) == 1 else 0)
    spacing = 18*m-1
    residue = min(range(spacing), key=lambda r: sum(d % spacing == r for d in depth))
    cuts = {j for j, d in enumerate(depth) if d % spacing == residue}
    assert len(cuts) <= len(dag)//spacing

    def evaluate(sites):
        wires, ordinary_values, errors = [], [], set()
        for i, (op, a, b) in enumerate(dag):
            def fetch(bank, q):
                return bank[q] if isinstance(q, int) else q
            merge = min if op == "0" else max
            ordinary = tuple(map(merge, fetch(ordinary_values, a), fetch(ordinary_values, b)))
            u, v = fetch(wires, a), fetch(wires, b)
            result = reduced(u, v, op)
            errors.update(x for x in range(NT, len(p.D)) if result[x] != merge(u[x], v[x]))
            if i in sites:
                result_after = reduced(result, result, "1")
                assert result_after[NT:] == result[NT:] and p.decode(result_after) == p.empty()
                result = result_after
                ordinary = tuple(map(max, ordinary, ordinary))
            ordinary_values.append(ordinary)
            wires.append(result)
        return ordinary_values, errors

    old, spoiled = evaluate(set())
    new, clean = evaluate(cuts)
    assert old == new and spoiled == {ID[target]} and not clean
    print(f"{len(dag)} physical gates, {len(cuts)} shared resets, "
          f"{len(spoiled)} outside error before, {len(clean)} after")


def run():
    reset_test()
    groups = mark_test()
    print(f"{sharp_test()} collisions at budget {18*m}")
    pulls = []
    for g in p.GROUP:
        inv = tuple(g.index(i) for i in V)
        pull = [ID[p.renamed(x, inv)] for x in p.D]
        assert all({pull[j] for j in READ[x]} == READ[pull[x]] for x in range(len(p.D)))
        pulls.append(pull)

    gates = []
    for i, target in enumerate(p.EXT):
        path = p.chain(target, p.GROUP[i % len(p.GROUP)])
        for a, b, op in path:
            assert p.gate(a, b, op)[0] == reduced(a, b, op)
        gates.extend(path)
    random = Random(20261229)
    extra = []
    for _ in range(20):
        a, b, op = random.choice(gates)
        malformed = tuple("010") + tuple(random.choices("01", k=len(p.D)-3))
        extra += [(a, b, op), (p.flip(a), b, op), (malformed, b, op), (a, a, op)]
    for a, b, op in extra:
        got = reduced(a, b, op)
        assert got == reduced(b, a, op)
        for pull in pulls:
            def act(u):
                return tuple(u[i] for i in pull)
            assert reduced(act(a), act(b), op) == act(got)

    print(f"m={m}, outputs={len(p.D)}, other addresses <= {max(map(len, READ))-1}")
    print(f"{len(p.EXT)} chains, {len(gates)} transitions, "
          f"{len(pulls)*len(extra)} equivariance checks, {groups} disjoint contrasts")


if __name__ == "__main__":
    run()
