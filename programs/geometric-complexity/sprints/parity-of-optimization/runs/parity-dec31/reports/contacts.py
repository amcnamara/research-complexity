"""Exact fixtures for contact witnesses. No objective or winning word is sought."""
from itertools import combinations, product


def charts(bits):
    if not bits:
        yield None, ()
    elif len(bits) % 2:
        for a in bits:
            for _, rest in charts(tuple(i for i in bits if i != a)):
                yield a, rest
    else:
        a = bits[0]
        for b in bits[1:]:
            for _, tail in charts(tuple(i for i in bits if i not in (a, b))):
                yield None, ((a, b),) + tail


def edge(i, j):
    assert i != j
    return (i, j) if i < j else (j, i)


def chart_tests(m):
    first, second = tuple(range(m)), tuple(range(m, 2*m))
    possible = tuple(combinations(first, 2)) + tuple(combinations(second, 2))
    d = 2*(m//2)
    total = controls = pairings = 0
    slots = tuple(range(1, d+1))
    source = (0, m)
    for (off, left), (_, right) in product(charts(first), charts(second)):
        pairs = tuple(sorted(left+right))
        pairings += 1
        # At the first price all edge differences and all tests are zero.
        y = {e: -2*int(e in pairs) for e in combinations(range(2*m), 2)}
        singles = [(-1 if i == off else 1) for i in range(2*m)]
        p = {e: y[source]-y[e] for e in possible}
        H = sum(p.values())
        assert H == 2*d
        masks = {l: {} for l in slots}
        pref = 0
        for e in possible:
            pref += p[e]
            for l in slots:
                margins = (2*d*p[e]-H, 2*d*pref-(2*l-1)*H, (2*l+1)*H-2*d*pref)
                assert min(map(abs, margins)) >= 1
                masks[l][e] = all(v > 0 for v in margins)
                assert masks[l][e] == (e == pairs[l-1])
                for z in range(-2, 3):
                    w = z
                    for v in margins:
                        assert 4*v != 0 and w+4*v != 0
                        w = max(w+4*v, 0)-max(4*v, 0)
                    assert w == (z if masks[l][e] else 0)
                    controls += 1

        # A live switch passes its whole linear form. Use field names
        # as coefficient vectors and check every possible representative.
        labels = {(l,a): next(e[a] for e in possible if masks[l][e])
                  for l in slots for a in (0, 1)}
        assert all(singles[i] == 1 for i in labels.values())
        routed = {}
        for k in slots:
            for b in (0, 1):
                for i in first+second:
                    terms = [edge(i, h[b]) for h in possible if i not in h and masks[k][h]]
                    assert len(terms) <= 1
                    assert abs(sum(y[f]-y[source] for f in terms)) <= 2
                    routed[i,k,b] = terms[0] if terms else None
        fields = {}
        for l,k in combinations(slots, 2):
            block = []
            for a,b in product((0, 1), repeat=2):
                terms = [routed[e[a],k,b] for e in possible if masks[l][e]]
                assert terms == [edge(labels[l,a],labels[k,b])]
                assert y[terms[0]] == 0
                block.extend(terms)
            fields[l,k] = block
        for chosen in product(*pairs):
            keep = set(chosen)
            assert {labels[1,a] for a in (0, 1)} == set(pairs[0])
            # Two trials, one per endpoint of the first pair.
            for a in (0, 1):
                h = labels[1,a]
                g = routed[m,1,a]
                assert h < m and g == (h,m) and y[g] == 0
                c = m*(m-1)//2
                assert m*m-m*(2*m-1)+2*c == 0
                assert m-m*singles[h]-c*y[g] == 0
                if h in keep:
                    # The wrong trial leaks an ordinary single into the apex.
                    assert -m != 0
                    continue
                assert not set(g) <= keep
                for l in slots:
                    assert {labels[l,0], labels[l,1]} & keep == {chosen[l-1]}
                for (l,k), block in fields.items():
                    assert [e for e in block if set(e) <= keep] == [edge(chosen[l-1], chosen[k-1])]
                total += 1
    print('m, pairings, charts, strict switch checks', m, pairings, total, controls)
    return pairings, total, controls


def split_and_hide():
    # Coordinates are height and one other component. Repetitions allowed.
    points = list(product(range(3), range(2)))
    family = [set(p) for k in range(1, len(points)+1) for p in combinations(points,k)]

    def layer(a,i):
        return {p for p in a if p[0] % 2 == i}

    def sums(a,b):
        return {(x+u,y+v) for x,y in a for u,v in b}

    for a,b in product(family, repeat=2):
        for i in (0,1):
            assert layer(a|b,i) == layer(a,i) | layer(b,i)
            parts = [sums(layer(a,j),layer(b,i ^ j)) for j in (0,1)]
            assert layer(sums(a,b),i) == parts[0] | parts[1]
    print('ordered set pairs', len(family)**2)
    trials = 0
    for e,o in product(range(0,16,2),range(1,16,2)):
        # Heights and the second tag coordinate on the contact face.
        tri = [(2*e,0),(2*o,0),(e+o,1)]
        assert len(set(tri)) == 3
        assert (2*o-2*e)*1 != 0
        assert min(2*e,2*o) < e+o < max(2*e,2*o)
        assert (e+o) % 2 == 1
        for a,b in product(range(-5,6),repeat=2):
            h = max(2*a,2*b)
            assert max(h,a+b) == h
            assert (h == a+b) == (a == b)
            trials += 1
    print('height and tag score trials',trials)


if __name__ == '__main__':
    split_and_hide()
    tests = [chart_tests(m) for m in range(2,7)]
    print('totals',tuple(map(sum,zip(*tests))))
