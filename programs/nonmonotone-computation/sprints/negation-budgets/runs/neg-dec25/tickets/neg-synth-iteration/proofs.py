"""Apply the pinned compiler to small circuits. Run from a Git checkout."""
import hashlib
import itertools
from pathlib import Path
import subprocess
from types import ModuleType


def original_compiler():
    origin = 'd0df0b59d09178c47b79b656cfde1475f31d56b6'
    name = 'programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/compiler.py'
    data = subprocess.check_output(['git', 'show', origin + ':' + name],
                                   cwd=Path(__file__).resolve().parent)
    digest = '511686ecf879764135b1963b5d74d24e72e7c02ff7a98d7d757b26dd5fcffe96'
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('unexpected source')
    mod = ModuleType('proof_source')
    exec(compile(data, name, 'exec'), mod.__dict__)
    return mod


def recipes(n):
    # Constants, one wire, or one binary gate on distinct inputs.
    for j in range(n+2):
        yield (None, j, j)
    for a, b in itertools.combinations(range(2, n+2), 2):
        for op in ['&', '|']:
            yield (op, a, b)


def run_family(lib, n, h):
    words = list(range(2**n))
    ones = (1 << len(words)) - 1
    raw = [sum(1 << x for x in words if x & (1 << i)) for i in range(n)]
    cases = good = rejected = bad = peak = 0
    for gates in itertools.product(*(recipes(n+i) for i in range(h+1))):
        graph = lib.Positive(n+h)
        wires = [graph.add(op, a, b) if op else a for op, a, b in gates]
        root = graph.fold('&', [wires[-1]] +
                          [graph.add('|', 2+n+i, wires[i]) for i in range(h)])
        history = [0]*h
        for i in range(h):
            history[i] = ones ^ graph.evaluate(raw+history, ones)[wires[i]]
        result = graph.evaluate(raw+history, ones)[wires[-1]]
        def keep(support):
            return bool(result & (1 << (support & ((1 << n)-1))))
        compiled, out, _, width = lib.compile_proofs(graph, root, keep, set())
        peak = max(peak, width)
        cases += 1
        for k in range(h+1):
            lifted = raw + history[:k] + [ones]*(h-k)
            observed = compiled.evaluate(lifted, ones)[out]
            ordered = all(not ((x & y == x)
                               and result >> x & 1 and not (result >> y & 1)
                               and all(((a >> x) ^ (a >> y)) & 1 == 0
                                       for a in history[:k]))
                          for x in words for y in words)
            # The comparison is also necessary for any positive circuit
            # over raw bits and the retained prefix.
            assert (observed == result) == ordered, (gates, k, result, observed)
            assert observed & result == result
            good += int(k < h and ordered)
            rejected += int(k < h and not ordered)
            bad += int(not ordered and observed != result)
    assert bad == rejected
    return cases, good, rejected, peak


def dropped_factor(lib):
    # Raw x, formal u0=NOT x, u1=NOT u0. Both flags are raised.
    graph = lib.Positive(3)
    last = graph.add('&', 4, graph.add('|', 3, 4))
    full = graph.add('&', last, graph.add('|', 2, 3))
    for root, expected in ((last, 0), (full, 2)):
        out, answer, _, _ = lib.compile_proofs(graph, root, lambda s: s & 1, set())
        assert out.evaluate([2, 3, 3], 3)[answer] == expected


if __name__ == '__main__':
    compiler = original_compiler()
    dropped_factor(compiler)
    print('n h : circuits, proper prefix passes, failures without order, max width')
    for raw, num in [(1, 3), (2, 2), (3, 2)]:
        print(raw, num, run_family(compiler, raw, num))
