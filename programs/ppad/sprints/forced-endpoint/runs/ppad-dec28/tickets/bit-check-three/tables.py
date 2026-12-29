"""Finite checks for the three assertions. No external input."""
from collections import Counter
from itertools import combinations, permutations, product


def directions(succ, pred):
    v = set(range(len(succ)))
    tails = {x for x in v if pred[succ[x]] == x}
    heads = {y for y in v if succ[pred[y]] == y}
    genuine = (heads ^ tails) - {0}
    full = {x for x in v if pred[succ[x]] != x or (x and succ[pred[x]] != x)}
    assert {succ[x] for x in tails} == heads
    assert full == genuine | (v - tails - heads) | ({0} - tails)
    return tails, heads, genuine, full


def weak_sources(k):
    """All legal full inputs, including a failed first composition."""
    n = 1 << k
    counts = Counter()
    for s in product(range(n), repeat=n):
        if not s[0]:
            continue
        for tail in product(range(n), repeat=n-1):
            p = (0,) + tail
            out, inc, genuine, full = directions(s, p)
            assert 0 not in inc and full
            if 0 in out:
                assert genuine
            else:
                assert 0 in full
            if len(full) == 1:
                if 0 in out:
                    assert full == genuine
                else:
                    assert full == {0} and not genuine
            counts[0 in out, len(full) == 1] += 1
    assert sum(counts.values()) == (n-1)*n**(2*n-2)
    print(f"k={k} by (valid first edge, unique full)", sorted(counts.items()))


def records(size, arrows):
    # Place an injection in the two tables, with self defaults.
    s, p = list(range(size)), list(range(size))
    for a, b in arrows:
        s[a], p[b] = b, a
    return tuple(s), tuple(p)


def changed(left, right):
    s, p = left
    t, q = right
    return {i for i in range(len(s)) if s[i] != t[i] or p[i] != q[i]}


def normalized(tab, expected, colour):
    s, p = tab
    assert not p[0] and s[0] and p[s[0]] == 0
    out, inc, genuine, full = directions(s, p)
    assert len(out | inc) == len(s)
    assert full == genuine == expected
    assert all(bool(x & (len(s)//2)) == colour for x in expected)


def spare_test(n, red, blue, active, first, d):
    # Only the number and colour of touched spares matter. Check
    # every touched subset up to the threshold, even with no active
    # probe budget subtracted. The sink is first on this control.
    base = [(0, first)] + [(x, x) for x in active if x != first]
    control = records(4*n, base)
    normalized(control, {first}, True)
    count = 0
    for cost in range(d+1):
        for seen in combinations(red + blue, cost):
            x, y = sorted(set(red) - set(seen))[:2]
            a, b, c = sorted(set(blue) - set(seen))[:3]
            r = records(4*n, base + [(x, y)])
            z = records(4*n, base + [(first, a), (b, c)])
            normalized(r, {first, x, y}, True)
            normalized(z, {a, b, c}, False)
            assert changed(control, r) == {x, y}
            assert changed(control, z) == {first, a, b, c}
            assert not (set(seen) & (changed(control, r) | changed(control, z)))
            count += 1
    return count


def exchanges(k):
    # Use actual first-bit colours. Fix the first step throughout.
    # Construct each two-completion object first, without a row swap.
    n = 1 << (k-2)
    d = n//4
    a = tuple(range(2*n, 3*n))
    red = tuple(range(3*n, 4*n))
    blue = tuple(range(1, 2*n))
    first = a[0]
    trials = spare_test(n, red, blue, a, first, d)

    def key(tab, t):
        # The missing row and the active successor list determine
        # the two whole proposals at every vertex on this family.
        return t, tuple(tab[0][v] for v in a)

    proper = special = 0
    options = {}
    for r, t in combinations(a, 2):
        domain = [x for x in a if x not in (r, t)]
        for u in a[1:]:
            images = [y for y in a if y not in (first, u)]
            for targets in permutations(images):
                common = [(0, first)] + list(zip(domain, targets))
                left = records(4*n, common + [(r, u)])  # missing t
                right = records(4*n, common + [(t, u)])  # missing r
                for tab, missing, choice in ((left, t, r), (right, r, t)):
                    h = key(tab, missing)
                    choices = options.setdefault(h, set())
                    assert choice not in choices
                    choices.add(choice)
                    if len(choices) == 1:
                        normalized(tab, {missing}, True)
                if u in (r, t):
                    # In this case u is a mandatory probe on one side.
                    near, loop, other = ((left, right, r) if u == t
                                         else (right, left, t))
                    assert near[1][u] == other and near[0][u] == u
                    assert loop[0][u] == loop[1][u] == u
                    assert changed(near, loop) == {r, t}
                    special += 1
                else:
                    joint = records(4*n, common)
                    normalized(joint, {r, t, u}, True)
                    assert changed(left, joint) == {r, u}
                    assert changed(right, joint) == {t, u}
                    proper += 1

    # Compute a cover capacity without constructing any tests. Allow
    # every probe set through d that includes the mandatory sink.
    total = max_capacity = 0
    for (t, values), choices in options.items():
        assert choices == set(a)-{t}
        f = dict(zip(a, values))
        assert f[t] == t and {f[x] for x in choices} == set(a)-{first}
        capacities = []
        for j in range(d):
            for extra in combinations([0]+sorted(choices), j):
                read = {t, *extra}
                hits = sum(x in read or f[x] in read for x in choices)
                assert hits <= 2*len(read)-1
                capacities.append(hits)
        total += max(capacities)
        max_capacity = max(max_capacity, max(capacities))
    assert 2*(proper+special) == len(options)*(n-1)
    assert total <= len(options)*(2*d-1) < proper+special
    print(f"k={k} controls={len(options)} proper={proper} special={special}",
          f"spare sets={trials} max hits={max_capacity} total capacity={total}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for k in (1, 2):
        weak_sources(k)
    for k in (4, 5):
        exchanges(k)
