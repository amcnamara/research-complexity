"""A default-language product failure through the lift and pin. Run from this checkout."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from subprocess import check_output

PIN = "89c7b5c21b038e656f417e72c55e2bb2dc55deec"
SOURCE = "programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py"
ROOT = next(p.parent for p in Path(__file__).resolve().parents if p.name == "programs")
assert (ROOT/SOURCE).read_bytes() == check_output(["git", "show", PIN+":"+SOURCE], cwd=ROOT)
spec = spec_from_file_location("tables_at_pin", ROOT/SOURCE)
ref = module_from_spec(spec)
spec.loader.exec_module(ref)


def hit(x):
    return any((x >> i & 1) and (x >> (3+j) & 1)
               for i in range(3) for j in range(3) if i != j)


def high(x):
    return bool(x & (x >> 3) & 7)


def profile(s, out, keep, rows):
    ins, ext = ref.supports(s, out)
    tab = {v: ref.Table(ins[v], ext[v], keep, v in s.gates and v not in rows)
           for v in ins}
    failures = []
    for v, (op, a, b) in s.gates.items():
        if not tab[v].columns:
            assert not tab[a].columns and not tab[b].columns
        elif op == "&" and tab[a].columns and tab[b].columns:
            for c in tab[v].c:
                try:
                    ref.grid(tab[a], tab[b], c, keep)
                except ref.GridFailure as err:
                    failures.append((v, err.args[0]))
    return tab, failures


def producer():
    p = ref.Positive(10)

    def b():
        return p.add("&", p.fold("|", range(2, 5)), p.fold("|", range(5, 8)))

    def pairs(eq):
        return p.fold("|", [p.add("&", 2+i, 5+j) for i in range(3) for j in range(3)
                            if (i == j) == eq])

    def bank():
        return p.add("|", p.add("&", 8, 10), p.add("&", 9, 11))

    base = b()
    old, misses = profile(p, base, lambda x: not high(x), set())
    assert misses == [(base, 6)]
    old_nodes = set(p.gates)
    selected = p.add("&", base, 1)
    collision = p.add("|", p.add("&", 8, 9), p.add("&", 10, 11))
    extra = p.add("|", pairs(False), p.add("&", b(), collision))
    rejected = p.add("&", pairs(True), extra)
    join = p.add("|", selected, rejected)
    before = set(p.gates)
    y = bank()
    rows = set(p.gates) - before
    out = p.add("&", y, join)

    def keep(z):
        # On all complete proofs the clipped guard is exactly the old guard.
        return not high(z)

    new, errors = profile(p, out, keep, rows)
    assert errors == misses
    for v in old_nodes:
        assert old[v].rows.keys() == new[v].rows.keys()
        assert set(old[v].cols.values()) == set(new[v].cols.values())
        assert len(old[v].r) == len(new[v].r) and len(old[v].c) == len(new[v].c)
    assert len(new[extra].c) == len(new[rejected].c) == 0
    assert max(len(t.keys) for t in new.values()) == max(len(t.keys) for t in old.values()) == 3
    assert all(len(t.keys) <= 1 for v, t in new.items() if v not in old_nodes)
    # Dropping the high guard admits a proof on the extra branch.
    assert any(keep(z) for z in new[extra].rows)
    ins, _ = ref.supports(p, out)
    proofs = ins[out]
    for z in range(1024):
        x, ports = z & 63, z >> 6
        B = bool((x & 7) and (x >> 3))
        P = bool(ports & (ports >> 2) & 3)
        W = ports & 3 == 3 or ports >> 2 == 3
        values = p.evaluate([z >> i & 1 for i in range(10)], 1)
        assert values[out] == (P and B)
        assert values[base] == B and values[rejected] == (high(x) and (hit(x) or (B and W)))
        if z in proofs:
            assert P and B
        J = any(u & z == u and keep(u) for u in proofs)
        assert (P and values[rejected] or J) == (P and (hit(x) or (B and W)))
    for word in (5, 10):
        retained = {u for u in proofs if not (u >> 6 & ~word)}
        assert all(u >> 6 == word for u in retained)
        assert {u & 63 for u in retained if keep(u)} == {x for x in ins[base] if keep(x)}
    print("table gates, distinct supports, width, missed columns, missed entries, inputs",
          len(p.gates), len(proofs), max(len(t.keys) for t in new.values()),
          len(errors), errors[0][1], 1024)


def controls():
    # Q = a or b or c, B = a or b, G = b or c, A = f = a.
    # L only accepts an a proof of Q. A blind AND with B loses consistency.
    choices = {(q, b): q == 1 for q in (1, 2, 4) for b in (1, 2)}
    assert {v for (q, b), v in choices.items() if q | b == 3} == {True, False}
    for z in range(8):
        if not z & 6:
            assert bool(z) == bool(z & 3)
    # Reversed guard on the path of length two. Check low agreement and
    # whether the weaker all-accepted choice already covers every positive.
    missed = []
    for z in range(64):
        zero, one = z & 7, z >> 3
        D, C = (zero | one == 7), bool(zero & one)
        G = bool(zero & 3 and zero & 6)
        R = bool(one & 3 == 3 or one & 6 == 6)
        F = D and (C or not G)
        assert F == (D and (C or R))
        if not G:
            assert F == D == (D and R)
        if F and not R:
            missed.append(z)
    assert 15 in missed
    print("weak reversed-guard positives missed on 64 words", len(missed))


if __name__ == "__main__":
    producer()
    controls()
