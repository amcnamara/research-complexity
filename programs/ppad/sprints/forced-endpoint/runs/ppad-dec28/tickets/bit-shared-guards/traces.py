"""Replay the reset and override branches on printed inputs and shared DAGs."""
import sys
from pathlib import Path
from subprocess import check_output
from cases import family, probes, ROOT, p

PARENT = Path(__file__).resolve().parent.parent / "bit-generated-probes"
PIN = "02e2a825b48e84a37b6d01fa855d61b54dd5764c"
for name in ("prints", "replay", "faces", "face_replay"):
    src = PARENT / (name + ".py")
    assert src.read_bytes() == check_output(
        ["git", "show", f"{PIN}:{src.relative_to(ROOT)}"], cwd=ROOT)
sys.path.insert(0, str(PARENT))
from face_replay import ROWS, LOSS, T, PERMITTED, MASK, POSITIONS  # noqa: E402

E = set(family()[0])
SEVEN = probes(p.M-1, 1)
X = sorted(set(ROWS.values()) | E | set(SEVEN))
ID = {x: 1 << i for i, x in enumerate(X)}
ALL = (1 << len(X))-1
COMMON = sum(ID[x] for x in E)
SMALL = sum(ID[x] for x in (T | LOSS).values())
assert not COMMON & SMALL
FLIP = ID[T["flip", 0]]
TAG = [ID[T["tag", j]] for j in range(3)]
PHASE = sum(ID[T["phase", j]] for j in range(5))
TEST = sum(ID[x] for x in SEVEN)
PREFETCH = max(len((set(SEVEN) | {ROWS[k] for k in qs}) - {ROWS[r]})
               for r, qs in PERMITTED.items())
assert PREFETCH <= 54


def raw(i):
    return sum(ID[x] for x in X if x[i] == "1")


def classify(a):
    code = tuple(int(bool(a & m)) for m in TAG)
    if code in ((0, 1, 0), (1, 0, 1)):
        decoded = a if not code[0] else ALL ^ a
        return "guard" if decoded & PHASE == PHASE else "plain"
    return "constant" if a & TEST in (0, TEST) else "raw"


# Only exercise DAGs which cannot launch a machine instruction. The one
# token used as a raw signal below is consumed only in a raw-raw gate.
SELECTORS = {raw(i) for i in POSITIONS+MASK}


def gate(op, a, b):
    if op == "!":
        return ALL ^ a, 0
    merge = (a & b) if op == "&" else (a | b)
    classes = {classify(a), classify(b)}
    guard = "constant" in classes
    if not guard and "plain" in classes:
        assert a not in SELECTORS and b not in SELECTORS
    val = (merge & (ALL ^ SMALL)) | TAG[1] | (FLIP & ~merge)
    if guard:
        val |= PHASE
    elif "plain" in classes:
        val ^= COMMON
    assert classify(val) == ("guard" if guard else "plain")
    return val, merge ^ val


def ordinary(op, a, b):
    return (ALL ^ a) if op == "!" else (a & b) if op == "&" else (a | b)


def orders(graph, seen=()):
    if len(seen) == len(graph):
        yield seen
    for name, (_, a, b) in graph.items():
        if name not in seen and all(x not in graph or x in seen for x in (a, b)):
            yield from orders(graph, seen + (name,))


def check(graph, expected_dirty, monitored=()):
    terms = {"0": 0, "1": ALL, "p": raw(POSITIONS[0])}
    for i, name in enumerate("abcd"):
        terms[name] = raw(len(p.HEADER)+(1+i//2)*p.BITS+2+i%2)
    exact = terms.copy()
    approx = terms.copy()
    dirty = set()
    for name, (op, a, b) in graph.items():
        exact[name] = ordinary(op, exact[a], exact[b])
        approx[name], change = gate(op, approx[a], approx[b])
        if change & ~SMALL:
            assert change & ~SMALL == COMMON
            dirty.add(name)
    assert dirty == set(expected_dirty)
    count = 0
    for order in orders(graph):
        count += 1
        state = exact.copy()
        frozen = set()
        altered = set()
        for v in order:
            frozen.add(v)
            state[v] = approx[v]
            for out, (op, a, b) in graph.items():
                if out not in frozen:
                    state[out] = ordinary(op, state[a], state[b])
                if (state[out] ^ exact[out]) & ~SMALL:
                    altered.add(out)
                    assert out not in monitored
        assert bool(altered) == bool(dirty)
        assert state == approx
    assert count
    return count


def run():
    for i in range(p.N):
        for a in (raw(i), ALL ^ raw(i)):
            assert classify(a) == ("constant" if a in (0, ALL) else "raw")
    assert gate("&", 0, 0)[1] | gate("|", ALL, ALL)[1] == SMALL
    start = {"u": ("&", "p", "p")}
    total = check(start | {"v": ("|", "u", "u")}, "v")
    total += check(start | {"v": ("|", "u", "0")}, "")
    total += check(start | {"r": ("!", "u", "u"), "s": ("!", "r", "r"),
                            "v": ("&", "r", "s")}, "v")
    # A changing intermediate can be discarded at the observed root.
    total += check(start | {"v": ("|", "u", "u"), "z": ("&", "v", "0")}, "v", "z")
    fork = {"l": ("&", "u", "c"), "r": ("|", "u", "d"), "o": ("&", "l", "r")}
    total += check({"u": ("&", "a", "b")} | fork, "lro")
    # One guard after the shared gate serves both branches.
    shared = {"f": ("&", "a", "b"), "u": ("|", "f", "0"),
              "h": ("&", "u", "c"), "l": ("|", "h", "0"),
              "k": ("|", "u", "d"), "r": ("&", "k", "1"),
              "o": ("&", "l", "r")}
    total += check(shared, "")
    # A guarded signed result remains guarded after a NOT.
    total += check({"f": ("&", "a", "b"), "u": ("|", "f", "0"),
                    "s": ("!", "u", "u"), "o": ("|", "s", "c")}, "")
    print(f"m=4, rows={len(X)}, largest combined parent prefetch={PREFETCH}, "
          f"8 shared DAGs, {total} orders, every prefix")


if __name__ == "__main__":
    run()
