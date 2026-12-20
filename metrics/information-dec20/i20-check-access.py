"""Independent exact controls for suffix compression. No sampler or fitted oracle."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil


def tv(a, b):
    return sum((abs(a.get(i, 0)-b.get(i, 0)) for i in a.keys() | b.keys()), F())/2


def push(p, f):
    out = Counter()
    for i, mass in p.items():
        out[f(i)] += mass
    return out


def kernel(mass, h):
    den = push(mass, h)
    return {s: {c: v/den[s] for c, v in mass.items() if h(c) == s}
            if den[s] else {(0, 0): F(1)} for s in (0, 1)}


def advance(p, a):
    q = Counter()
    for (u, s), w in p.items():
        for (x, label), v in a[s].items():
            q[u+(x,), label] += w*v
    return q


def all_cuts():
    # Rank at most two at both cuts. Remove a different training word at
    # each cut. One cut can lose a whole state. Include impossible codes.
    words = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)]
    p = {x: F(y, 11) for x, y in zip(words, [5, 2, 1, 3], strict=True)}
    worst = gap = F()
    cases = missing = 0
    for a, b in product(product(range(2), repeat=2), product(range(2), repeat=4)):
        h = [lambda c: 0, lambda c: b[2*c[0]+c[1]], lambda c: a[c[0]]]
        def code(x, t):
            s = 0
            for j in range(2, t, -1):
                s = h[j]((x[j], s))
            return x[t], s
        for drop in product(range(4), repeat=3):
            g = {((), 0): F(1)}
            cum = F()
            for t in range(3):
                full = push(p, lambda x: (x[:t], code(x, t)))
                true = push(full, lambda x: (x[0], h[t](x[1])))
                nxt = push(full, lambda x: (x[0]+(x[1][0],), x[1][1]))
                omitted = words[drop[t]]
                fit = {x: v/(1-p[omitted]) for x, v in p.items() if x != omitted}
                emp = push(fit, lambda x: code(x, t))
                w = push(full, lambda x: x[1])
                groups = push(emp, h[t])
                missing += int(any(not groups[s] for _, s in true))
                A = kernel(emp, h[t])
                loss = tv(nxt, advance(true, A))
                assert loss <= tv(nxt, advance(true, kernel(w, h[t]))) + 2*tv(w, emp)
                after = advance(g, A)
                assert tv(nxt, after) <= tv(true, g)+loss
                cum += loss
                g = after
            word = tv(p, push(g, lambda x: x[0]))
            assert word <= cum
            worst, gap = max(worst, word), max(gap, cum-word)
            cases += 1
    assert missing and gap > 0 and cases == 4096
    print("runs, absent positive groups (layer count), max word TV, max slack",
          cases, missing, worst, gap)


def hostile():
    # With a fixed encoder the rare column is present, but too concentrated.
    eta = F(1, 4096)
    tau = F(1, 32)
    gamma = tau/(4*512)
    assert eta >= 2*gamma and 1+1/eta > 1/tau**2
    assert eta*(1+1/eta)+(1-eta)*(1+1/(1-eta)) == 3
    # A biased encoder selected on its own sibling pair.
    y = range(7)
    reused = F(sum(i == j for i, j in product(y, repeat=2)), len(y)**2)
    fresh = F(sum(i == j == k for i, j, k in product(y, repeat=3)), len(y)**3)
    assert reused == 7*fresh
    print("both selected on reused vs fresh pair", reused, fresh)
    # Duplicating an original prefix only in the training batch.
    # Posteriors here live on sample indices; collapse duplicates only later.
    measured = [F(1, 3), F(2, 3), F(1)]
    fitted = [F(1, 2), F(1, 2), F(1, 2)]
    def table(rows):
        return {(i, j): x/3 for i, v in enumerate(rows) for j, x in enumerate([1-v, v])}
    t, q = map(table, (measured, fitted))
    collapsed = lambda x: (int(x[0] == 2), x[1])
    assert tv(t, q) == F(5, 18) and tv(push(t, collapsed), push(q, collapsed)) == F(1, 6)
    # Rounding audit at the original parent pin.
    D = 2*(1+2*324)**2
    num = D**2*324**2*(8*3*D*20).bit_length()
    assert (num+7)//8 == ceil(F(num, 8)) == 270045416177246952
    print("root count lost through binary64", (num+7)//8-ceil(num/8))


if __name__ == "__main__":
    hostile()
    all_cuts()
