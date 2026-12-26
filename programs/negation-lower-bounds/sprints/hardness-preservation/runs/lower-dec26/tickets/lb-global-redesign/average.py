"""Exhaust all subgroups of S4 and all monotone tests of four bits."""
from itertools import permutations, product


def compose(a, b):
    return tuple(a[j] for j in b)


def close(g, new):
    steps = g | {new}
    group = set(g)
    stack = [new]
    while stack:
        p = stack.pop()
        if p in group:
            continue
        group.add(p)
        stack.extend(compose(q, p) for q in steps)
    return frozenset(group)


def subgroups(n):
    full = set(permutations(range(n)))
    pending = [frozenset({tuple(range(n))})]
    seen = set()
    while pending:
        g = pending.pop()
        if g not in seen:
            seen.add(g)
            pending.extend(close(g, p) for p in full-g)
    return seen


def check_table(n, group):
    built = {tuple(range(n))}
    for i in range(n):
        reps = {}
        for p in group:
            if all(p[j] == j for j in range(i)):
                reps[p[i]] = p
        built = {compose(a, b) for a in built for b in reps.values()}
    assert built == group


def check():
    n = 4
    words = range(1 << n)
    adj = [(x, x | 1 << j) for x in words for j in range(n) if not x & (1 << j)]
    tests = [g for g in product((0, 1), repeat=1 << n) if all(g[x] <= g[y] for x, y in adj)]
    groups = subgroups(n)
    assert len(tests) == 168 and len(groups) == 30
    cases = 0
    for group in groups:
        check_table(n, group)
        orbit = [[sum(((x >> p[j]) & 1) << j for j in range(n)) for p in group] for x in words]
        reps = list(map(min, orbit))
        d = len(group)
        for b in (1, 3):
            m = 16*(n+1)*b*d
            for g in tests:
                u = [(m//d)*sum(g[y] for y in orbit[x]) for x in words]
                # Replace one complete batch by identities. Relative empirical
                # errors are bounded by d/m deterministically in these controls.
                raw = [u[x] - sum(g[y] for y in orbit[x]) + d*g[x] for x in words]
                total = []
                for x in words:
                    y = reps[x]
                    assert abs(raw[x]-raw[y]) <= 2*d
                    k = x.bit_count()
                    value = min(m, raw[y]+4*d*k)
                    assert 4*b*abs(value-u[x]) <= m
                    # Exact-layer branch plus all other layers spuriously high.
                    actual = min(value, raw[x]+4*d*k+2*d)
                    if k > 0:
                        actual = max(actual, min(m, raw[x]+4*d*(k-1)+2*d))
                    assert actual == value
                    total.append(value)
                    cases += 1
                assert all(total[x] == total[reps[x]] for x in words)
                assert all(total[x] <= total[y] for x, y in adj)
    print("Subgroups, monotone tests, scaled word checks", len(groups), len(tests), cases)


if __name__ == "__main__":
    check()
