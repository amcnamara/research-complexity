"""Exact finite checks on the tractable images in result.md, no external packages."""
from itertools import combinations, product
from math import comb


def subsets(xs):
    return (frozenset(a) for k in range(len(xs)+1) for a in combinations(xs, k))


def prefix_score(word, orders):
    payload = next(iter(orders.values()))
    s = len(word.intersection(payload))
    sel = word.intersection(orders)
    penalty = len(payload)**2+1
    return (s*s - sum(2*i+1 for a in sel for i, x in enumerate(orders[a]) if x in word)
            + penalty*(1-(len(sel)-1)**2))


def direct():
    # Four selector slots. The two extra payload labels balance the splits.
    pool, labels = tuple(range(4)), tuple("abcd")
    extra = tuple("uvst")
    conflict = [a | b for a in subsets(labels) if len(a) <= 1
                for b in subsets(pool+extra)]
    cuts = walls = 0
    normals = set()
    for a in map(frozenset, combinations(pool, 2)):
        payload = tuple(a) + extra
        selectors = labels + tuple(set(pool)-a)
        hits = dict(a=a, b=set("u"), c=a | {"v"}, d=set("uv"))
        orders = {j: sorted(payload, key=lambda i: i not in hits.get(j, ()))
                  for j in selectors}
        exposed = [x for x in conflict if prefix_score(x, orders) == len(payload)**2+1]
        assert len(exposed) == len(selectors)*(len(payload)+1)
        # Distinct prescribed payloads, one surviving completion per branch.
        chosen = {j: frozenset({j} | v) for j, v in hits.items()}
        assert all(x in exposed for x in chosen.values())

        def pinned(x):
            return (not x.intersection("st")
                    and not (x.intersection("bd") and x.intersection(pool))
                    and not (x.intersection("ac") and "u" in x)
                    and not (x.intersection("ab") and "v" in x))

        def proj(x):
            scale = 2*("a" in x)+("c" in x)
            return tuple(scale*(i in x) for i in pool) + (
                (2*("b" in x)+("d" in x))*("u" in x),
                (("c" in x)+("d" in x))*("v" in x))

        groups = [(x, proj(x), x in exposed, pinned(x)) for x in conflict]
        w = tuple(4 if i in a else -4 for i in pool)
        for z, y in product(range(6, 11), repeat=2):
            price = w + (z, y)
            values = [(sum(u*v for u, v in zip(p, price)), x, p, pre, pin)
                      for x, p, pre, pin in groups]
            g = max(8, z)
            top = g+max(g, y)
            assert top == 2*g+max(0, y-g) == max(row[0] for row in values)
            expected = {chosen[j] for j, val in zip(labels, (16, 2*z, 8+y, z+y))
                        if val == top}
            images = {proj(x) for x in expected}
            for use_prefix, use_pin in product((False, True), repeat=2):
                win = {x: p for val, x, p, pre, pin in values if val == top
                       and (pre or not use_prefix) and (pin or not use_pin)}
                assert set(win.values()) == images
                if use_pin:
                    assert set(win) == expected
            if (z, y) in [(8, 9), (7, 8)]:
                assert len(expected) == len(images) == 2
                lo, hi = sorted(images)
                normals.add(tuple(b-a for a, b in zip(lo, hi)))
                walls += 1
            cuts += 1
    assert walls == len(normals) == 12
    return cuts, walls


def counts(k):
    # c_j in the text, followed by the unique slack forced at every suffix.
    for c in product(*(range(k-j+2) for j in range(1, k+1))):
        slack = [k-j-sum(c[j:]) for j in range(k)]
        if min(slack) >= 0:
            assert all(s < (1 << k.bit_length()) for s in slack)
            yield (k+1-sum(c),) + c


def running(v):
    m = v[0]
    out = m
    for y in v[1:]:
        m = max(m, y)
        out += m
    return out


def chain():
    # Count full maximizing count-vectors, including ties, by independent
    # choices of winners in each prefix. Compare to the suffix constraints.
    checks = 0
    for k in range(1, 6):
        rows = set(counts(k))
        choices = list(product(*(range(j+1) for j in range(k+1))))
        generated = {tuple(x.count(i) for i in range(k+1)) for x in choices}
        assert generated == rows
        for v in product((-1, 0, 1), repeat=k+1):
            top = running(v)
            winning = {tuple(x.count(i) for i in range(k+1)) for x in choices
                       if all(v[i] == max(v[:j+1]) for j, i in enumerate(x))}
            assert max(sum(a*b for a, b in zip(row, v)) for row in rows) == top
            assert winning == {row for row in rows if sum(a*b for a, b in zip(row, v)) == top}
            checks += 1
    return checks


def two_levels():
    # The all-zero base vertex is available. Normalize any nonconstant
    # two-level reading to values 0 and 1, with origin at 0. Axis vertices
    # determine the entire reading. Scale by lcm(5,4,3,2,1)=60.
    r, k = 4, 4
    base = [bits+(0,) for bits in product((0, 1), repeat=r)] + [(0,)*r+(1,)]
    gradients = set()
    for record in product((0, 1), repeat=k):
        winners = [0]
        for i, on in enumerate(record, start=1):
            winners.append(i if on else winners[-1])
        for p in base:
            gradients.add(tuple(winners.count(0)*x for x in p)
                          + tuple(winners.count(j) for j in range(1, k+1)))
    lengths = [k+1]*(r+1)+list(range(k, 0, -1))
    good = []
    for levels in product((0, 1), repeat=r+k+1):
        v = tuple(60*a//b for a, b in zip(levels, lengths))
        if {sum(a*b for a, b in zip(p, v)) for p in gradients} == {0, 60}:
            good.append(v)
    assert good == [(0,)*(r+k)+(60,)]
    for i in range(r):
        assert sum(i in a for a in combinations(range(r), r//2)) == comb(r, r//2)//2
    return len(gradients), len(good)


if __name__ == "__main__":
    print("direct (prices across splits, different walls)", direct())
    print("running maxima (price tuples)", chain())
    print("two levels (gradients, normalized readings)", two_levels())
