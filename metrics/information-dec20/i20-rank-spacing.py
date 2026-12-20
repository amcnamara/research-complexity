"""Finite checks for cut spacing, paid block storage and duplicated words."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("i20-rank-search.py")))


def shortest(costs, gap):
    n = len(costs)+1
    opt = [(0, (0,))]
    for j in range(1, n+1):
        value, path = min(opt[max(0, j-gap):j])
        opt.append((value+(costs[j-1] if j < n else 0), path+(j,)))
    return opt[-1]


def step(path):
    return max(j-i for i, j in zip(path, path[1:]))


def profiles():
    total = 0
    for n in range(1, 9):
        for cost in product((F(0), F(1, 4), F(1)), repeat=n-1):
            total += 1
            spectrum = [None]+[shortest(cost, g) for g in range(1, n+1)]
            span = next(g for g in range(1, n+1) if spectrum[g][0] <= 1)
            if len(set(cost)) == 1:
                alpha = cost[0]
                budget = n-1 if not alpha else int(1/alpha)
                assert span == (n+budget)//(1+budget)
            for L in range(1, n+1):
                value, path = spectrum[L]
                assert step(path) <= L
                if n <= 6:
                    choices = [(0,)+tuple(i for i in range(1, n) if bits[i-1])+(n,)
                               for bits in product((0, 1), repeat=n-1)]
                    assert value == min(sum(cost[i-1] for i in a[1:-1])
                                        for a in choices if step(a) <= L)
                for k in range(1, 4):
                    thinned = [(0,)+path[1:-1][j::k]+(n,) for j in range(k)]
                    assert all(step(a) <= k*L for a in thinned)
                    assert k*spectrum[min(n, k*L)][0] <= value
                windows = [min(cost[i:i+L]) for i in range(0, n-L, L)]
                assert spectrum[min(n, 2*L)][0] <= sum(windows)
                if 2*L < span:
                    k = (span-1)//(2*L)
                    assert max(sum(windows[::2]), sum(windows[1::2])) > F(k, 2)
    print("profiles", total)


def rank(law, cut):
    columns = sorted({w[cut:] for w in law})
    rows = sorted({w[:cut] for w in law})
    return len(list(helpers["pivot_indices"](
        [tuple(law.get(u+v, 0) for v in columns) for u in rows])))


def duplicated(ell, rates, exclusive):
    words = list(product(range(2), repeat=ell))
    blank = (0,)*(1+2*ell)
    active = {(1,)+x+x: F(1, len(words)) for x in words}
    if exclusive:
        assert sum(rates) == 1
        return {blank*i+w+blank*(len(rates)-i-1): rate*p
                for i, rate in enumerate(rates) for w, p in active.items()}
    law = {(): F(1)}
    for rate in rates:
        block = {w: rate*p for w, p in active.items()}
        block[blank] = 1-rate
        law = {u+v: p*q for u, p in law.items() for v, q in block.items()}
    return law


def examples():
    rates = [F(1, 6), F(1, 3), F(1, 2)]
    for exclusive in [True, False]:
        law = duplicated(2, rates, exclusive)
        assert sum(law.values()) == 1
        for cut in range(1, 15):
            i = cut//5
            fit = Counter()
            for w, p in law.items():
                key = w if not cut % 5 else w[:5*i]+(0,)*5+w[5*i+5:]
                fit[key] += p
            err = sum(abs(fit[w]-law.get(w, 0)) for w in fit.keys() | law.keys())/2
            assert err == (rates[i] if cut % 5 else 0)
            assert rank(fit, cut) <= 1+int(exclusive)
        print("one" if exclusive else "independent", "words", len(law))
    # Sharp active overlap: a=1, K=4, d=1. Emit two independent
    # uniform words chosen from the first two options in a fixed block.
    p = duplicated(2, [F(1)], True)
    q = {(1, 0, a, 0, b): F(1, 4) for a, b in product(range(2), repeat=2)}
    assert sum(min(v, q.get(w, 0)) for w, v in p.items()) == F(1, 2)


def bridge():
    # Arbitrary stochastic block from label i to j. Prefix state before
    # the pivot stores (i,prefix), then (j,remaining suffix).
    for length in range(1, 9):
        l = (length-1)//2
        words = list(product(range(2), repeat=length))
        widths = [set() for _ in range(length+1)]
        for i in range(3):
            raw = {(w, j): 1+(sum((k+1)*a for k, a in enumerate(w))+i*(j+2)) % 7
                   for w in words for j in range(3)}
            law = {key: F(v, sum(raw.values())) for key, v in raw.items()}
            kernel = [defaultdict(Counter) for _ in range(length)]
            for (w, j), v in law.items():
                for t, a in enumerate(w):
                    state = (i, w[:t]) if t <= l else (j, w[t:])
                    nxt = (i, w[:t+1]) if t < l else (j, w[t+1:])
                    kernel[t][state][a, nxt] += v
            hist = {((), (i, ())): F(1)}
            for t in range(length):
                update = Counter()
                for (prefix, state), v in hist.items():
                    widths[t].add(state)
                    weights = kernel[t][state]
                    if t > l:
                        assert len(weights) == 1
                    for (a, nxt), weight in weights.items():
                        update[prefix+(a,), nxt] += v*weight/sum(weights.values())
                hist = update
            widths[-1].update(state for w, state in hist)
            assert {(w, j): v for (w, (j, rest)), v in hist.items()} == law
        assert max(map(len, widths)) == 3*2**(length//2)
    print("exact bridges, lengths one through eight")


if __name__ == "__main__":
    profiles()
    examples()
    bridge()
