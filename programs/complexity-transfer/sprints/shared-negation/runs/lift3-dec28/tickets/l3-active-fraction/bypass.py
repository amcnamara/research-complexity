"""Order on the observed signals, including the input of a later NOT."""

from itertools import combinations_with_replacement, product
from random import Random


def prefix_test(steps=4, n=7, b=1):
    checked = 0
    # Every binary cut increasing horizontally and decreasing vertically.
    for row in combinations_with_replacement(range(n+2), steps+1):
        points = [[int(i >= a) for i in range(n+1)] for a in row]
        bad = sum(points[t][i-b] != points[t-1][i+b]
                  for i in range(b, n-b+1) for t in range(1, steps+1))
        vertical = sum(points[t][i] != points[t-1][i]
                       for i in range(n+1) for t in range(1, steps+1))
        horizontal = sum(points[t][i] != points[t][i-1]
                         for i in range(1, n+1) for t in range(steps))
        assert bad <= vertical + 2*b*horizontal
        checked += 1
    return checked


def weighted_steps():
    checked = 0
    for h, lag in product(range(1, 11), repeat=2):
        b = h + lag
        for p in range(b, 80-b+1):
            for e, f in product(range(h+1), repeat=2):
                q = p + lag + e - f
                assert p-b <= q <= p+b
                assert q+f == p+e+lag
                checked += 1
    return checked


def simulate(dag, x):
    values = list(x)
    for op, a, b in dag:
        if op == "~":
            z = 1 - values[a]
        elif op == "&":
            z = values[a] & values[b]
        else:
            z = values[a] | values[b]
        values.append(z)
    return values


def compositions():
    rng = Random(16037)
    checked = cuts = 0
    # Longer fixed length words compare lexicographically as tuples.
    for _ in range(250):
        n = 4
        nodes = list(range(n+12))
        dag = [(rng.choice("~&|"), rng.randrange(i), rng.randrange(i))
               for i in nodes[n:]]
        parent = {i: set() for i in nodes}
        cones = {i: set() for i in nodes}
        taps = {}
        for i, (op, a, b) in enumerate(dag, n):
            parent[i] = {a} if op == "~" else {a, b}
            cones[i] = set().union(*(cones[j] for j in parent[i]))
            if op == "~":
                taps[i] = a
                cones[i].add(i)
        # Keep just actual paths to the decision.
        live = {nodes[-1]}
        for i in reversed(nodes):
            if i in live:
                live |= parent[i]
        nots = sorted(cones[nodes[-1]])
        if not nots:
            continue
        simulations = [simulate(dag, x) for x in product((0, 1), repeat=n)]
        for _ in range(8):
            ordinary = {i for i in live if rng.randrange(6) == 0}
            chosen = {i for i in nots if rng.randrange(3) == 0}
            signed = set().union(*(cones[i] for i in ordinary | chosen))
            cut = ordinary | signed | {taps[i] for i in signed}
            # Complete any unmarked paths by exposing selected raw signals.
            base = {nodes[-1]}
            for i in reversed(nodes):
                if i in base and i not in cut:
                    base |= parent[i]
            ordered = (base & set(range(n))) - cut
            cuts += 1

            def encode(z):
                def digits(indices):
                    return tuple(z[taps[i]] for i in sorted(indices))
                extra = [digits(cones[i])+(z[i],) for i in sorted(ordinary)]
                extra.extend(digits(cones[i]) for i in sorted(signed))
                extra.extend((z[i],) for i in sorted(ordered))
                return extra, digits(nots), z[-1]

            entries = [encode(z) for z in simulations]
            for (e, p, a), (f, q, b) in product(entries, repeat=2):
                if all(i <= j for i, j in zip(e, f)):
                    assert p < q or (p == q and a <= b)
                    checked += 1
    return cuts, checked


def later_gate():
    # A raw export a and a later marked NOT of b. The NOT of a follows
    # the mark on a but precedes the NOT of b in global topological order.
    a0, b0 = 1, 0
    a1, b1 = 0, 1
    assert b0 <= b1 and 2*b0+a0 < 2*b1+a1
    assert (a0, b0) > (a1, b1)
    assert a0 > a1  # the own-ancestor check excludes this link


def grouped():
    checked = 0
    for h in range(1, 89):
        a = (h-1).bit_length()
        for u in range(a+1):
            l = 1 << (a-u)
            for z, d in product(range(h), (0, 1)):
                group = z // l
                fine = sum(2*z+d >= 2*group*l+j for j in range(1, 2*l))
                assert fine % 2 == d and group*l + fine//2 == z
                assert 2*l*2**u == 2**(a+1)
                checked += 1
    return checked


if __name__ == "__main__":
    later_gate()
    print("corner checks", sum(prefix_test(b=b) for b in range(1, 4)))
    print("carrier adjustments", weighted_steps())
    print("cuts and comparable links", compositions())
    print("group selections", grouped())
