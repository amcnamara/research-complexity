"""Exact verification on binary mixtures with coherent and inconsistent fits."""
from fractions import Fraction as F
from itertools import product

N = 7


def words(n):
    return list(map("".join, product("01", repeat=n)))


def coin(s, p):
    return p**s.count("1") * (1-p)**s.count("0")


def mix(s, t):
    return t*coin(s, F(3, 4)) + (1-t)*coin(s, F(1, 4))


def P(s):
    return mix(s, F(1, 2))


def tv(x, y):
    return sum(abs(a-b) for a, b in zip(x, y, strict=True))/2


def lower_chain(labels, theta, cost):
    h = []
    for w in sorted(labels, key=lambda u: (theta[u], cost[u])):
        if h and theta[w] == theta[h[-1]]:
            continue
        while len(h) > 1:
            u, v = h[-2:]
            if ((theta[v]-theta[u])*(cost[w]-cost[u])
                    > (theta[w]-theta[u])*(cost[v]-cost[u])):
                break
            h.pop()
        h.append(w)
    return h


def check(approx):
    error = {s: F(0) for s in words(N)}
    cost = error.copy()
    law = {s: [F(1)] for s in words(N)}
    bound, widths = F(0), []
    for t in reversed(range(N)):
        labels, suffixes = words(t), words(N-t)
        sim = {}
        for w in labels:
            sim[w] = [P(w+a)/P(w)*p for a in "01" for p in law[w+a]]
        if t == 0:
            err = tv(sim[""], [P(v) for v in suffixes])
            assert err <= bound
            print(f"approx={approx} TV={float(err):.6g} bound={float(bound):.6g}",
                  "widths", widths[::-1])
            return
        mass = {u: P(u) for u in labels}
        theta = {u: coin(u, F(3, 4))/(2*P(u)) for u in labels}
        if approx:
            theta = {u: F(round(64*x), 64) for u, x in theta.items()}
            if t == 6:
                mass[labels[0]] += mass["010101"]
                mass["010101"] = F(0)
                theta["010101"] = theta[labels[0]]
        fitted = {u: [mix(v, theta[u]) for v in suffixes] for u in labels}
        alpha = F(0)
        for u in labels:
            raw = [P(u+v) for v in suffixes]
            alpha += tv(raw, [mass[u]*q for q in fitted[u]])
            error[u] = tv([p/P(u) for p in raw], fitted[u])
            cost[u] = min(F(1), error[u] + sum(
                P(u+a)/P(u)*(error[u+a]+cost[u+a]) for a in "01"))
            assert tv(fitted[u], sim[u]) <= cost[u]
        assert sum(P(u)*error[u] for u in labels) <= 2*alpha
        bound += 4*alpha
        h = lower_chain(labels, theta, cost)
        widths.append(len(h))
        for u in labels:
            i = max(j for j, w in enumerate(h) if theta[w] <= theta[u])
            a, b = h[i], h[min(i+1, len(h)-1)]
            p = (theta[u]-theta[a])/(theta[b]-theta[a]) if a != b else F(0)
            assert 0 <= p <= 1 and (1-p)*cost[a]+p*cost[b] <= cost[u]
            law[u] = [(1-p)*x+p*y for x, y in zip(sim[a], sim[b], strict=True)]
            assert tv(fitted[u], law[u]) <= cost[u]
    raise AssertionError


if __name__ == "__main__":
    check(False)
    check(True)
