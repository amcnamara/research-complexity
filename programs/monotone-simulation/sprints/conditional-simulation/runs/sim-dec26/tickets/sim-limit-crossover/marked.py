"""Check selection, conditional second moments, and the signed identity.

Use exact product masses on every subcube of four bits. A prefix can depend
on queried bits. Unattained indices inside its ordinal interval are allowed.
"""
from fractions import Fraction as F
from itertools import product

from ranges import endpoint, ranks, within_node, adaptive


def evaluate(t, rho, x):
    tree = within_node(t)
    learned = list(rho)
    queries = set()
    node = 1
    while node < len(tree):
        dnf, flip = tree[node]
        while True:
            if any(adaptive.sat(u, learned) for u in dnf):
                answer = 1
                break
            term = next((u for u in dnf if adaptive.possible(u, learned)), None)
            if term is None:
                answer = 0
                break
            for atom in term:
                i = adaptive.pos(atom)
                if learned[i] == -1:
                    learned[i] = x[i]
                    assert i not in queries
                    queries.add(i)
        node = 2*node+(answer ^ flip)
    return node, queries


def toggle(x, i):
    return x[:i]+(1-x[i],)+x[i+1:]


def check(P, rho):
    U = range(P(endpoint(rho, 0)), P(endpoint(rho, 1))+1)
    live = [i for i, a in enumerate(rho) if a == -1]
    cube = list(product(*[(a,) if a >= 0 else (0, 1) for a in rho]))
    table = {(x, t): evaluate(t, rho, x) for x in cube for t in U}
    height = max(len(Q) for _, Q in table.values())
    selected = {x: table[x, P(x)][1] for x in cube}
    marked = {x: selected[x] | {i for i in live if P(toggle(x, i)) != P(x)}
              for x in cube}
    transcript = {x: (P(x), table[x, P(x)][0]) for x in cube}
    y = {x: int(any(x[i] and (i+sum(transcript[x])) % 3 == 0
                    for i in range(4))) for x in cube}
    paired = unstable = 0
    for x in cube:
        for i in live:
            z = toggle(x, i)
            unstable += int((i in selected[x]) != (i in selected[z]))
            assert (i in marked[x]) == (i in marked[z])
            assert transcript[x] == transcript[z] or i in marked[x]
            paired += 1
    for p in (F(1, 8), F(5, 32), F(3, 16), F(1, 4)):
        mu = {}
        for x in cube:
            h = sum(x[i] for i in live)
            mu[x] = p**h*(1-p)**(len(live)-h)
        assert sum(mu.values()) == 1

        def score(x, Q):
            return sum((x[i]-p for i in Q), F(0))

        second = 0
        for t in U:
            z = {x: score(x, table[x, t][1]) for x in cube}
            assert sum(mu[x]*z[x] for x in cube) == 0
            moment = sum(mu[x]*z[x]**2 for x in cube)
            assert moment == p*(1-p)*sum(mu[x]*len(table[x, t][1]) for x in cube)
            second += moment
        m = sum(mu[x]*score(x, selected[x])**2 for x in cube)
        absolute = sum(mu[x]*abs(score(x, selected[x])) for x in cube)
        assert absolute**2 <= m <= second <= p*(1-p)*height*len(U)
        for b in (F(1, 4), F(2, 3), F(5)):
            assert 2*b*absolute <= height+b**2*len(U)
        signed = sum(mu[x]*y[x]*score(x, marked[x]) for x in cube)
        delta = sum(mu[x]*sum((2*x[i]-1)*(y[x]-y[toggle(x, i)])
                              for i in marked[x]) for x in cube)
        assert signed == p*(1-p)*delta
    return paired, unstable


def trouble():
    # First answer x. The next guard is (NOT x) OR x, so its
    # frozen descriptions at 0,1 are 1 and x respectively.
    p = F(1, 4)
    assert (1-p)**2 == 3*p*(1-p)
    # Selecting the live suffix read only when x=1 introduces bias.
    assert p*(1-p) > 0
    return (1-p)**2, p*(1-p)


if __name__ == '__main__':
    out = [check(P, rho) for P in ranks() for rho in product((-1, 0, 1), repeat=4)]
    print("conditional checks, toggles, unstable before marking",
          4*len(out), *map(sum, zip(*out)))
    print("conditioned second moment and unconditional variance", *trouble())
