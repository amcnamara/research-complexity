"""Exact fixed-winner checks for the two boundary examples. Integer row units."""
from itertools import combinations, product


def loss(s, t, j):
    direct = t*(1-s)+(s-t)*j+j*(j-1)//2
    assert direct == (s-t+j)*(s-1-t+j)//2
    return direct


def pair_case():
    pairs = list(combinations(range(6), 2))
    units = [tuple(int(i == j) for j in range(15)) for i in range(15)]
    samples = units + [tuple(x+y for x, y in zip(a, b)) for a, b in combinations(units, 2)]
    samples += [(1,)*15, (1, 2, 1, 1)+(0,)*11, (10**35, 1, 1, 0)+(0,)*11]
    words = []
    for s, t, *v in product(range(2), repeat=8):
        f = [loss(s, t, v[i]+v[j]) for i, j in pairs]
        assert min(f) >= 0
        words.append(f)
    assert all(list(u) in words for u in units)
    hits = losses = failures = 0
    for w in samples:
        X = w[2]-w[3]
        rows = (*w, max(0, X), max(0, -X))
        aux = (0, -w[0], -sum(w))
        for h, q in product(range(3), range(2)):
            deficit = max(0, X)-q*X-aux[h]
            assert deficit >= 0
            if X and w[1] < w[0] and q == int(X > 0):
                failures |= 1 << q
            # All six choices inherit precisely the first 15 coordinates.
            for f in words:
                cols = [u+int(h == 2 or (h == 1 and i == 0))
                        for i, u in enumerate(f)] + [1-q, q]
                paid = sum(x*y for x, y in zip(rows, cols))
                assert paid == sum(x*y for x, y in zip(w, f))+deficit
                hits += deficit == 0
                losses += deficit > 0
    assert failures == 3
    print("pair prices", len(samples), "inherited entries", hits+losses,
          "contacts", hits, "losses", losses)


def triple_case():
    labels = range(1, 10)
    pairs = list(combinations(labels, 2))
    masks = list(combinations(labels, 3))
    index = {edge: i for i, edge in enumerate(pairs)}
    special = [index[1, 3], index[1, 4]]
    total = 4096*56
    words = []
    for s, t, *bits in product(range(2), repeat=11):
        v = [0, *bits]
        b = [2*t*(1-s)+3*(s-t)*(v[i]+v[j])+6*v[i]*v[j] for i,j in pairs]
        B = sum(b)
        assert B >= 0 and (B > 0 or not any(b))
        pure = []
        for mask in masks:
            value = loss(s, t, sum(v[i] for i in mask))
            assert 6*value == sum(b[index[e]] for e in combinations(mask, 2))
            pure.append(value)
        words.append((b, B, pure))
    tests = genuine = 0
    for shift in (-1, 0, 1):
        mass = {3: 2+shift, 4: 2-shift, **{i: 8 for i in range(5, 10)}}
        counts = [(4096-sum(mass.values()) if 1 not in mask else
                   56*mass[mask[-1]] if 2 in mask else 0) for mask in masks]
        assert sum(counts) == total and sum(c > 0 for c in counts) == 63
        edges = [sum(c for c, M in zip(counts, masks) if i in M and j in M)
                 for i, j in pairs]
        for step in (0, 7, -1):
            # Adding 7 to all pairs adds one copy of each pure mask.
            # Subtracting 1 tests only the larger cone, never a mixture row.
            w = [x+step for x in edges]
            twice_gap = sum(w[index[1,i]] for i in range(2,10))-2*w[index[1,2]]
            assert twice_gap == 6*step
            wanted = {special[0]} if shift < 0 else {special[1]} if shift > 0 else set(special)
            minimum = (2-abs(shift))*56 + step
            assert minimum > 0
            assert {i for i, x in enumerate(w) if x == min(w)} == wanted
            found = set()
            for b, B, pure in words:
                value = sum(u*x for u, x in zip(b, w))
                if step >= 0:
                    assert value == 6*sum((c+int(step == 7))*g for c,g in zip(counts, pure))
                    genuine += 1
                if B:
                    assert value >= B*minimum > 0
                    if value == B*minimum:
                        i, = [i for i, entry in enumerate(b) if entry]
                        assert b[i] == B
                        found.add(i)
                else:
                    assert value == 0
                tests += 1
            assert found == wanted
    print("triple pure entries", len(words)*len(masks), "mixture entries", genuine,
          "cone-only entries", tests-genuine)


if __name__ == "__main__":
    pair_case()
    triple_case()
