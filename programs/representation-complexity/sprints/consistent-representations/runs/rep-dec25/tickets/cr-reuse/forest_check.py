"""Exact finite tests of (12)-(14), with no random sampling. Parent indices precede children."""
from fractions import Fraction as F
from itertools import product
from math import prod


def recurse(parent, t, marks):
    """Two passes in one. Return R and the minimum weight W."""
    n = len(parent)
    children = [[] for _ in parent]
    for i, p in enumerate(parent):
        if p >= 0:
            children[p].append(i)
    odd = [None]*n
    costs = [None]*n
    for i in reversed(range(n)):
        odd[i] = (1 - (-1)**marks[i]*prod(1-2*t[j]*odd[j] for j in children[i]))*F(1, 2)
        table = {0: F(0)}
        for j in children[i]:
            table = {b: min(x+costs[j][b ^ a] for a, x in table.items()) for b in (0, 1)}
        costs[i] = [2*(1-t[i])*b + min(x+(a ^ b ^ marks[i]) for a, x in table.items())
                    for b in (0, 1)]
    return (sum((1-t[i])*odd[i] for i in range(n)),
            sum(costs[i][0] for i, p in enumerate(parent) if p < 0))


def edge_sets(parent):
    return product(*[(0, 1) if p >= 0 else (0,) for p in parent])


def direct(parent, t, marks, verify_colors):
    """Group by actual vertex sets, independently enumerate the minimum over all joins."""
    n = len(t)
    mean = second = weight = F(0)
    best = None
    chosen = None
    colors = {}
    cuts = 0
    for links in edge_sets(parent):
        cuts += 1
        single = list(marks)
        cost = F(0)
        # First read links as the selected join, with singleton choices forced.
        for i, included in enumerate(links):
            if included:
                single[i] ^= 1
                single[parent[i]] ^= 1
                cost += 2*(1-t[i])
        cost += sum(single)
        if best is None or cost < best:
            best = cost
            chosen = (links, single)
        # Now independently read links as retained edges in the random partition.
        blocks = [{i} for i in range(n)]
        for i in reversed(range(n)):
            if links[i]:
                blocks[parent[i]].update(blocks[i])
                blocks[i].clear()
        blocks = [s for s in blocks if s]
        odd_count = sum(sum(marks[j] for j in block) % 2 for block in blocks)
        mass = prod(p if live else 1-p for live, p in zip(links, t))
        weight += mass
        mean += mass*odd_count
        second += mass*odd_count**2
        if verify_colors:
            for signs in product((-1, 1), repeat=len(blocks)):
                word = [0]*n
                for block, sign in zip(blocks, signs):
                    for j in block:
                        word[j] = sign
                key = tuple(word)
                colors[key] = colors.get(key, 0) + mass/2**len(blocks)
    assert weight == 1
    assert second-mean*mean <= 4*mean
    assert mean <= best <= 3*mean
    assert (mean, best) == recurse(parent, t, marks)
    if verify_colors:
        law = {x: prod(1+t[i]*x[i]*x[p] for i, p in enumerate(parent) if p >= 0)*F(1, 2**n)
               for x in product((-1, 1), repeat=n)}
        assert law == colors
        # Pick signs successively and check the actual squared linear statistic.
        links, single = chosen
        y = dict.fromkeys(law, 0)
        for flags, edge in [(links, True), (single, False)]:
            for i, active in enumerate(flags):
                if active:
                    u = {x: x[i] - (x[parent[i]] if edge else 0) for x in law}
                    sign = -1 if sum(law[x]*y[x]*u[x] for x in law) > 0 else 1
                    y = {x: y[x]+sign*u[x] for x in law}
        assert mean <= sum(law[x]*y[x]**2 for x in law) <= best
        by_score = {}
        for x, value in y.items():
            parity = prod(x[i] for i, b in enumerate(marks) if b)
            assert by_score.setdefault(value, parity) == parity
    return cuts, len(colors)


def main():
    if not __debug__:
        raise RuntimeError("Checks require Python assertions")
    cases = cuts = words = trees = 0
    for n in range(1, 7):
        for parent in product(*(range(-1, i) for i in range(n))):
            trees += 1
            # Alternating nearly frozen, unbiased, and intermediate links.
            levels = (F(999, 1000), F(0), F(1, 2), F(1, 19), F(19, 20))
            t = [F(0) if p < 0 else levels[(2*i+p) % len(levels)]
                 for i, p in enumerate(parent)]
            for k, marks in enumerate(([1]*n, [i % 2 for i in range(n)], [0]*(n-1)+[1])):
                cases += 1
                c, u = direct(parent, t, marks, k == 0)
                cuts += c
                words += u
    print(f"forests {trees}, marked cases {cases}, cut sets {cuts}, colored words {words}")
    # Explicit cycle boundary, outside the hypothesis of (12).
    t = F(1, 2)
    triangle = {x: prod(1+t*x[i]*x[i-1] for i in range(3))
                for x in product((-1, 1), repeat=3)}
    corr = sum(x[0]*x[1]*v for x, v in triangle.items())/sum(triangle.values())
    assert t+(1-t)*t**2 == F(5, 8) < corr == F(2, 3)
    print("triangle control: independent retention 5/8, actual 2/3")


if __name__ == "__main__":
    main()
