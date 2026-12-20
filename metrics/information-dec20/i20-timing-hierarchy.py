"""Author checks of header redraw and pair costs. Python 3.13 stdlib."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod, log2, ceil


def redraw(n, noise, L):
    # v is the clean word, x the noisy word, and u a vector of
    # uniform one-bit payloads. h also depends on payloads.
    words = list(product((0, 1), repeat=n))
    def header(x, u):
        return sum((j+1)*(v^w)+2*v*w for j, (v, w) in enumerate(zip(x, u))) % L
    def table(v):
        return {(x, u): prod(1-noise if i == j else noise for i, j in zip(v, x))/2**n
                for x in words for u in words}
    W = {v: table(v) for v in words}
    k = {(v, h): sum(p for (x, u), p in W[v].items() if header(x, u) == h)
         for v in words for h in range(L)}
    for mask in words:
        probs = []
        for j in range(L+1):
            g = Q(2+j, L+3)
            law = {v: prod(p if i else 1-p for p, i in zip(
                (g/9 if m else g for m in mask), v)) for v in words}
            assert sum(law.values()) == 1
            hp = {h: sum(p*k[v, h] for v, p in law.items()) for h in range(L)}
            h = max(hp, key=hp.get)
            assert hp[h] >= Q(1, L)
            probs.append(h)
            kl = sum(-float(p)*log2(k[v, h]) for v, p in law.items())
            assert kl <= -log2(hp[h])/noise+1e-12
            for v in words:
                assert sum(law[v]*w/k[v, h] for (x, u), w in W[v].items()
                           if header(x, u) == h) == law[v]
        assert len(set(probs)) < len(probs)
    return (L+1)*len(words)


def h(p):
    return -sum(x*log2(x) for x in (p, 1-p) if x)


def price(a, g, d):
    return (sum((x+y)*h((x+d*y)/(x+y)) for x, y in
                ((a, g), (1-a, 1-g)) if x+y)-h(d))/2


def collision_grid():
    # This numeric maximum is only a diagnostic. The proof uses
    # an arbitrary interior maximizer, with no uniqueness assumption.
    def value(g):
        return price(0, g, .5/g)
    lo, hi = .5, 1.
    for _ in range(70):
        v = (2*lo+hi)/3
        w = (lo+2*hi)/3
        if value(v) < value(w):
            lo = v
        else:
            hi = w
    mid = (lo+hi)/2
    b = 2**32
    e = b**-3
    def ceiling(g):
        a = g/b**2
        return (.5+6/b**3+(1+b)*((1-e)*a+e*(1-a))-(1-e)*a)/((1-e)*g)
    for L in (1, 2, 4, 8, 16, 32):
        grid = [mid+i*.02/L**2 for i in range(L+1)]
        costs = []
        for x, y in combinations(grid, 2):
            cost = (price(x/b**2, x, ceiling(x))-price(y/b**2, y, ceiling(x))
                    +price(y/b**2, y, ceiling(y)))
            costs.append(cost)
        gap = min(costs)-value(mid)
        assert gap > 0
        print(f"{L=}, {len(costs)} pairs, diagnostic margin {gap:.8g}")


def frequency():
    total = 0
    for b in range(3, 11):
        for n in range(b, 60):
            l = n//2
            for i in range(l+1):
                for j in range(n-l+1):
                    g = Q(j, n-l)
                    a = Q(i, l)
                    T = Q(2*(i+j), n)
                    G = min(1, max(Q(1, 2), Q(ceil(b*T)+1, b)))
                    if g > Q(1, 2)+b*a:
                        assert a <= Q(1, b) and g <= G <= g+Q(4, b)
                        total += 1
    return total


if __name__ == "__main__":
    cnt = sum(redraw(n, e, L) for n in (2, 3) for e in (Q(1, 5), Q(1, 100))
              for L in (1, 2, 3, 4))
    print(cnt, "header redraws,", frequency(), "required refinements")
    collision_grid()
