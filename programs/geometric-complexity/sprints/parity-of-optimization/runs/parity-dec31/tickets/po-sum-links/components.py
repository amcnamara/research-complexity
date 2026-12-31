"""Exact small tests of the component obstruction, including every auxiliary gap."""
from itertools import combinations, product
from collections import Counter


def subsets(items):
    return [frozenset(c) for n in range(len(items)+1) for c in combinations(items, n)]


def labels(k):
    return [(i,) for i in range(k)] + list(combinations(range(k), 2))


def alphabet(k):
    return tuple(1 if len(q) == 1 else -2 for q in labels(k))


def center(k, A):
    return (1, *(z if set(q) <= A else 0 for q, z in zip(labels(k), alphabet(k), strict=True)))


def slack(w, k, x):
    return w[0] - sum(w[n] for n, q in enumerate(labels(k), 1) if set(q) <= x)


def mix(w, z, a, b):
    return tuple(a*u + b*v for u, v in zip(w, z, strict=True))


def mask(q, w):
    a = w[0]
    diffs = {}
    E = 0
    for i, z in enumerate(q, 1):
        u, v = w[i], w[i]-z*a
        diffs[i, "abs0"] = 2*u
        diffs[i, "abs1"] = 2*v
        diffs[i, "min"] = abs(u)-abs(v)
        E += min(abs(u), abs(v))
    m = a-4*E
    beta = max(0, m)
    out = [a-beta]
    for i, z in enumerate(q, 1):
        t = (4 if z == 1 else -2)*w[i] - 2*a
        diffs[i, "t"] = t
        diffs[i, "shift"] = t-beta
        B = max(0, t)-max(0, t-beta)
        out.append(w[i]-z*B)
    assert len(diffs) == 5*len(q)
    return tuple(out), beta, m, diffs, E


def strict_exit(w, u, coord, tag, gap, diffs):
    # Verify constancy on the entire segment or bound the gap over [0,1]
    # for every possible value of the one global input of a shifted clamp.
    assert w[coord] == u[coord] and w[0] == u[0] == 1
    assert gap
    if tag == "shift":
        t = diffs[coord, "t"]
        assert abs(t) == 2 and t*(t-1) > 0


def test(k):
    words = subsets(range(k))
    centers = {A: center(k, A) for A in words}
    q = alphabet(k)
    tests = Counter()
    for A, w in centers.items():
        out, beta, m, diffs, E = mask(q, w)
        assert not any(out) and (beta, m, E) == (1, 1, 0)
        for x in words:
            assert slack(w, k, x) == (1-len(A & x))**2
            if not A.isdisjoint(x) or len(x) < 2:
                continue
            tests["disjoint large words"] += 1
            j, l = sorted(x)[:2]
            u, v = centers[A | {j}], centers[A | {l}]
            assert slack(u, k, x) == slack(v, k, x) == 0
            for (i, tag), gap in diffs.items():
                if gap:
                    strict_exit(w, u if w[i] == u[i] else v, i, tag, gap, diffs)
                    tests["strict exits"] += 1
        for B, u in centers.items():
            if len(A ^ B) == 1:
                assert mask(q, mix(w, u, 1, 1))[2] < 0
            for a, b in ((256, 1), (1, 1)):
                z = mix(w, u, a, b)
                p, beta, m, _, E = mask(q, z)
                code = None
                if beta:
                    code = (1, *(d if abs(y-d*z[0]) < abs(y) else 0
                                 for d, y in zip(q, z[1:], strict=True)))
                    assert sum(abs(z[i]-z[0]*code[i]) for i in range(len(z))) == E
                    assert p == mix(z, code, 1, -beta)
                    if a == 256:
                        assert code == w
                else:
                    assert p == z
                tests["active" if beta else "inactive"] += 1
                for x in words:
                    h = slack(p, k, x)
                    assert h >= 0
                    load = slack(code, k, x) if beta else 0
                    assert load >= 0 and slack(z, k, x) == h + load*abs(m)
                    if k == 2:
                        # Repaired four-cycle, with direct gaps at the pulled price.
                        assert h == (abs(p[0]), abs(p[0]-p[1]), abs(p[0]-p[2]),
                                     abs(p[0]-sum(p[1:])))[words.index(x)]
                    tests["pullback identities"] += 1
    views = set()
    for A in subsets(range(k-1)):
        view = tuple(slack(centers[A], k, {i, k-1}) for i in range(k-1))
        assert view == tuple(int(i not in A) for i in range(k-1))
        views.add(view)
    assert len(views) == 2**(k-1)
    tests["projected sets"] = len(views)
    print(f"{k} bits, {len(diffs)+1} helper maxima", dict(tests))


def matching(h):
    # One or three crossings of the first triple in each block of six.
    es = list(combinations(range(6*h), 2))
    q = (1,) * len(es)
    cuts = [set(range(6*j, 6*j+3)) for j in range(h)]
    delta = [{i for i, (u, v) in enumerate(es, 1) if (u in cut) != (v in cut)}
             for cut in cuts]
    vertices = set(range(6*h))
    modes = [[(0, 3), (1, 2), (4, 5)], [(0, 3), (1, 4), (2, 5)]]
    views, exits = set(), 0
    for pattern in product((0, 1), repeat=h):
        matching_edges = {(6*j+u, 6*j+v) for j, b in enumerate(pattern) for u, v in modes[b]}
        assert len(matching_edges) == 3*h and set().union(*matching_edges) == vertices
        w = (1, *(int(e in matching_edges) for e in es))
        p, beta, m, diffs, E = mask(q, w)
        assert not any(p) and (beta, m, E) == (1, 1, 0)
        view = tuple(sum(w[i] for i in group)-1 for group in delta)
        assert view == tuple(2*b for b in pattern)
        views.add(view)
        for j, group in enumerate(delta):
            # Identity by rows on the approach with every edge price raised.
            coeff = [0] * len(w)
            for i in group:
                coeff[i] += 1
                coeff[0] -= w[i]
            coeff[0] += view[j]
            assert coeff == [-1] + [int(i in group) for i in range(1, len(w))]
            if not view[j]:
                continue
            for (i, tag), gap in diffs.items():
                if not gap:
                    continue
                # Give a specific zero-slack endpoint preserving edge e.
                e = es[i-1]
                left, right = set(cuts[j]), vertices - cuts[j]
                fixed = {e} if w[i] else set()
                if w[i]:
                    left.difference_update(e)
                    right.difference_update(e)
                if not (w[i] and i in group):
                    a = next(iter(left & set(e) or left))
                    b = next(t for t in (right & set(e) if set(e) <= right else right)
                             if {a, t} != set(e))
                    fixed.add(tuple(sorted((a, b))))
                    left.remove(a)
                    right.remove(b)
                for side in (left, right):
                    s = sorted(side)
                    fixed.update(zip(s[::2], s[1::2], strict=True))
                assert len(fixed) == 3*h and set().union(*fixed) == vertices
                u = (1, *(int(t in fixed) for t in es))
                assert sum(u[f] for f in group) == 1
                strict_exit(w, u, i, tag, gap, diffs)
                exits += 1
    assert len(views) == 2**h
    print(f"Matching control: {h} triple cuts, {len(views)} distinct sets, {exits} strict exits")


if __name__ == "__main__":
    test(2)
    test(5)
    matching(3)
