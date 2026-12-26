"""Finite exact replays of insertion, ordered projection and filtering."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, perm


def gaps(m, t):
    # Positions have indices 0 through m-1.
    for pos in combinations(range(m), t):
        yield tuple(y-x-1 for x, y in zip((-1,) + pos, pos + (m,)))


def split(g, i, b):
    return g[:i] + (g[i]-1-b, b) + g[i+1:]


def moment(table, old, i, g, r):
    """Discrepancy (10) multiplied by r+1, for a zero-based split i."""
    h = g[i]
    x = sum(perm(b, r) * table[split(g, i, b)] for b in range(r, h))
    return (r+1) * x - perm(h, r+1)*old[g]


def B(old, i):
    return Counter({split(g, i, b): v for g, v in old.items() for b in range(g[i])})


def T(table, i, order):
    """Expand z_(i+1) at z_i and return to ordinary coefficients."""
    ans = Counter()
    for g, value in table.items():
        if not value:
            continue
        b = g[i+1]
        for r in range(min(b+1, order)):
            for j in range(r+1):
                h = g[:i] + (g[i]+b-j, j) + g[i+2:]
                ans[h] += value * comb(b, r) * comb(r, j) * (-1)**(r-j)
    return ans


def discrepancy(target, data, i, order):
    delta = target.copy()
    delta.subtract(data)  # Counter binary subtraction would drop negatives.
    return T(delta, i, order)


def corrections(m, K, last, reverse=False):
    old = Counter({(m,): 1})
    changed = checks = 0
    for t in range(1, K+1):
        order = last * 2**(K-t)
        table = Counter({g: (j*j+11*j+5) % 31 - 15
                         for j, g in enumerate(gaps(m, t))})
        done = []
        for i in (reversed(range(t)) if reverse else range(t)):
            step = discrepancy(B(old, i), table, i, order)
            assert step == T(step, i, order)
            table.update(step)
            changed += sum(map(abs, step.values()))
            done.append(i)
            # Independently test all retained moments, including the
            # earlier constraints after each substitution.
            for j in done:
                for g in gaps(m, t-1):
                    for r in range(min(g[j], order)):
                        checks += 1
                        if moment(table, old, j, g, r):
                            assert reverse and j != i
                            print("Reverse order breaks", m, t, "at split", j, "after", i)
                            return
        assert sum(table.values()) == comb(m, t)
        old = table
    assert changed and not reverse
    assert any(w != 1 for w in old.values())
    print("Moment checks", m, K, last, checks, "variation of updates", changed)


def data(m):
    edges = list(combinations(range(m), 2))
    bits = {(a, b): 1 << i for i, (a, b) in enumerate(edges)}
    rows = [sum(bits[pair] for pair in edges if v in pair) for v in range(m)]

    def relabel(back):
        # Start with a linear order and reverse the specified pairs.
        return Counter(sum(bits[i, j] for i, j in edges
                           if ((p[i] < p[j]) != (tuple(sorted((p[i], p[j]))) in back)))
                       for p in permutations(range(m)))

    law = relabel({(0, 2)})
    law.update(relabel({(0, 3), (1, 3)}))
    law.subtract(relabel({(0, 2), (3, 5)}))
    assert sum(law.values()) == factorial(m)
    return bits, rows, law, relabel(set())


def project(law, mask):
    out = Counter()
    for x, v in law.items():
        out[x & mask] += v
    return out


def insertion(m):
    bits, rows, law, _ = data(m)

    def beats(x, i, j):
        return bool(x & bits[min(i, j), max(i, j)]) == (i < j)

    def read(x, t):
        order = sorted(range(t), key=lambda i: sum(beats(x, j, i)
                       for j in range(t) if i != j))
        if any(not beats(x, i, j) for i, j in combinations(order, 2)):
            return None
        g = [0]*(t+1)
        for j in range(t, m):
            signs = [beats(x, i, j) for i in order]
            if signs != sorted(signs, reverse=True):
                return None
            g[sum(signs)] += 1
        return order, tuple(g)

    weights, errors = [], []
    mask = checks = nonzero = 0
    for t in range(m+1):
        if t:
            mask |= rows[t-1]
        table = Counter()
        err = 0
        for x, v in project(law, mask).items():
            a = read(x, t)
            if a is None:
                err += abs(v)
            elif a[0] == list(range(t)):
                table[a[1]] += perm(m, t)*v
        weights.append(table)
        errors.append(err)
    for t in range(1, m+1):
        for r in range(m-t+1):
            for g in gaps(m, t-1):
                for i in range(t):
                    err = moment(weights[t], weights[t-1], i, g, r)
                    assert abs(err) <= 2*(r+1)*perm(m, t+r)*max(errors[:t+r+1])
                    nonzero += (err != 0)
                    checks += 1
    assert nonzero and errors[0] == errors[1] == 0
    print("Insertion checks", m, checks, "nonzero", nonzero, "bad norms", errors)


def transcript(F, pairs, q):
    used = ask = yes = 0
    for bit, ends in pairs:
        if not (ends & used):
            ask |= bit
            if F & bit:
                yes |= bit
                used |= ends
                if yes.bit_count() > q:
                    return None
    return ask, yes, used


def moments(x):
    vec = x.copy()
    step = 1
    while step < len(x):
        for i in range(0, len(x), 2*step):
            for j in range(i, i+step):
                a, b = vec[j], vec[j+step]
                vec[j], vec[j+step] = a+b, a-b
        step *= 2
    return vec


def filtering():
    # Here the targets all come from one uniform transitive law.
    # At six vertices its winner-free restriction would have zero mass.
    m, q = 6, 2
    bits, rows, law, target = data(m)
    pairs = [(bit, (1 << i) | (1 << j)) for (i, j), bit in bits.items()]
    e = len(bits)
    N = 1 << e
    masks = range(N)
    path = [transcript(F, pairs, q) for F in masks]
    accept = set(path) - {None}
    assert None in path and len(accept) == 61
    for i, j in combinations(range(m), 2):
        assert all(path[F] for F in masks if F & (rows[i] | rows[j]) == F)
    for F in masks:
        if path[F]:
            _, _, used = path[F]
            assert all(used & ends for bit, ends in pairs if F & bit)
    delta = target.copy()
    delta.subtract(law)
    scale = N*N
    adjusted = [scale*law[x] for x in masks]
    for ask, yes, used in accept:
        obs = sum(bit for bit, ends in pairs if used & ends)
        small = project(delta, obs)
        lifted = [small[x & obs] for x in masks]
        factor = scale >> (e-obs.bit_count())
        for bit, _ in pairs:
            if bit & ask:
                sign = -1 if bit & yes else 1
                lifted = [v + sign * lifted[x ^ bit] for x, v in enumerate(lifted)]
                factor //= 2
        assert factor >= 1
        assert factor * sum(map(abs, lifted)) <= scale * sum(map(abs, small.values()))
        adjusted = [a + factor*v for a, v in zip(adjusted, lifted)]
    seen = moments(adjusted)
    original = moments([law[x] for x in masks])
    desired = moments([target[x] for x in masks])
    for F in masks:
        assert seen[F] == scale*(desired if path[F] else original)[F]
    # Check the entire observed rows directly in the original basis too.
    flat = {x: a-scale*target[x] for x, a in enumerate(adjusted)}
    for i, j in combinations(range(m), 2):
        assert not any(project(flat, rows[i] | rows[j]).values())
    n = sum(bool(p) for p in path)
    print("Transcript classes", len(accept), "accepted", n, "rejected", N-n)


if __name__ == "__main__":
    insertion(7)
    corrections(14, 4, 1)
    corrections(14, 4, 1, reverse=True)
    corrections(34, 3, 7)
    filtering()
