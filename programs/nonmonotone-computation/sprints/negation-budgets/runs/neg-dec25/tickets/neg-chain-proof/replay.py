"""Replay the small controls with the actual support compiler at the transfer pin."""
import importlib.util
from collections import Counter
from pathlib import Path
from subprocess import check_output


def dependency():
    pin = "d0df0b59d09178c47b79b656cfde1475f31d56b6"
    path = Path("representation-complexity/sprints/consistent-representations/"
                "runs/rep-dec25/tickets/cr-common-wire/compiler.py")
    programs = next(p for p in Path(__file__).resolve().parents if p.name == "programs")
    local = programs / path
    assert local.read_bytes() == check_output(
        ["git", "show", f"{pin}:programs/{path}"], cwd=programs)
    spec = importlib.util.spec_from_file_location("table_compiler", local)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


compiler = dependency()


def z(v):
    return 2 + 2*v


def o(v):
    return 3 + 2*v


def edges(paths):
    return sorted({tuple(sorted((u, v))) for p in paths for u, v in zip(p, p[1:])})


def matchings(es):
    colors = []
    for u, v in es:
        for color in colors:
            if all(u not in edge and v not in edge for edge in color):
                color.append((u, v))
                break
        else:
            colors.append([(u, v)])
    assert len(colors) < 2*max(Counter(i for edge in es for i in edge).values())
    return colors


def path_test(q, path, seed=None):
    a, b = z(path[0]), o(path[0])
    if seed is not None:
        a, b = q.add("&", seed, a), q.add("&", seed, b)
    for i in path[1:]:
        a, b = q.add("&", z(i), q.add("|", a, b)), q.add("&", o(i), a)
    return q.add("|", a, b)


def build(paths, kind):
    n = len(paths[0])
    q = compiler.Positive(2*n)
    es = edges(paths)
    colors = matchings(es)
    d = [q.add("|", z(i), o(i)) for i in range(n)]
    if kind in ("cofactor", "edge"):
        good = q.fold("&", d)
        if kind == "cofactor":
            return q, good
        for u, v in es:
            good = q.add("|", q.add("&", good, z(u)), q.add("&", good, z(v)))
        assert len(q.gates) == 2*n - 1 + 3*len(es)
    else:
        first = path_test(q, paths[0])
        if kind == "single":
            good = q.add("&", first, path_test(q, paths[1]))
        else:
            assert kind == "serial"
            good = path_test(q, paths[1], seed=first)
        assert len(q.gates) == n + 6*n - 3 + (kind == "serial")
    start = len(q.gates)
    bad = []
    for color in colors:
        order = [i for edge in color for i in edge]
        order += sorted(set(range(n)) - set(order))
        pref, suff = [1, d[order[0]]], [d[order[-1]], 1]
        for j in range(1, n):
            pref.append(q.add("&", pref[-1], d[order[j]]))
            suff.insert(0, q.add("&", d[order[-j-1]], suff[0]))
        for j, (u, v) in enumerate(color):
            bad.append(q.fold("&", (pref[2*j], o(u), o(v), suff[2*j+2])))
    root = q.fold("|", [good] + bad)
    assert len(q.gates) == start + 2*(n-1)*len(colors) + 4*len(es)
    return q, root


def budgets(q, root):
    """Read count per vertex on the worst proof and syntactic raw overlap."""
    n = q.n // 2
    labels = [0, 0] + [1 << i for i in range(2*n)]
    counts = [[0]*n, [0]*n] + [[int(i//2 == j) for j in range(n)] for i in range(2*n)]
    overlaps = []
    for v, (op, a, b) in q.gates.items():
        assert len(labels) == v
        labels.append(labels[a] | labels[b])
        if op == "&":
            overlaps.append((labels[a] & labels[b]).bit_count())
        counts.append([x+y if op == "&" else max(x, y)
                       for x, y in zip(counts[a], counts[b])])
    return max(counts[root]), max(overlaps), sum(v > 0 for v in overlaps)


def truth(n, es):
    # The final input to this evaluator is wired to the charged NOT of G.
    q = compiler.Positive(2*n+1)
    d = q.fold("&", (q.add("|", z(i), o(i)) for i in range(n)))
    c = q.fold("|", (q.add("&", z(i), o(i)) for i in range(n)))
    shared = len(q.gates)
    g = q.fold("|", (q.add("&", o(i), o(j)) for i, j in es))
    full = (1 << (1 << (2*n))) - 1
    bits = [(full // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(2*n)]
    guard = q.evaluate(bits + [0], full)[g]
    h = q.add("&", d, q.add("|", c, 2*n+2))
    binary = len(q.gates)
    assert binary == 4*n + 2*len(es) - 1
    pos = q.fold("&", (q.add("|", z(i), z(j)) for i, j in es))
    ans = q.add("&", d, q.add("|", c, pos))
    assert shared + len(q.gates) - binary == binary
    a = q.add("&", d, c)
    assert shared + 1 == 4*n - 1
    v = q.evaluate(bits + [full ^ guard], full)
    expected = v[h]
    assert v[ans] == expected and expected != v[d] and expected != v[a]
    return bits, full, v[d], v[a], v[g], expected


def run(order):
    n = len(order)
    assert sorted(order) == list(range(n))
    paths = (tuple(range(n)), order)
    es = edges(paths)
    bits, full, d, a, g, f = truth(n, es)
    results = []
    for kind in ("cofactor", "edge", "single", "serial"):
        q, root = build(paths, kind)
        assert q.evaluate(bits, full)[root] == d
        read, local, shared = budgets(q, root)
        if kind in ("single", "serial"):
            assert read == 2
        if kind == "single":
            assert shared == 1
        else:
            assert local <= 1
        charges = []
        for default in (True, False):
            keep = (lambda s: not ((g >> s) & 1)) if default else (lambda s: (f >> s) & 1)
            out, j, tables, w = compiler.compile_proofs(q, root, keep, set())
            enabled = out.evaluate(bits, full)[j]
            assert (enabled | a) == f and (enabled & ~g) == (d & ~g)
            min_width = max(min(len(t.r), len(t.c)) for t in tables.values())
            charges.append((w, min_width, len(out.gates)))
            if kind != "cofactor" and not default:
                assert w == 1 and max(len(t.c) for t in tables.values()) == 1
                co, cj, _, cw = compiler.compile_proofs(q, root, keep, set(tables))
                assert cw == 1 and co.evaluate(bits, full)[cj] == enabled
        results.append((kind, len(q.gates), read, local, shared, *charges))
    print("order", order, "edges", len(es), "full cube", 1 << (2*n))
    for line in results:
        print(*line)


if __name__ == "__main__":
    for example in [(2, 0, 3, 1), (1, 3, 0, 4, 2), (2, 5, 1, 3, 0, 4),
                    (3, 0, 5, 2, 6, 1, 4)]:
        run(example)
