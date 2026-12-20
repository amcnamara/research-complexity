"""Conditional-sample compiler with explicit rational bounds and small controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt
from random import Random


def sign(x):
    return int(x > 0)-int(x < 0)


def log_upper(x):
    return ceil(x).bit_length()  # upper bound on ln x for x >= 1


def project(values):
    order = sorted(values, reverse=True)
    total = F(0)
    for j, v in enumerate(order, 1):
        total += v
        threshold = (total-1)/j
        if j == len(order) or order[j] <= threshold:
            result = [max(F(0), x-threshold) for x in values]
            assert sum(result) == 1
            return result
    raise AssertionError


def fit(profile, target, selected, B, rounds, step):
    """Minimize empirical TV to the selected hull up to subgradient error."""
    def value(weights):
        return sum(mult*abs(row[target]-sum(w*row[j] for j, w in zip(selected, weights)))
                   for row, mult in profile.items())/(2*B)
    if len(selected) == 1:
        return value([F(1)]), [F(1)]
    if len(selected) == 2:
        # The exact minimum on a segment occurs at a breakpoint.
        a, b = selected
        breaks = {F(0), F(1)}
        for row in profile:
            if row[a] != row[b]:
                t = (row[target]-row[b])/(row[a]-row[b])
                if 0 < t < 1:
                    breaks.add(t)
        return min((value([t, 1-t]), [t, 1-t]) for t in breaks)
    x = [F(1, len(selected))]*len(selected)
    best = None
    for _ in range(rounds):
        candidate = value(x), x
        if best is None or candidate < best:
            best = candidate
        if best[0] == 0:
            break
        grad = [F(0)]*len(x)
        for row, count in profile.items():
            s = sign(sum(w*row[j] for j, w in zip(selected, x))-row[target])
            for k, j in enumerate(selected):
                grad[k] += count*s*row[j]/(2*B)
        x = project([z-step*g for z, g in zip(x, grad)])
    return best


def empirical(oracle, pool, B, K):
    out = Counter()
    for source in pool:
        for _ in range(B):
            y = oracle(source)
            counts = []
            for w in pool:
                weight = 1
                for a in y:
                    hits = sum(oracle(w)[0] == a for _ in range(K))
                    weight *= hits
                    if not weight:   # never extend without observed support
                        break
                    w += (a,)
                counts.append(weight)
            out[tuple(F(x, sum(counts) or 1) for x in counts)] += 1
    return out


def compile_samples(oracle, n, q, r, eps, failure, diagnostic=None):
    """oracle(w) returns an independent suffix after positive prefix w.
    diagnostic=(next, stratified, path, iterations) overrides proven counts.
    """
    eps, failure = F(eps), F(failure)
    assert 0 < eps <= 1 and 0 < failure < 1 and min(n, q, r) >= 1
    delta = eps/(4*n)
    h = delta/(24*r)
    b = r-1
    cap = 1 if not b else 1+2*b*(1+2*(1+isqrt(ceil(2*b/delta))))**(b-1)
    k0 = ceil(q*q*log_upper(4*n*cap*q/failure)/(8*delta*delta))
    if diagnostic:
        k0 = diagnostic[0]
    states = [()]
    kernels = []
    for t in range(n):
        pool = []
        for i, w in enumerate(states):
            counts = Counter(oracle(w)[0] for _ in range(k0))
            pool.extend((i, a, F(c, k0), w+(a,)) for a, c in sorted(counts.items()))
        m = len(pool)
        if t == n-1:
            selected = [0]
            weights = [[F(1)] for _ in pool]
        else:
            L = ceil(8*m*m/h)
            B = ceil(2*m*log_upper(4*n*m*(L+1)**m/failure)/(h*h))
            K = ceil(16*m*m*n*n*q/(h*h))
            rounds, step = ceil(m**3/(h*h)), 2*h/m**3
            if diagnostic:
                _, B, K, rounds = diagnostic
            profiles = empirical(oracle, [z[3] for z in pool], B, K)
            selected = [0]
            while True:
                results = [fit(profiles, i, selected, B, rounds, step)
                           if i not in selected else
                           (F(0), [F(i == j) for j in selected]) for i in range(m)]
                j = max(range(m), key=lambda i: results[i][0])
                if results[j][0] <= 2*delta:
                    break
                if len(selected) == cap:
                    # Defined bounded-work failure output.
                    return [[{(0, 0): F(1)}] for _ in range(n)]
                selected.append(j)
            weights = [a[1] for a in results]
        rows = [{} for _ in states]
        for (i, a, p, _), mix in zip(pool, weights):
            for j, w in enumerate(mix):
                if w:
                    rows[i][a, j] = p*w
        assert all(min(row.values()) >= 0 and sum(row.values()) == 1 for row in rows)
        kernels.append(rows)
        states = [pool[i][3] for i in selected]
    return kernels


def check():
    # First letter picks a mixture of two extremal suffix laws.
    # The next and last bit agree. The intervening bit is fair.
    data = {}
    for a, b, c in product(range(4), range(2), range(2)):
        weight = (a if b else 3-a)
        if weight:
            data[a, b, c, b] = weight
    tails = {}
    for w, k in data.items():
        for j in range(4):
            tails.setdefault(w[:j], []).extend([w[j:]]*k)
    rng = Random(190)
    calls = 0
    def oracle(prefix):
        nonlocal calls
        calls += 1
        assert prefix in tails, "zero-prefix query"
        return rng.choice(tails[prefix])
    model = compile_samples(oracle, 4, 4, 2, F(1, 2), F(1, 20),
                            diagnostic=(3000, 100, 240, 20))
    live = {((), 0): F(1)}
    for layer in model:
        out = Counter()
        for (w, i), p in live.items():
            for (a, j), z in layer[i].items():
                out[w+(a,), j] += p*z
        live = out
    tv = sum(abs(F(p, sum(data.values()))-live.get((w, 0), 0)) for w, p in data.items())
    tv += sum(p for (w, _), p in live.items() if w not in data)
    widths = list(map(len, model))
    assert tv/2 <= F(1, 2) and widths == [1, 2, 2, 2]
    # Separately exercise the multi-vertex subgradient calculation.
    rows = Counter({(F(i == 0), F(i == 1), F(i == 2), F(i == 0)): 1 for i in range(3)})
    value, x = fit(rows, 3, [0, 1, 2], 1, 60, F(1, 10))
    assert value == 0 and x == [1, 0, 0]
    # No hits anywhere at the first letter of a synthetic cross test.
    class ZeroHits:
        def __init__(self):
            self.n = 0
        def __call__(self, w):
            assert w == (0,)
            self.n += 1
            return (int(self.n == 1), 0)
    assert empirical(ZeroHits(), [(0,)], 1, 2) == Counter({(F(0),): 1})
    print("diagnostic", calls, "calls, widths", widths, "TV", round(float(tv/2), 7))


if __name__ == "__main__":
    check()
