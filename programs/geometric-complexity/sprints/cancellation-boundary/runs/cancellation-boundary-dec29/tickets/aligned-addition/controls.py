"""Exact finite checks of the two price tests and matching readouts."""
from collections import Counter
from itertools import combinations, product
from random import Random

from layout import layout, sizes
from records import complete


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def kernel_check():
    # A miniature row equation with pivot at coordinate zero.
    ell = (1, 1, 0, 1, 0)
    basis = [tuple(int(i == l) - ell[i]*(l == 0) for l in range(len(ell)))
             for i in range(1, len(ell))]
    assert all(dot(g, ell) == 0 for g in basis)
    tests = 0
    for u in product(range(-2, 3), repeat=len(ell)):
        a = [dot(u, g) for g in basis]
        if not any(a):
            continue
        j = next(i for i, t in enumerate(a) if t)
        assert 3*sum(map(abs, a)) > u[0]
        generators = []
        for i, g in enumerate(basis):
            if i == j:
                continue
            w = tuple(a[j]*x-a[i]*y for x, y in zip(g, basis[j], strict=True))
            assert dot(w, ell) == dot(w, u) == 0
            assert w[i+1] == a[j] and all(w[h+1] == 0 for h in set(range(4))-{i,j})
            generators.append(w)
        assert len(generators) == len(ell)-2
        tests += 1

    # Evaluate the whole small base, including planes not tied at u.
    b, size = 1, 4
    menu = set()
    for g, h in combinations(basis, 2):
        for x, y in product(range(-2*b, 2*b+1), repeat=2):
            if x or y:
                menu.add(tuple(x*l+y*r for l, r in zip(g, h, strict=True)))
    planes = [(g, h) for g, h in combinations(sorted(menu), 2)
              if any(g[i]*h[j] != g[j]*h[i] for i, j in combinations(range(1, 5), 2))]

    def support(u):
        return (b+1)*sum(abs(dot(u, g)) for g in basis) + sum(
            max(i*a+i*i*c for i in range(size+1))
            for g, h in planes for a, c in [(dot(u, g), dot(u, h))])

    u = (1, -1, 0, 1, 1)
    val = support(u)
    shifted = tuple(x+(val-u[0]+1)*y for x, y in zip(u, ell, strict=True))
    assert u[0] < val == support(shifted) < shifted[0]
    print("bounded prices", tests, "gauge test planes", len(planes))


def printed(m, model, eps, fallback):
    groups, links, gadgets, _ = model
    q = len(eps)
    u = Counter()
    bound = set()
    exits = set()
    rewards = set()
    used = set()

    def pair(a, b):
        used.update((a, b))
        key = ("E", *sorted((a, b)))
        rewards.add(key)
        return key

    def link(a, b, reader=False):
        pair(a, b)
        exits.update({(a, a//3), (b, b//3)})
        bound.add(b)
        if not reader:
            bound.add(a)

    for _, a, b in links:
        link(a, b)
    for flag, (_, _, r, s, l, a, t, b) in zip(eps, gadgets, strict=True):
        link(r, s, True)
        pair(l, a)
        pair(t, b)
        bound.update((l, t))
        exits.update({(l, l//3), (t, t//3), (a, fallback[a]), (b, fallback[b])})
        key = pair(a, b)
        u[key] += 1 if flag else -1
        u["Z", r] -= flag
    pr = q+1
    for e in rewards:
        u[e] += 2*pr
    for a in set(range(9*m//2))-used:
        exits.add((a, 0))
    for a, b in exits:
        u["Y", a, b] += pr
    for a in bound:
        u["X", a//3] -= pr
        u["Y", a, a//3] -= pr
        u["Z", a] += 2*pr
    for j in set(range(m))-set().union(*groups):
        u["X", j] -= pr
    u["X", groups[0][0]] += pr
    assert max(map(abs, u.values())) <= 3*pr+1
    return u


def boxes():
    rng = Random(32)
    copies = vertices = 0
    for n in (3, 4):
        a, q, k, m = sizes(n)
        outside = rng.sample(range(9*m//2), 2*q)
        model = layout(n, outside)
        fallback = {r: rng.randrange(m) for r in outside}
        masks = product((0, 1), repeat=q) if n == 3 else [(0,)*q, (1,)*q]
        for eps in masks:
            u = printed(m, model, eps, fallback)
            points = [complete(n, m, model, word, eps, fallback)[0]
                      for word in product((0, 1), repeat=n) if sum(word) <= 2]
            assert len(points) == q+1
            assert len({sum(u[e] for e in z) for z in points}) == 1
            assert len({sum(e[0]=="X" for e in z) for z in points}) == 3
            for row in (0, outside[0], 9*m//2-1):
                for z in points:
                    assert sum((e[0]=="Y" and e[1]==row) or
                               (e[0]=="E" and row in e[1:]) for e in z) == 1
            on = next(z for z in points if sum(e[0]=="X" for e in z) == 2*a)
            g = Counter(on)
            g.subtract(points[0])
            w = Counter({("X", 0): a})
            w.subtract(g)
            assert sum(v for e, v in w.items() if e[0]=="X") == 0
            assert max(map(abs, w.values())) < 3*a
            assert sum(v*u[e] for e, v in w.items()) == a*u["X", 0]
            # Scores on the q independently chosen perfect matchings, scaled by q.
            price = {e: rng.randrange(-4, 5) for e in sorted(set.union(*points))}
            c = [sum(price[e] for e in z) for z in points]
            values = [sum(c[i+1] if bit else c[0] for i, bit in enumerate(bits))
                      for bits in product((0, 1), repeat=q)]
            best = sum(max(c[0], val) for val in c[1:])
            assert max(values) == best
            assert values.count(best) == 2**sum(v == c[0] for v in c[1:])
            copies += 1
            vertices += len(values)
    print("exposed matching boxes", copies, "matching vertices", vertices)


def delete_factor():
    for p in range(1, 9):
        m = 2**p
        masked = []
        rest = []
        for j in range(m+1):
            # Two disjoint binary edge-or-exits choices and one folded plane.
            common = max(6*j*i-3*i*i for i in range(m+1))
            assert common == 3*j*j
            together = max(common+6*j*x-3*y for x, y in product((0, 1), repeat=2))
            masked.append(together)
            rest.append(together-common)
        assert all(y-2*x+w == 6 for w, x, y in zip(masked, masked[1:], masked[2:]))
        assert rest == [6*j for j in range(m+1)]
    print("common plane deletions", 8)


if __name__ == "__main__":
    kernel_check()
    boxes()
    delete_factor()
