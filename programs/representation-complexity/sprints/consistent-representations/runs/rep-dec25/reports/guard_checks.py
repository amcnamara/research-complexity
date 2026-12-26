"""Check the reversed guard on entire small cubes. Use Python 3.12 or later."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from subprocess import check_output


def dependency():
    root = next(p.parent for p in Path(__file__).resolve().parents if p.name == 'programs')
    base = 'programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25'
    source = base + '/tickets/neg-chain-proof/replay.py'
    pin = '7710d3e45e8eecee16f9a6a161c39abf3d8958f8'
    local = root / source
    assert local.read_bytes() == check_output(['git', 'show', f'{pin}:{source}'], cwd=root)
    spec = spec_from_file_location('chain_replay', local)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)  # Checks the transferred compiler's pin.
    return module


ref = dependency()


def test(order):
    n = len(order)
    paths = (tuple(range(n)), order)
    edges = ref.edges(paths)
    bits, full, d, a, edge, _ = ref.truth(n, edges)
    g = full
    for u, v in edges:
        g &= bits[2*u] | bits[2*v]
    answer = a | (d & (full ^ g))
    assert answer == (a | (d & edge))
    assert answer != d and answer != a
    indep = sum(all(not ((s >> u) & (s >> v) & 1) for u, v in edges)
                for s in range(1 << n))
    assert indep >= 2 ** ((n+4)//5)
    widths = []
    for kind in ('cofactor', 'single', 'relaxed'):
        if kind == 'relaxed':
            # A direct positive producer. Its proofs choose an edge and a port
            # at every vertex. All are accepted by the maximal support rule.
            q = ref.compiler.Positive(2*n)
            root = q.fold('&', [q.add('|', ref.z(i), ref.o(i)) for i in range(n)])
            any_edge = q.fold('|', [q.add('&', ref.o(u), ref.o(v)) for u, v in edges])
            root = q.add('&', root, any_edge)
        else:
            q, root = ref.build(paths, kind)
        truth = q.evaluate(bits, full)[root]
        assert truth == (d if kind != 'relaxed' else d & edge)
        assert (truth & ~g) == (d & ~g)
        if kind == 'relaxed':
            assert truth != d
        keepers = [answer] if kind == 'relaxed' else [full ^ g, answer]
        for target in keepers:
            def keep(s):
                return bool((target >> s) & 1)
            out, j, tables, w = ref.compiler.compile_proofs(q, root, keep, set())
            enabled = out.evaluate(bits, full)[j]
            assert (enabled | a) == answer and not (enabled & ~answer)
            wr = max(len(t.r) for t in tables.values())
            wc = max(len(t.c) for t in tables.values())
            both = max(min(len(t.r), len(t.c)) for t in tables.values())
            assert w == wr
            if kind == 'cofactor':
                assert w <= n + 2
            elif kind == 'single' and target == answer:
                # The last disjunction of path one has precisely its path-two contexts.
                v = 2*n + 2 + n + (3*n-2) - 1
                t = tables[v]
                assert len(t.r) == len(t.c) == indep
                assert both >= indep
                assert sum(len(t.cols) - len(row) for row in t.rows.values()) == indep
            else:
                assert wr == wc == 1
            for t in tables.values():
                # Equal rows partition the complement into disjoint rectangles.
                assert len(set(t.rows.values())) <= 2 ** min(len(t.r), len(t.c))
                assert len(set(t.cols.values())) <= 2 ** min(len(t.r), len(t.c))
            widths.append((wr, wc, both))
    print('n', n, 'words', 1 << (2*n), 'independent', indep, 'widths', widths)
    return 1 << (2*n)


if __name__ == '__main__':
    examples = [(2, 0, 3, 1), (1, 3, 0, 4, 2), (2, 5, 1, 3, 0, 4),
                (3, 0, 5, 2, 6, 1, 4), (1, 3, 5, 7, 0, 2, 4, 6)]
    print('complete inputs', sum(map(test, examples)))
