"""Exact gate and slot identities on fixed finite controls. No coverage oracle."""
from itertools import combinations, product


def pair(x, y):
    return max(x, y), max(3*x, 5*y), max(4*x, 6*y), max(x+5*y, 3*x+y)


def rows(n):
    tests = 0
    labels = range(n)
    r = n // 4
    # Rows have singleton field one in units of tau*(2*r-1).
    marks = [set(a) for a in combinations(labels, 2*r)]
    for A in marks:
        for B in marks:
            observed = 0
            for i, j in combinations(labels, 2):
                if i in B-A and j in A-B:
                    i, j = j, i
                if i not in A-B or j not in B-A:
                    continue
                # The physical comparison for each pair uses index order.
                x, y = int(i < j), int(j < i)
                p, q, u, v = pair(x, y)
                pp, qq, uu, vv = pair(y, x)
                assert u > v and uu > vv
                assert p == 1 and pp == 1 and pp - (y if x else x) == 1
                assert q == (3 if x else 5) and qq == (5 if x else 3)
                assert uu - (4*y if x else 6*x) == (6 if x else 4)
                assert u == p+q and uu == pp+qq
                observed += 1
            assert observed == len(A-B)**2
            tests += 1
    return tests


def net():
    # Two input labels. Repeated wires, shared ancestors, and both orientations.
    graph = [("+", 0, 0), ("m", 2, 1), ("m", 3, 0), ("+", 4, 3),
             ("m", 5, 4), ("+", 6, 6), ("m", 2, 7), ("m", 8, 6)]
    steps = ["leaf", "leaf", "p", "q", "m", "zero"]
    def add(u, v):
        steps.append((u, v))
        return len(steps)-1

    def scale(u, shift):
        for _ in range(shift):
            u = add(u, u)
        return u

    def loads(x, y, sign):
        count = [0]*len(steps)
        count[x] += sign
        count[y] -= sign
        for j in range(len(steps)-1, 5, -1):
            for a in steps[j]:
                count[a] += count[j]
        return count[2:5]

    samples = 0
    # Formal choices include incompatible ones, a stronger test of net coefficients.
    for choice in product((0, 1), repeat=5):
        del steps[6:]
        old = [(0, 5), (1, 5)]
        decisions = iter(choice)
        l, r = add(2, 3), 4
        for i, (op, a, b) in enumerate(graph, 1):
            l, r = scale(l, 2), scale(r, 2)
            x, f = old[a]
            y, g = old[b]
            if op == "+":
                old.append((add(x, y), add(f, g)))
                continue
            left, right = add(add(x, g), l), add(add(y, f), r)
            for sign in (1, -1):
                p, q, m = loads(left, right, sign)
                assert p == q == -m and p*sign >= 4**i // 2
                samples += 1
            old.append(((left, right)[next(decisions)], add(add(f, g), r)))
    return samples


if __name__ == "__main__":
    for a, b in product(range(-24, 25), repeat=2):
        p, q, u, v = pair(a, b)
        assert p+q == max(u, v)
    print("scalar pairs", 49**2)
    print("balanced row pairs", rows(4) + rows(8))
    print("oriented trace gaps", net())
