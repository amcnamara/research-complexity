"""Finite structural checks on specified graphs only. Run with Python 3.12+."""
from itertools import product

BITS = (0, 1)


def small_examples():
    # Exact mutual edges. Unspecified proposals are to self.
    def proposals(size, edges):
        s, p = list(range(size)), list(range(size))
        for u, v in edges:
            s[u], p[v] = v, u
        return s, p

    def check(s, p, expect, permissive):
        assert p[0] == p[s[0]] == 0 and s[0] != 0
        bad_f = {x for x in range(len(s)) if p[s[x]] != x}
        bad_r = {x for x in range(1, len(s)) if s[p[x]] != x}
        assert bad_f ^ bad_r == expect
        assert bad_f | bad_r == permissive

    s, p = proposals(4, [(0, 1)])
    s[2] = p[2] = 0
    check(s, p, {1}, {1, 2})

    # LSZ on the three-bit example with no validity predicates.
    s, p = proposals(8, [(0, 4), (5, 6)])
    s[4] = 0
    check(s, p, {4, 5, 6}, {4, 5, 6})
    vertices = list(product(range(8), repeat=2))
    phi = {(u, w): (w ^ s[u], u ^ p[w ^ s[u]]) for u, w in vertices}
    inv = {(v, y): (y ^ p[v], v ^ s[y ^ p[v]]) for v, y in vertices}
    assert all(inv[phi[x]] == x for x in vertices)
    pred = {x: (inv[x][0], 0) for x in vertices}
    assert pred[0, 0] == pred[phi[0, 0]] == (0, 0) != phi[0, 0]
    raw = {x for x in vertices if x != (0, 0) and
           ((pred[phi[x]] == x) != (phi[pred[x]] == x))}
    assert raw == {(0, 4), (5, 0), (6, 3)}
    assert {x[0] if pred[phi[x]] == x else inv[x][0] for x in raw} == {4, 5, 6}

    # Repeated inner key. One fixed pair of gate replies in each evaluation.
    inner = (4, 5, 6)
    check(*proposals(8, [(0, 4), (5, 6)]), set(inner), set(inner))
    for x, y in product(inner, repeat=2):
        assert x >> 2 == y >> 2 == 1
        target = 1 if x == y else 2
        check(*proposals(4, [(0, target)]), {target}, {target})
        assert target >> 1 == (x != y)
    print("Isolate, LSZ mixed image and nine repeated-query pairs passed")


# Second construction on a two-bit domain with F = G = (1-a, b).
# An optional failed test b excludes half the names. On this tiny network
# o = !a, i = a, r = (!a && !b). There are two gates at depth one.
# Stored shifted trace is (a, b, a, b, a OR b) after the mask at 00.
CUTS = (0, 2, 4, 5)
LAST = len(CUTS) - 1
ZERO = (0,) * 5
U = ("U",)
OFF = ("off",)


def trace(a, b):
    return a, b, a, b, a | b


def write(old, length, supply=None, copy_fault=False):
    # Absent higher wires are immaterial, including on growth by one layer.
    a, b, c, d, _ = old + (0,) * (5 - len(old))
    first = old[:2] if supply is None else (1 - supply[2], supply[1])
    if copy_fault and len(old) == 5:
        return (first + old[2:])[:length]
    return (first + (a, b, c | d))[:length]


def z(u):
    return "Z", u, 1 - u[4]


def step(state, forward, fault=False):
    # Equivalent on a single active slot with all inactive data zero.
    # Each tuple for T or E stores the full register first.
    tag = state[0]
    if state == OFF:
        return OFF
    if state == U:
        return z(ZERO) if forward else U
    if tag == "Z":
        _, u, marker = state
        if forward:
            return ("T", 0, u, ()) if u[2] == 0 else OFF
        if marker:
            return U if u[0] == 0 else None  # two activities
        return ("E", 0, u, ()) if u[0] else OFF
    _, level, full, part = state
    growing = forward == (tag == "T")
    refreshed = write(full, 5, copy_fault=fault)
    if growing and level == LAST:
        other = "E" if forward else "T"
        return other, level, write(part, 5, full), refreshed
    if not growing and level == 0:
        return "Z", refreshed, 0 if forward else 1 - full[4]
    dest = level + (1 if growing else -1)
    return tag, dest, refreshed, write(part, CUTS[dest], full)


def clean(state, restrict):
    if state is None:
        return False
    if state in (OFF, U):
        return True
    tag = state[0]
    full = state[1] if tag == "Z" else state[2]
    if restrict and full[1]:
        return False
    if tag == "T":
        return full[2] == 0
    if tag == "E":
        return full[0] == 1
    return True


def states():
    yield OFF
    yield U
    for full in product(BITS, repeat=5):
        for marker in BITS:
            yield "Z", full, marker
        for tag in ("T", "E"):
            for j, size in enumerate(CUTS):
                for part in product(BITS, repeat=size):
                    yield tag, j, full, part


def expected_edges(restrict):
    yield OFF, OFF
    yield U, z(ZERO)
    for b in ((0,) if restrict else BITS):
        x, y = trace(0, b), trace(1, b)
        path = [z(x)]
        path.extend(("T", j, x, y[:limit]) for j, limit in enumerate(CUTS))
        path.extend(("E", j, y, x[:CUTS[j]]) for j in range(LAST, -1, -1))
        path.append(z(y))
        yield from zip(path, path[1:])


def reciprocal(restrict, fault=False):
    for x in states():
        y = step(x, True, fault)
        if clean(x, restrict) and clean(y, restrict) and step(y, False, fault) == x:
            yield x, y


def check_layers():
    # Projection.lean separately treats arbitrary guard triples.
    for restrict in (False, True):
        edges = set(reciprocal(restrict))
        assert edges == set(expected_edges(restrict))
        assert step(U, False) == U
        faulty = set(reciprocal(restrict, True))
        extra = faulty - edges
        ends = {x for x, y in faulty} ^ {y for x, y in faulty}
        assert len(ends) == (26 if restrict else 52)
        assert any(x[0] in ("T", "E") for x in ends)
        assert extra  # replacing full-register refresh by copy leaks a pair
        print("restricted", restrict, "core names", sum(1 for _ in states()),
              "mutual edges", len(edges), "extra with copying", len(extra), "faulty endpoints", len(ends))


if __name__ == "__main__":
    small_examples()
    check_layers()
