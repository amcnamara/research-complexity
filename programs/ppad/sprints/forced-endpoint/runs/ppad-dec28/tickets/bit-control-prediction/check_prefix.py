"""Check locality and ALL mutual pairs of the three stages on small traces."""

from itertools import combinations, product


def step(f, t):
    u, v, w = t
    return (f, u & (1 - w), v)


def triples():
    choices = tuple(product(range(2), repeat=3))
    for f, g, x, y in product(range(2), range(2), choices, choices):
        assert (step(f, x) == y and step(g, y) == x) == (not any((f, g, *x, *y)))
    return 4 * len(choices) ** 2


def code(s, gates):
    # Each entry is (old pins, Boolean table). Pins are shared explicitly.
    def var(key):
        return ((key,), (0, 1))

    def binary(x, y, op):
        return ((x, y), tuple(op(a, b) for a, b in product(range(2), repeat=2)))

    zero = ((), (0,))
    phases = ("U", "A", "B", "C")
    names = (*phases, "tag",
             *(ph + f + str(i) for ph in "ABC" for f in "mxr" for i in range(s)))
    S = {key: zero for key in names}
    P = S.copy()
    either = lambda a, b: a | b
    both = lambda a, b: a & b
    stray = lambda a, b: a & (1 - b)

    S.update(A=binary("U", "C", either), tag=var("U"), B=var("A"), C=var("B"))
    P.update(U=binary("U", "tag", either), A=var("B"), B=var("C"), C=var("Am0"),
             tag=binary("B", "Bm0", stray))

    for i in range(s):
        j = str(i)
        prev, nxt = str(i - 1), str(i + 1)
        S["Am" + j] = var("Cm" + prev if i else "C")
        S["Ax" + j] = var("Cr" + j)  # Cr is y in the note
        S["Bm" + j] = var("Am" + j)
        S["Bx" + j] = var("Ax" + j)
        S["Cm" + j] = var("Bm" + j)
        S["Cx" + j] = var("Bx" + j)
        S["Cr" + j] = binary("Bm" + prev if i else "B", "Br" + j, both)
        P["Am" + j] = var("Bm" + j)
        P["Ax" + j] = binary("Bm" + j, "Br" + j, both)
        P["Ar" + j] = var("Br" + j)
        P["Bm" + j] = var("Cm" + j)
        P["Bx" + j] = binary("Cm" + j, "Cr" + j, both)
        if i + 1 < s:
            P["Cm" + j] = var("Am" + nxt)
            P["Cx" + j] = binary("Am" + nxt, "Ax" + j, both)
        P["Cr" + j] = binary("Am" + j, "Ar" + j, both)
        for proposal, slot, arg, first in (
                (S, "Ar", "Cr", S["A"]),
                (S, "Br", "Ax", var("A")),
                (P, "Br", "Cx", var("C"))):
            if i:
                x, y, table = gates[i - 1]
                assert x < i and y < i and not table[0]
                term = ((arg + str(x), arg + str(y)), table)
            else:
                term = first
            proposal[slot + j] = term

    forbid = [binary(x, y, both) for x, y in combinations(phases, 2)]
    forbid.extend(binary(key, "A" if key == "tag" else key[0], stray)
                  for key in names if key not in phases)
    forbid.extend(binary(ph + "m" + str(i + 1), ph + "m" + str(i), stray)
                  for ph in "ABC" for i in range(s - 1))
    forbid.extend(var(ph + "m" + str(s - 1)) for ph in "BC")
    for pins, table in (*S.values(), *P.values(), *forbid):
        assert set(pins) <= set(names) and len(table) == 2 ** len(pins) <= 4

    def val(d, term):
        pins, table = term
        ix = 0
        for key in pins:
            ix = 2 * ix + d[key]
        return table[ix]

    def run(d, proposal):
        return {key: val(d, term) for key, term in proposal.items()}

    def legal(d):
        return not any(val(d, f) for f in forbid)

    return names, run, legal, S, P


def check(gates):
    s = len(gates) + 1
    names, run, legal, S, P = code(s, gates)
    off = {key: 0 for key in names}
    origin = dict(off, U=1)

    def state(ph, t, x, r, tag=0):
        d = dict(off, tag=tag)
        d[ph] = 1
        for f, bits in zip("mxr", ([int(i < t) for i in range(s)], x, r)):
            d.update({ph + f + str(i): v for i, v in enumerate(bits)})
        return d

    def clean():
        yield off
        yield origin
        for ph in "ABC":
            for t in range(s + int(ph == "A")):
                for bits in product(range(2), repeat=2*s + int(ph == "A")):
                    yield state(ph, t, bits[:s], bits[s:2*s], *bits[2*s:])

    def calc(x):
        return [1] + [table[2*x[l] + x[r]] for l, r, table in gates]

    c = [0] * s
    for j in range(s):
        c[j] = calc(c)[j]

    def pref(t):
        return c[:t] + [0] * (s - t)

    path = [origin]
    for t in range(s + 1):
        x = pref(t)
        path.append(state("A", t, x, calc(x), int(t == 0)))
        if t < s:
            path.extend((state("B", t, x, calc(x)), state("C", t, x, pref(t+1))))

    key = lambda d: tuple(d[j] for j in names)
    wanted = {(key(a), key(b)) for a, b in zip(path, path[1:])} | {(key(off), key(off))}
    assert len(wanted) == 3*s + 2
    assert run(origin, P) == origin and run(path[1], P) == origin
    assert path[-1]["Am0"] == 1
    found, count = set(), 0
    for d in clean():
        count += 1
        assert legal(d)
        y = run(d, S)
        if legal(y) and run(y, P) == d:
            found.add((key(d), key(y)))
    assert found == wanted
    return count, len(found)


if __name__ == "__main__":
    print("triple cases", triples())
    trials = states = edges = 0
    tables = [tuple((0, *bits)) for bits in product(range(2), repeat=3)]
    for s in range(1, 5):
        for table in tables:
            for bit in (0, 1):
                gates = [(0, 0, table), (0, 1, (0, bit, bit, 0)), (1, 2, table)]
                count, size = check(gates[:s-1])
                trials += 1
                states += count
                edges += size
    print("trials", trials, "core states", states, "mutual pairs", edges)
