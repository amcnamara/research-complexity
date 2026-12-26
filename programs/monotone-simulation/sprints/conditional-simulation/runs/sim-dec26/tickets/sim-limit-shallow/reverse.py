"""Partner thresholds and vote normalization for the marked guards."""
from itertools import combinations
from math import comb
from random import Random


def table(V, rng):
    edges = list(combinations(range(V), 2))
    assignments = {}
    for e in edges:
        row = {}
        for f in edges:
            if set(e) & set(f):
                continue
            rest = sorted(set(range(V))-set(e)-set(f))
            rng.shuffle(rest)
            row[f] = [tuple(sorted(rest[i:i+2])) for i in range(0, 8, 2)]
        assignments[e] = row
    return assignments


def evaluate(rows, graph):
    totals = {}
    true = negative = 0
    for e, row in rows.items():
        z = 0
        for f, slots in row.items():
            K = sum(all(u in graph for u in slots[j:j+2]) for j in [0, 2])
            g = int(e in graph and (f in graph or K > 0))
            count = int(e in graph)*(int(f in graph)+K)
            assert g+max(count-1, 0) == count
            true += g
            negative += 1-g
            z += g
        totals[e] = z
    return totals, true, negative


def test():
    rng = Random(37)
    rows_checked = witnesses = budgets = 0
    for V in range(12, 17):
        k = (V+1)//2
        N = comb(V, 2)
        L, R = comb(V-2, 2), comb(k-2, 2)
        rows = table(V, rng)
        assert len(rows) == N and all(len(row) == L for row in rows.values())
        for _ in range(60):
            core = set(combinations(sorted(rng.sample(range(V), k)), 2))
            graph = core | {e for e in rows if rng.random() < 0.3}
            totals, true, negative = evaluate(rows, graph)
            assert all(totals[e] >= R for e in core)
            assert all(totals[e] == 0 for e in rows if e not in graph)
            weights = [sum(s >= j for s in totals.values()) for j in range(1, L+1)]
            assert sum(weights) == true == N*L-negative
            rows_checked += N*L
            witnesses += len(core)
            # Algebraic balance for either label. No target oracle is used.
            for d in (1, 2, 5, N):
                for bit in (0, 1):
                    positive = sum(w+d*bit*(j<=R) for j, w in enumerate(weights, 1))
                    assert positive+negative == N*L+R*d*bit
                    budgets += 1
    return rows_checked, witnesses, budgets


if __name__ == "__main__":
    print("guard entries, witness edges, budget checks", *test())
