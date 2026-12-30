"""Finite row and price checks for the low-weight slice construction."""
from itertools import combinations, product
from random import Random
from collections import Counter

from layout import sizes, left, layout


def complete(n, m, model, bits, eps, fallback):
    """Construct the forced face record at one requested word."""
    groups, links, gadgets, threshold = model
    x = (1, *bits)
    true = {j for i, g in enumerate(groups) if x[i] for j in g}
    zeros = set(range(m))-true
    extreme = set()
    used = set()
    pairs, exits, exceptions, readers = set(), set(), set(), set()
    active = {j for g in groups for j in g}
    k = sizes(n)[2]

    def take(a):
        assert 0 <= a < 9*m//2 and a not in used
        used.add(a)

    def edge(a, b, exceptional=False):
        take(a)
        take(b)
        pairs.add(tuple(sorted((a, b))))
        if exceptional:
            exceptions.add(tuple(sorted((a, b))))
            assert a//3 not in active and b//3 not in active
        elif threshold is not None:
            assert left(a, threshold, k) != left(b, threshold, k)

    def exit_to(a, l):
        take(a)
        assert l < m
        exits.add((a, l))

    def internal(r, s, bit):
        if bit:
            exit_to(r, r//3)
            exit_to(s, s//3)
        else:
            edge(r, s)

    for i, r, s in links:
        internal(r, s, x[i])
    for flag, (i, j, r, s, h, a, t, b) in zip(eps, gadgets, strict=True):
        readers.add(r)
        internal(r, s, x[j])
        if x[i]:
            exit_to(h, h//3)
        else:
            edge(h, a)
        if x[j]:
            exit_to(t, t//3)
        else:
            edge(t, b)
        if flag and x[i] and x[j]:
            edge(a, b, True)
        else:
            if x[i]:
                exit_to(a, fallback[a])
            if x[j]:
                exit_to(b, fallback[b])
    for row in range(9*m//2):
        if row not in used:
            exit_to(row, 0)
    z = {r for r, l in exits if l == r//3 and l in true and r//3 < k}
    if threshold is None:
        # All bank labels have all three products available.
        z = {r for r, l in exits if l == r//3 and l in true}
    assert len(true) == 2*(n-1)*(1+sum(bits))
    assert (0 in true) == (0 in z)
    assert (not zeros.intersection(true)) and len(used) == 9*m//2
    assert len(exceptions) <= (1+sum(bits))*sum(bits)//2
    for flag, (i, j, r, s, h, a, t, b) in zip(eps, gadgets, strict=True):
        assert (r in z) == (x[i]*x[j] == 1)
        assert (tuple(sorted((a, b))) in pairs) == bool(flag*x[i]*x[j])
        assert ((a, fallback[a]) in exits) == bool(x[i]-flag*x[i]*x[j])
        assert ((b, fallback[b]) in exits) == bool(x[j]-flag*x[i]*x[j])
    extreme.update(("E", *e) for e in pairs)
    extreme.update(("Y", *e) for e in exits)
    extreme.update(("X", j) for j in true)
    extreme.update(("Z", r) for r in z)
    return extreme, true, exceptions


def configurations(n, m, model, eps, fallback):
    """Check uniqueness of each anchor and the affine reconstruction."""
    groups, _, gadgets, _ = model
    words = tuple(product((0, 1), repeat=n))
    full = {word: complete(n, m, model, word, eps, fallback) for word in words}
    base = full[(0,)*n][0]
    singles, products = {}, {}
    for word, (point, true, exc) in full.items():
        indices = tuple(i+1 for i, b in enumerate(word) if b)
        if len(indices) > 2:
            continue
        assert len(exc) <= 3
        pins = {groups[i][0] for i in indices}
        hits = [w for w, (_, on, _) in full.items() if len(on)==len(true) and pins <= on]
        assert hits == [word]
        if indices:
            (singles if len(indices) == 1 else products)[indices] = point
    columns = {}
    for (i,), rec in singles.items():
        col = Counter(rec)
        col.subtract(base)
        columns[i,] = col
    for (i, j), rec in products.items():
        col = Counter(rec)
        col.subtract(base)
        col.subtract(columns[i,])
        col.subtract(columns[j,])
        columns[i, j] = col
    for flag, (i, j, r, s, h, a, t, b) in zip(eps, gadgets, strict=True):
        if i == 0:
            continue
        expected = Counter({("Z", r): 1})
        if flag:
            expected["E", *sorted((a, b))] += 1
            expected["Y", a, fallback[a]] -= 1
            expected["Y", b, fallback[b]] -= 1
        assert columns[i, j] == expected
    for word, (point, _, _) in full.items():
        rec = Counter(base)
        for ind, col in columns.items():
            if all(word[i-1] for i in ind):
                rec.update(col)
        assert rec == Counter(point)
    return len(words)

def test_layouts():
    rng = Random(301216)
    layouts = records = switches = bank = 0
    for n in (3, 4, 5, 6, 7, 8, 12, 19, 32, 50):
        a, q, k, m = sizes(n)
        samples = [[3*r+slot for r in range(2*q)] for slot in range(3)]
        samples += [list(range(2*q)), list(range(3*m, 3*m+2*q))]
        samples += [rng.sample(range(9*m//2), 2*q) for _ in range(21)]
        for idx, external in enumerate(samples):
            model = layout(n, external)
            layouts += 1
            if n > 6:
                for l in (0, 1, 2):
                    bits = [1]*l + [0]*(n-l)
                    eps = [1]*q
                    complete(n, m, model, bits, eps, {r: r % m for r in external})
                records += 3
                continue
            fallback = {r: (r//3 if r < 3*m and idx % 2 else rng.randrange(m)) for r in external}
            masks = list(product((0, 1), repeat=q)) if n == 3 and idx == 0 else [
                (0,)*q, (1,)*q, tuple(rng.randrange(2) for _ in range(q))]
            for eps in masks:
                records += configurations(n, m, model, eps, fallback)
                switches += 1
    for n in (3, 5, 7):
        a, q, k, _ = sizes(n)
        width = a*(n+1)
        m = 4*((width*(2*q+1)+3)//4)
        external = [3*i*width for i in range(2*q)]
        model = layout(n, external, bank=True)
        assert min(model[0][0]) == 2*q*width
        for picked in combinations(range(n), 2):
            bits = [int(i in picked) for i in range(n)]
            _, _, exc = complete(n, m, model, bits, (1,)*q, {r: 0 for r in external})
            assert len(exc) == 3
            bank += 1
    print("balanced layouts", layouts, "full switch cases", switches)
    print("face records", records, "last-bank tests", bank)


if __name__ == "__main__":
    test_layouts()
