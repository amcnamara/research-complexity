"""Exact tests for the sampled stopping-node construction."""
from fractions import Fraction as F
from itertools import product
from random import Random
from pathlib import Path
from runpy import run_path

parent = run_path(str(Path(__file__).with_name("j20-timing-threshold-broadcast.py")))
route = parent["route"]
rng = Random(9407)


def rep(tree, y, w, heavy):
    u, digit = route(y, tree.__contains__)
    if y == u:
        return y
    if u not in heavy:
        # First digit in the same gap of missing children.
        while digit > 0 and u + (digit-1,) not in tree:
            digit -= 1
    return u + (digit,) + (0,)*(len(y)-len(u)-1)


def verify(w, b, seed):
    # Include nonpowers by truncating the ordered words.
    words = list(product(range(1 << w), repeat=b))
    words = words[:len(words)-seed%(len(words)//3)]
    weights = [rng.randrange(6) for y in words]
    if seed <= 2:
        weights = [int(i == (0, len(words)//2, len(words)-1)[seed])
                   for i in range(len(words))]
    elif seed % 2:
        weights[seed%len(words)] += sum(weights)
    p = {x:F(v,sum(weights)) for x,v in zip(words,weights)}
    t = F(1,16)
    tree = parent["pilot"](p,b,w,t,True)
    stop = {y:route(y,tree.__contains__)[0] for y in words}
    mass = {u:sum((p[y] for y in words if stop[y] == u),F(0)) for u in tree}
    # An exaggerated light threshold exercises both types in tiny examples.
    heavy = {u for u in tree if mass[u] > F(1,4)}
    moved = {y:rep(tree,y,w,heavy) for y in words}
    tests = changes = 0
    for cut in words:
        changed = [y for y in words if (moved[y] <= cut) != (y <= cut)]
        u = stop[cut]
        assert all(stop[y] == u and moved[y] <= cut < y for y in changed)
        shift = sum(p[y] for y in changed)
        if u in heavy:
            if u == cut:
                assert not changed
            else:
                assert all(y[:len(u)+1] == cut[:len(u)+1] for y in changed)
            assert shift <= 3*t
        else:
            assert shift <= F(1,4)
        tests += 1
        changes += len(changed)
    # Deliberately collide retained labels. The validation release still
    # reports the actual prefix, so only erasures are possible.
    ambiguous = erased = 0
    for r in (1,2,3):
        tags = {y[:j]:rng.randrange(1 << r) for y in words for j in range(1,b+1)}
        for u in sorted(tree):
            if u:
                tags.setdefault(u,rng.randrange(1 << r))
        slots = {j:[tags[v] for v in tree if len(v) == j] for j in range(1,b+1)}
        ambiguous += int(any(len(set(a)) < len(a) for a in slots.values()))
        found = {v:F(0) for v in tree}
        loss = F(0)
        for y in words:
            seen = route(y,lambda v:tags[v] in slots[len(v)])[0]
            if seen != stop[y]:
                assert seen not in tree
                loss += p[y]
                erased += 1
            else:
                found[seen] += p[y]
        assert sum(abs(found[u]-mass[u]) for u in tree) == loss
    return tests,changes,ambiguous,erased


def bracketing():
    # Two CDFs (population mixture and a draw from its empirical mixture)
    # may jump at different ranks. Check the deterministic envelope.
    checks = 0
    for _ in range(80):
        rows = 503
        values = [rng.randrange(rows) for i in range(2000)]
        draws = rng.choices(values,k=157)
        grid = {}
        all_errors = []
        for i in range(rows):
            true = sum(x <= i for x in values)
            empirical = sum(x <= i for x in draws)
            d = abs(F(true,2000) - F(empirical,157))
            grid.setdefault(true//10,[]).append(d)
            all_errors.append(d)
        assert len(grid) <= 201
        ends = max(max(v[0],v[-1]) for v in grid.values())
        assert max(all_errors) <= ends + F(1,200)
        checks += rows
    return checks


if __name__ == "__main__":
    results = [verify(w,b,s) for w,b in [(1,6),(2,3),(3,2),(4,2)] for s in range(16)]
    print("cuts, crossings, ambiguous tables, erasures, bracket checks",
          *map(sum,zip(*results)),bracketing())
