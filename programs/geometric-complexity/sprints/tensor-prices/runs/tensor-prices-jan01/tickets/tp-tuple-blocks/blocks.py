"""Finite tests for repeated full-spark restrictions, using integer arithmetic."""
from itertools import product


def rank(rows):
    """Row rank over Q by fraction-free elimination."""
    pivots = {}
    for row in rows:
        x = list(row)
        while any(x):
            i = next(k for k, v in enumerate(x) if v)
            if i not in pivots:
                pivots[i] = x
                break
            y = pivots[i]
            x = [y[i]*a-x[i]*b for a, b in zip(x, y, strict=True)]
    return len(pivots)


def projection_ranks(rows):
    columns = list(zip(*rows))
    return [rank(col for i, col in enumerate(columns) if mask >> i & 1)
            for mask in range(1 << len(columns))]


def subsets(mask):
    current = mask
    while current:
        yield current
        current = (current - 1) & mask
    yield 0


def blocks():
    # Two 2-dimensional spaces on four positions, plus one unsplit pair.
    def pair(t):
        return [[(-1)**j * x**e for j, x in enumerate(t)] for e in range(2)]
    def direct(t):
        return ([row + [0]*6 for row in pair(t)] +
                [[0]*4 + row + [0, 0] for row in pair([0, 1, 2, 3])] +
                [[0]*8 + [1, -1]])
    m = direct([0, 1, 2, 3])
    n = direct([0, 1, 1, 3])
    mixed = [[1, -1, 0, 1, 0, 0, -1, 2, 1, 0]]
    all_bits = (1 << 10) - 1
    big = (15, 240)
    parts = (3, 12, 48, 192, 768)
    for label, model, actual in [
        ("exact", m, m), ("proportional columns", n, n),
        ("extra relation", m, [m[0], m[2], m[4], [a+b for a, b in zip(m[1], m[3])]]),
        ("extra direction", m, m+mixed), ("both defects", n, n[1:]+mixed)
    ]:
        a, h = projection_ranks(model), projection_ranks(actual)
        c = 2*rank(model+actual) - rank(model) - rank(actual)
        delta = [max(min(s.bit_count(), a[j])-a[s] for s in subsets(j)) for j in big]
        tests = spared = max_loss = 0
        for old in range(1024):
            for new in subsets(all_bits ^ old):
                tests += 1
                end = old | new
                if any(a[j]-a[old & j] > d >= a[j]-a[end & j] for j, d in zip(big, delta)):
                    continue
                spared += 1
                for part in parts:
                    # Rank of the local functional on H_{complement old} for
                    # coefficients on new annihilating that space. The rank
                    # is the overlap of the two restricted spans of columns.
                    loss = h[old | (new & part)] + h[old | (new & ~part)] - h[end] - h[old]
                    max_loss = max(max_loss, loss)
                    allowed = c + next((d for j, d in zip(big, delta) if j & part), 0)
                    assert 0 <= loss <= allowed
        assert tests == 3**10
        assert delta == ([1, 0] if model == n else [0, 0])
        print(label, "distance, defects, pairs, no transition, max leakage:",
              c, delta, tests, spared, max_loss)
    # Two blocks really can pay in turn. These are nonnegative rows, each
    # annihilating H. The first leaves H on the second block untouched.
    used = 0
    for offset, remaining in ((0, 3), (4, 1)):
        d = [0]*10
        d[offset:offset+3] = [1, 2, 1]
        assert all(sum(a*b for a, b in zip(row, d)) == 0 for row in m)
        used |= 7 << offset
        assert rank(m) - projection_ranks(m)[used] == remaining


def marks(p, j, avoid):
    def digit(k):
        return next(i for i in range((p-1).bit_length()) if (k ^ j) >> i & 1)
    e, f = ([digit(k) for k in sorted(avoid - {j})] + [0, 0])[:2]
    return e, f, (j >> e) & 1, (j >> f) & 1


def matches(k, code):
    e, f, a, b = code
    return ((k >> e) & 1, (k >> f) & 1) == (a, b)


def cover():
    tests = excess = zeros = 0
    for p in range(2, 17):
        for j, x, y in product(range(p), range(-1, p), range(-1, p)):
            code = marks(p, j, {x, y} - {-1})
            for i, switch in product(range(p), (0, 1)):
                pair = (i == x)*switch + (i == y)*(1-switch)
                hit = (i != j) + pair
                assert hit + matches(i, code) in (1, 2)
                tests += 1
                excess += hit + 1 == 3
                zeros += hit == 0
    print("older mask checks, all-marker threes, no-marker zeros:", tests, excess, zeros)


def mask_layers():
    # Four successive right banks on the same physical labels, with repeated
    # group labels across stages and independent signs in each position.
    p, v, stages, b = 4, 3, 4, 2
    right = []
    for t in range(stages):
        right.append([tuple(("Y", (i + t*u) % p, u, (i+t+u//2) % 2)
                            for u in range(v)) for i in range(p)])
    left = [[tuple(("X", t, i, u) for u in range(v)) for i in range(b)]
            for t in range(stages)]
    masks = []
    for t, i, j in product(range(stages), range(b), range(p)):
        mask = set(left[t][i] + right[t][j]) | {("anchor", j), ("stage", t)}
        mask.update(("mark", t, e, f, (j >> e) & 1, (j >> f) & 1)
                    for e, f in product(range(2), repeat=2))
        assert len(mask) == 12
        masks.append((t, mask))
    old = current = 0
    for t, j, k, u in product(range(stages), range(p), range(1, v), range(v)):
        a, z = right[t][j][0], right[t][j][k]
        common = {("anchor", h) for h in range(p) if h != j}
        for prior in range(t):
            touched = {h for h in range(p) if {a, z}.intersection(right[prior][h])}
            common.add(("mark", prior, *marks(p, j, touched)))
        for selected in range(1 << b):
            base = common | {left[t][i][u] for i in range(b) if selected >> i & 1}
            for q, mask in masks:
                if q > t:
                    continue
                for changed in (a, z):
                    assert len(mask.intersection(base | {changed})) in (1, 2)
                    old += q < t
                    current += q == t
    print("reused bank, earlier and current contacts:", old, current)



def chain():
    """All three-stage chains and all nested part/parent sets on six columns."""
    cols = [(1, 0, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1), (0, 1, 1), (0, 2, 1)]
    rho = projection_ranks(list(zip(*cols)))
    universe = (1 << len(cols)) - 1
    chains = []
    for times in product(range(4), repeat=len(cols)):
        chain_sets = [sum(1 << j for j, a in enumerate(times) if a < t) for t in range(4)]
        chains.append(list(zip(chain_sets, chain_sets[1:])))
    assert len(chains) == 4**len(cols)
    nested = cases = sharp = needed = partial = 0
    for J in subsets(universe):
        d = rho[J]
        e = max(min(x.bit_count(), d)-rho[x] for x in subsets(J))
        cut = rho[J]+rho[universe ^ J]-rho[universe]
        for L in subsets(J):
            nested += 1
            cap = cut + 2*e if J != L else cut
            # The same step of a chain may occur with many histories.
            steps = {}
            for seen in subsets(universe):
                for fresh in subsets(universe ^ seen):
                    after = seen | fresh
                    u, v = (seen & J).bit_count(), (after & J).bit_count()
                    f, g = rho[seen & J], rho[after & J]
                    z = rho[seen]-rho[seen & ~J]
                    w = rho[after]-rho[after & ~J]
                    cost = rho[seen | (fresh & L)] + rho[seen | (fresh & ~L)] - rho[seen] - rho[after]
                    assert 0 <= cost <= g-f
                    assert cost <= (v-u) - (w-z)
                    if L == J:
                        assert cost <= (g-f) - (w-z)
                    omit = u < d <= v and L != J
                    steps[seen, after] = cost, omit
            for path in chains:
                cases += 1
                total = paid = omitted = 0
                for old, new in path:
                    charge, skip = steps[old, new]
                    total += charge
                    paid += 0 if skip else charge
                    omitted += skip
                assert paid <= cap and omitted <= 1
                sharp += paid == cap and cap > 0
                partial += 0 < paid < total
                needed += total > cap
    assert nested == 3**len(cols) and sharp and needed and partial
    print("chains, nested pairs, tests, sharp positive, paid and omitted, need omission:",
          len(chains), nested, cases, sharp, partial, needed)


if __name__ == "__main__":
    blocks()
    cover()
    mask_layers()
    chain()
