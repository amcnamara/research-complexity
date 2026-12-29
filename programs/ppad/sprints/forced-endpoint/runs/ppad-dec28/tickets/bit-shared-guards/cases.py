"""Enumerate the two printed families, their sensitive pairs and the seven probes."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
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
Z, O = p.ZERO, p.ONE


def width(w):
    p.M, p.W = 1 << w, w
    p.V = range(p.M)
    p.HEADER = "1"*w + "0" + "1"*w
    p.BITS = 6 + 2*w
    p.N = len(p.HEADER) + 2*p.M*p.BITS


def probes(a, k):
    v = [Z]+[O]*(p.M-1)
    e = [O]+[Z]*(p.M-1)
    z = [Z]*p.M
    s = [((a,), "10"), ((0, a), "1110"), ((a, 0), "1001")]
    r = [((a,), "01"), ((a, k), "0001"), ((k, a), "0110")]
    return [p.pack(v, z)] + [p.pack([q]*p.M, z) for q in s] + [
        p.pack(e, [q]*p.M) for q in r]


def pair(side, i, j, slot):
    s, r = [Z]*p.M, [Z]*p.M
    s[0], s[i] = ((i,), "01"), O
    words = []
    for label in (0, 1):
        if side == 0:
            a = i if label else j
            s[j] = ((0, a), "0100") if slot else ((a, 0), "0010")
            r[i] = ((j,), "01")
        else:
            a = 0 if label else j
            r[i] = ((i, a) if slot else (a, i)), "0001"
        words.append(p.pack(s, r))
    return words


def family():
    labels = {}
    essential = set()
    for i, j in permutations(range(1, p.M), 2):
        for side, slot in product((0, 1), repeat=2):
            words = pair(side, i, j, slot)
            for b, x in enumerate(words):
                assert labels.setdefault(x, b) == b
            diff = {k for k, (a, b) in enumerate(zip(*words)) if a != b}
            delta = j if side else i ^ j
            base = len(p.HEADER) + (p.M+i if side else j)*p.BITS + 2 + slot*p.W
            assert diff == {base+h for h, d in enumerate(p.bits(delta, p.W)) if d == "1"}
            if len(diff) == 1:
                essential.update(diff)
    n = p.M-1
    assert len(labels) == 6*n*n-4*n
    assert len(essential) == 4*(p.M-2)*p.W
    return labels, essential


def check(w):
    width(w)
    m, h = p.M, len(p.HEADER)
    special = probes(m-1, 1)
    orbit = {x for a, k in permutations(range(1, m), 2) for x in probes(a, k)}
    labels, essential = family()
    assert orbit.isdisjoint(labels)
    fixed = set(range(h)) | {h+(m+i+1)*p.BITS-4 for i in p.V}
    for j, sign in product(range(p.N), (0, 1)):
        seen = {int(x[j]) ^ sign for x in special}
        assert seen == {int(x[j]) ^ sign for x in orbit}
        assert (len(seen) == 1) == (j in fixed)
    for x in orbit:
        assert len(p.graph(x)[0]) == 1
    # Adjacent transpositions generate all permutations fixing colour.
    for i in range(1, m-1):
        g = list(p.V)
        g[i], g[i+1] = g[i+1], g[i]
        assert {p.renamed(x, g) for x in orbit} == orbit
        assert {p.renamed(x, g): b for x, b in labels.items()} == labels
    for x, b in labels.items():
        edges, colours = p.graph(x)
        assert len(edges) == 1+b and colours == {b}
        rows = p.read(x)
        assert any(q[0] for q in rows[:m]) and any("1" in q[1] for q in rows[m:])
        live = [i for i, q in enumerate(rows[m:]) if "1" in q[1]]
        i, = live
        names = rows[m+i][0]
        if len(names) == 1:
            pair_names, = [args for args, _ in rows[1:m] if len(args) == 2]
            assert (i in pair_names) == b
        else:
            assert (0 in names) == b
    print(f"m={m}, N={p.N}, E={len(labels)}, sensitive={len(essential)}, "
          f"test orbit union={len(orbit)}, constant positions={len(fixed)}")


if __name__ == "__main__":
    check(2)
    check(3)
