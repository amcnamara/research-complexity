"""Integer checks for the estimates in weight.md."""
from itertools import combinations, product
from math import comb


def columns():
    # Given the sizes of the missing rows, all the row choices are free.
    l, s = 5, 3
    hist = {}
    for rows in product(range(1 << l), repeat=s):
        sizes = tuple(row.bit_count() for row in rows)
        if max(sizes) > s:
            continue
        counter = hist.setdefault(sizes, [0]*4)
        for z in range(4):
            # Require every vertex of a fixed z-set in the first two rows.
            demanded = (1 << z)-1
            counter[z] += all(row & demanded == demanded for row in rows[:2])
    trials = 0
    for sizes, events in hist.items():
        assert events[0] == comb(l, sizes[0])*comb(l, sizes[1])*comb(l, sizes[2])
        for z, count in enumerate(events):
            assert count*l**(2*z) <= s**(2*z)*events[0]
            trials += 1
    return trials


def extensions():
    checks = 0
    for l in (24, 40, 56, 80):
        for s in range(2, 6):
            total = comb(2*l, 2)-comb(l+s, 2)
            # g=1; low vertices must have at most l-3 additional links.
            for j in range(s*s+1):
                danger = sum(comb(2*l-1, a)*comb(total-(2*l-1), j-a)
                             for a in range(l-2, j+1))
                assert 2*danger*(l-s) <= comb(total, j)
                checks += 1
            # Keep the internal missing graph and all but one size fixed.
            for deg, fixed in product(range(s), range(s*s-s+1)):
                top = s-deg
                last = fixed+top
                if last < s:
                    continue
                for a in range(top):
                    if fixed+a < s:
                        continue
                    num = comb(l, a)*comb(total, fixed+a-s)
                    denom = comb(l, top)*comb(total, last-s)
                    delta = top-a
                    assert num*(l-s)**delta <= denom*s**delta
                    checks += 1
    return checks


def descriptions():
    rows = 0
    for s in range(1, 6):
        vertices = range(s)
        edges = list(combinations(vertices, 2))
        for mask in range(1 << len(edges)):
            hidden = [e for i, e in enumerate(edges) if mask >> i & 1]
            d = [sum(i in e for e in hidden) for i in vertices]
            assert sum(d) == 2*mask.bit_count()
            for a in (0, 1, 2):
                row = [max(0, s-x-a) for x in d]
                total = len(hidden)+sum(row)
                assert total <= s*s
                rows += 1
    return rows


if __name__ == "__main__":
    print("row choices, completions, degrees", columns(), extensions(), descriptions())
