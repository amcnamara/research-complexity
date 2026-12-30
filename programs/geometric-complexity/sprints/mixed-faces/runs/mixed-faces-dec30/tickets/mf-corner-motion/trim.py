"""Exact replay of trimming and a two-line projected sign experiment."""
from itertools import product


def trim():
    n = 4
    tests = nonzero = 0
    for entries in product(range(4), repeat=2*n):
        x, y = entries[:n], entries[n:]
        excess = max([0]+[sum(u >= b for u in x)-2*sum(v >= b for v in y)
                         for b in set(entries) if b > 0])
        tail = sorted(x, reverse=True)[excess:]
        assert sum(tail) <= 2*sum(y)
        nonzero += excess > 0
        tests += 1
    print(f"tail comparisons={tests} positive trims={nonzero}")


def moments():
    n = 7
    count = 0
    for states in product(range(3), repeat=n):
        # Both below, one above, or both above a fixed threshold.
        fixed = states.count(2)
        variable = states.count(1)
        # Moment (3/2)^(C-2W), common denominator 6^n.
        total = 0
        for swap in product(range(2), repeat=variable):
            up = sum(swap)
            c, w = fixed+up, fixed+variable-up
            power = c-2*w
            total += 3**(power+2*n)*2**(n-power)
        assert total <= 3**(2*n)*2**(n+variable)
        count += 1
    print(f"conditional swap moments={count}")


SIGNS = tuple(product((-1, 1), repeat=4))
WORDS = tuple(product((0, 1), repeat=3))
# Two prescribed lines of a 4 by 4 price. Prices have denominator 4.
# Free words and prescribed words have a leading zero omitted in storage.
SITES = ((0, 1), (1, 2))
CENTER = ((1, -1), (0, 2))
AMPLITUDE = ((3, 1), (2, 2))


def matrices(e):
    # Entries outside the selected positions depend on the whole sign pattern.
    h = [4*e[0]*e[2], sum(e), -e[1]*e[2]*e[3]]
    rows = []
    for a in range(2):
        row = h[:]
        for k, b in enumerate(SITES[a]):
            row[b] = CENTER[a][k]+AMPLITUDE[a][k]*e[2*a+k]
        rows.append(row)
    return rows


def experiment(simplex):
    data = {}
    for e in SIGNS:
        h = matrices(e)
        entries = [0]+h[0]+h[1]
        # Translate by a fixed corner of the unit cube or the zero-price
        # coordinate of the unit simplex. Both have moving minimizers.
        gap = -min(entries) if simplex else sum(v+abs(v) for v in entries)
        data[e] = h, gap
    assert len(set(g for h, g in data.values())) > 1
    checks = 0
    for a, sign in product(range(2), (-1, 1)):
        values = {}
        for z in WORDS:
            for e, (h, gap) in data.items():
                base = 16+sign*sum(t*b for t, b in zip(h[a], z))
                paid = sum(4+sign*v for v in [0]+[t*b for t, b in zip(h[a], z)])
                assert base == paid >= 0
                values[e, z] = paid+gap
        for z, y in product(WORDS, repeat=2):
            if any(z[b] != y[b] for b in range(3) if b not in SITES[a]):
                continue
            for k, b in enumerate(SITES[a]):
                coeff = [(values[e, z]-values[e, y])*e[2*a+k] for e in SIGNS]
                expected = 16*sign*AMPLITUDE[a][k]*(z[b]-y[b])
                assert sum(coeff) == expected
                for cutoff in set(g for h, g in data.values()):
                    bad = [g > cutoff for h, g in data.values()]
                    clipped = sum(x for x, drop in zip(coeff, bad) if not drop)
                    assert abs(clipped-expected) <= 16*sum(bad)
                    checks += 1
    print("simplex" if simplex else "cube", f"projection and clipping tests={checks}")


if __name__ == "__main__":
    trim()
    moments()
    experiment(False)
    experiment(True)
