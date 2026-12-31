"""Exact witnesses after deleting an edge or a single omission request.

Rows of every decoder are supplied explicitly. All tests are coefficient
identities on the matrix units, without search for dictionaries.
"""
from collections import Counter
from itertools import chain, product


def plus(*maps):
    out = Counter()
    for part in maps:
        out.update(part)
    return {i: x for i, x in out.items() if x}


def times(a, v):
    return {i: a*x for i, x in v.items() if a*x}


def run(u, r, n):
    assert 1 <= r <= u-4 and n >= 3
    a, b, c = range(3)
    tags = [r+2, r+3]
    noise = list(range(3, r+2))
    last = u-1
    base = {}
    def label(row, j):
        return ("bank", row, j)

    def bank(row):
        return [label(row, j) for j in range(u)]

    def unit(row, j):
        return {(row, j): 1}

    for row in range(r+4):
        for j in range(u):
            base[label(row, j)] = unit(row, j)

    def part(i):
        return i % 2

    def path(i):
        return ("path", i)

    def supply(p):
        return [("extra", p, k, j) for k in range(r) for j in range(u)]

    def axes(p, k):
        return [p] if k == 0 else [p, noise[k-1]]

    def columns(j):
        return [last] if j == 0 else [last, j-1]

    for p in (a, b):
        for ell in supply(p):
            _, _, k, j = ell
            base[ell] = {(row, col): 1 for row in axes(p, k) for col in columns(j)}

    # Functional dual to the omitted basis entry. The row transform is
    # g[0] = e[p], g[k] = e[p]+e[noise[k-1]]. The column transform is
    # w[0] = f[last], w[j] = f[last]+f[j-1].
    def dual(p, k, j, v):
        def coeff(col):
            if k:
                return v.get((noise[k-1], col), 0)
            return v.get((p, col), 0)-sum(v.get((t, col), 0) for t in noise)
        return coeff(j-1) if j else coeff(last)-sum(coeff(z) for z in range(last))
    for p in (a, b):
        for ell in supply(p):
            for other in supply(p):
                assert dual(*ell[1:], base[other]) == (ell == other)

    short = lambda p: bank(p)[:-1]
    tagset = bank(tags[0])+bank(tags[1])
    tests = {}
    def add(key, rows, labels):
        q = 1 + len(tests)
        first, second = q % (u**4), q // (u**4)
        assert second < u**4
        word = {row: 1 for row in rows}
        word.update({tags[0]: first, tags[1]: second})
        paid = tagset + labels
        assert len(set(paid)) == len(paid) <= (r+4)*u
        tests[key] = (word, set(paid))

    for row in range(r+2):
        add(("base", row), [row], bank(row))
    for p, k in product((a, b), range(r)):
        add(("aux", p, k), axes(p, k), supply(p)[k*u:(k+1)*u])
    add(("left",), [a], short(a)+[path(0)])
    add(("right",), [part(n-1), c], short(part(n-1))+short(c)+[path(n-1)])
    for i in range(n-1):
        add(("edge", i), [a, b], short(a)+short(b)
            +list(chain.from_iterable(bank(t) for t in noise))+[path(i), path(i+1)])
    for i in range(1, n-1):
        p = part(i)
        for ell in supply(1-p):
            add(("omit", i, ell), [p], short(p)+bank(c)
                +[v for v in supply(1-p) if v != ell]+[path(i)])
    assert len(set(tuple(sorted(v.items())) for v, _ in tests.values())) == len(tests)
    assert 2+len(tests) <= u**8
    assert len(base) == (3*r+4)*u and len(base)+n <= u**3
    assert max(len(paid) for _, paid in tests.values()) == (r+4)*u-1

    def dictionary(deleted):
        k = deleted[1]
        defect = k if deleted[0] == "omit" else None
        t = [0 if i <= k else (-1)**(n-1-i) for i in range(n)]
        d = base.copy()
        for i in range(n):
            d[path(i)] = plus(unit(part(i), last), times(t[i], unit(c, last)))
        if defect is not None:
            d[path(k)] = plus(d[path(k)], base[deleted[2]])
        return d, defect, t

    def coefficients(key, j, defect, t, deleted):
        kind = key[0]
        if kind == "aux":
            p, k = key[1:]
            ans = {("extra", p, k, 0): 1}
            if j != last:
                ans = {("extra", p, k, j+1): 1, ("extra", p, k, 0): -1}
            return ans
        if kind == "base" or j != last:
            return {label(row, j): 1 for row in tests[key][0] if row not in tags}
        if kind in ("left", "right"):
            return {path(0 if kind == "left" else n-1): 1}
        i = key[1]
        if kind == "omit":
            if i == defect:
                return {path(i): 1, deleted[2]: -1}
            return {path(i): 1, label(c, last): -t[i]}
        assert kind == "edge"
        if defect not in (i, i+1):
            return {path(i): 1, path(i+1): 1}
        _, p, k, q = deleted[2]
        ans = {path(defect): 1}
        if q:
            ans[label(p, q-1)] = -1
        if k:
            for col in columns(q):
                ans[label(noise[k-1], col)] = -1
        return ans

    checks = 0
    cuts = [key for key in tests if key[0] in ("omit", "edge")]
    assert len(cuts) == (n-2)*r*u+n-1
    for deleted in cuts:
        d, defect, t = dictionary(deleted)
        for key, (word, paid) in tests.items():
            if key == deleted:
                continue
            for j in range(u):
                coeff = coefficients(key, j, defect, t, deleted)
                coeff.update({label(row, j): word[row] for row in tags})
                assert set(coeff) <= paid
                got = plus(*(times(mult, d[l]) for l, mult in coeff.items()))
                assert got == {(row, j): v for row, v in word.items() if v}
                checks += 1
        # Both untagged unit requests fixing the tag banks stay exact.
        assert all(d[l] == base[l] for l in tagset)
        # The omitted equation cannot use this missing coordinate.
        if defect is None:
            i = deleted[1]
            assert t[i] == 0 and abs(t[i+1]) == 1
        else:
            assert dual(*deleted[2][1:], d[path(defect)]) == 1
    print((u, r, n), "labels, largest list, essential requests, output identities",
          len(base)+n, (r+4)*u-1, len(cuts), checks)


if __name__ == "__main__":
    for size in ((5, 1, 8), (6, 2, 5), (8, 3, 7)):
        run(*size)
