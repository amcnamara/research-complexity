"""Exact local tests. Run with python3 -B verify.py inside the checkout."""

from collections import Counter
from hashlib import sha256
from itertools import permutations, product
from math import comb, perm
from pathlib import Path
from runpy import run_path
from subprocess import check_output
from tempfile import TemporaryDirectory

PIN = "f7ab8a78912dbadd3921825716f27799f513d98a"
PORTS = "programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift/ports.py"
DIGEST = "0115545cf17547781eb9178234658b721da2b0e78754d0eef380781cb2957ea1"


def pinned_ports():
    data = check_output(["git", "show", f"{PIN}:{PORTS}"])
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("unexpected pinned source")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "ports.py"
        path.write_bytes(data)
        return run_path(str(path))


def sites(p, twist):
    """Independent incidence order, port variables, and falsifying partial words."""
    parts = (p-1, 2*p-1)
    for side in (0, 1):
        d = parts[1-side]
        for v in range(parts[side]):
            order = list(range(d))
            if twist:
                order = [(v-k) % d for k in order]
            prefix = [("s", side, v, i) for i in range(d)]
            for i, u in enumerate(order):
                edge = ("x", u, v) if side else ("x", v, u)
                if i == 0:
                    bits = (prefix[i], edge)
                    bad = ((0, 1), (1, 0))
                else:
                    bits = (prefix[i], edge, prefix[i-1])
                    bad = ((0, None, 1), (0, 1, None), (1, 0, 0), (None, 1, 1))
                yield (side, v, i), bits, bad
            yield (side, v, d), (prefix[-1], None), ((0, None),)


def failed(word, pattern):
    return all(b is None or x == b for x, b in zip(word, pattern, strict=True))


def wiring(p, twist, parent):
    """Generate the external connections without using the parent's numbering loop."""
    left, right = p-1, 2*p-1
    roots = [("root", j) for j in range(p)]
    blocks = list(sites(p, twist))
    endpoint = {}
    for site, bits, _ in blocks:
        side, v, _ = site
        terminal = bits[1] is None
        for j, key in enumerate(bits):
            if key is None:
                key = ("fixed", v)
            incoming = (j == 0) == bool(side ^ terminal)
            assert (key, incoming) not in endpoint
            endpoint[key, incoming] = site + (j,)
    for j, root in enumerate(roots):
        endpoint[("fixed", left+j), False] = root
    keys = {k for k, _ in endpoint}
    wires = {(endpoint[k, False], endpoint[k, True]) for k in keys}
    assert len(wires) == len(keys) == 3*left*right + right
    if not twist:
        old_roots, fixed, variable = parent["wire"](left, right)
        assert roots == old_roots and wires == set(fixed + variable)
    succ, pred = dict(wires), {v: u for u, v in wires}
    assert len(succ) == len(pred) == len(wires)
    assert succ.keys().isdisjoint(pred)

    # Each entry stores a local truth table of the two proposals and label validity.
    read, table = {}, {}
    for site, bits, clauses in blocks:
        side, _, i = site
        variables = tuple(k for k in bits if k is not None)
        for row in product((0, 1), repeat=len(variables)):
            word = row if len(row) == len(bits) else row + (1,)
            vertices, arcs, _ = parent["patch"]((left if side else right), i, side, word)
            assert vertices == list(range(len(bits) + 2*len(clauses)))
            for j in vertices:
                v = site + (j,)
                out = [site + (b,) for a, b in arcs if a == j]
                inc = [site + (a,) for a, b in arcs if b == j]
                if j < len(bits) and word[j]:
                    if v in succ:
                        out.append(succ[v])
                    else:
                        inc.append(pred[v])
                assert len(out) <= 1 and len(inc) <= 1
                assert v not in out + inc and len(set(out + inc)) == len(out + inc)
                valid = j >= len(bits) and failed(word, clauses[(j-len(bits))//2])
                read[v] = variables
                table.setdefault(v, {})[row] = (
                    (out or [v])[0], (inc or [v])[0], frozenset(out + inc), valid
                )
    for j, v in enumerate(roots):
        undirected = {succ[v]}
        if j:
            undirected.add(roots[j+1 if j % 2 else j-1])
        read[v] = ()
        table[v] = {(): (succ[v], v, frozenset(undirected), False)}

    def state(v, assignment):
        return table[v][tuple(assignment[k] for k in read[v])]

    # For each vertex cover all assignments to its bits and the bits of every
    # possible counterparty. No other variable can affect this endpoint predicate.
    cases = Counter()
    for v in table:
        near = {v}
        for s, t, nbr, _ in table[v].values():
            near.update((s, t))
            near.update(nbr)
        scope = sorted({i for u in near for i in read[u]})
        assert len(scope) <= 5 and len(read[v]) <= 3
        for row in product((0, 1), repeat=len(scope)):
            cases[len(scope)] += 1
            values = dict(zip(scope, row, strict=True))
            s, t, nbr, valid = state(v, values)
            out = state(s, values)[1] == v
            inc = state(t, values)[0] == v
            assert out == (s != v) and inc == (t != v)
            assert out or inc
            if v in roots:
                assert out and not inc
            elif not out or not inc:
                assert valid
            mutual = {u for u in nbr if v in state(u, values)[2]}
            assert nbr == mutual and v not in nbr and 1 <= len(nbr) <= 2
            if v == roots[0]:
                assert len(nbr) == 1
            elif len(nbr) != 2:
                assert valid
    n = 3*left*right
    assert sum(c * 2**(n-k) for k, c in cases.items()) == len(table) * 2**n
    assert len(table) <= 11*(2*left*right + left+right) + p
    print("wiring", p, "twisted" if twist else "standard",
          "vertices", len(table), "local tests", sum(cases.values()), "bits", n)


def pointer_test(n):
    """All one-sided proposals, with possible self pointers. Root zero by symmetry."""
    vertices = range(n)
    tested = 0
    for w in product(vertices, repeat=2*n):
        s, t = w[:n], w[n:]
        edges = {(v, s[v]) for v in vertices if t[s[v]] == v}
        total = 0
        for v in vertices:
            inc, out = sum(b == v for _, b in edges), sum(a == v for a, _ in edges)
            charge = (v == 0) + inc - out
            required = (not out or inc) if v == 0 else (not out or not inc)
            assert charge == 0 or required
            total += charge
        assert total == 1
        tested += 1
    return tested


def moments(p, twist):
    """Use all full injections. Test all low-width terminal refinements by positive
    monomials in the original edge and prefix bits. Every complement expands in them.
    """
    left, right = p-1, 2*p-1
    n, m = 3*left*right, 64*p
    blocks = list(sites(p, twist))
    total = perm(right, left)
    assert total % p and m % p == 0
    ones = Counter()
    for row, f in enumerate(permutations(range(right), left)):
        z = {("x", i, j): int(j == f[i]) for i, j in product(range(left), range(right))}
        for (side, v, _), bits, clauses in blocks:
            if bits[1] is None:
                assert failed((z[bits[0]], 1), clauses[0]) == (side == 1 and v not in f)
                continue
            z[bits[0]] = z[bits[1]] + (z[bits[2]] if len(bits) == 3 else 0)
            word = tuple(z[b] for b in bits)
            assert all(b in (0, 1) for b in word)
            assert not any(failed(word, c) for c in clauses)
        assert len(z) == n
        for key, bit in z.items():
            if bit:
                ones[key] |= 1 << row
    assert len(ones) == n

    def audit(mask, rest, start, remaining):
        assert mask.bit_count() % p == 0
        if remaining == 0:
            return 1
        return 1 + sum(audit(mask & rest[j], rest, j+1, remaining-1)
                       for j in range(start, len(rest)))

    tested = 0
    for j in range(right):
        terminal = ("s", 1, j, left-1)
        missed = ((1 << total) - 1) ^ ones[terminal]
        rest = [value for k, value in ones.items() if k != terminal]
        tested += audit(missed, rest, 0, p-2)
        # At width p we can specify every chosen edge and isolate one injection.
        for i, dest in enumerate(k for k in range(right) if k != j):
            if i == left:
                break
            missed &= ones[("x", i, dest)]
        assert missed.bit_count() == 1
    assert tested == right * sum(comb(n-1, k) for k in range(p-1))
    assert m**p > 3**p * comb(n, p)
    print("moments", p, "twisted" if twist else "standard",
          "injections", total, "tests", tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    parent = pinned_ports()
    print("proposal counts", [pointer_test(n) for n in range(1, 5)])
    for prime in (3, 5):
        for permuted in (False, True):
            wiring(prime, permuted, parent)
            moments(prime, permuted)
