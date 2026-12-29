"""Check the optional smaller crossing offset and compact eligibility rows."""
from collections import Counter
from itertools import product
from lanes import diagram
from partition import bit, blocks, cases, mask, run


def select(m, names):
    wanted = min(2, m-1)
    order = list(dict.fromkeys(j for j in (*names, 1, 2) if 0 < j < m))
    return sum(1 << j for j in order[:wanted])


def row(base, group, selected, k):
    fixed = bool(base & selected)
    # Only the selected k local digits are compared with the two names.
    local = [bit(selected, j) for j in range(group.bit_length()) if bit(group, j)]
    assert len(local) == k
    return [fixed or any(a and bit(i, j) for j, a in enumerate(local))
            for i in range(1 << k)]


def masks():
    count = 0
    for m, r, k in [(1, 0, 0), (2, 0, 1), (4, 1, 1), (7, 1, 2), (10, 1, 3)]:
        for names in product(range(m), repeat=2):
            selected = select(m, names)
            assert selected.bit_count() == min(2, m-1)
            assert all(j == 0 or bit(selected, j) for j in names)
            for base, words in blocks([None]*m, None, r, k).items():
                z = row(base, mask(base, r, k), selected, k)
                assert z == [bool(x & selected) for x in words]
                # The end row wraps, and the old last cell controls reverse.
                for want in z[:]:
                    assert z[0] == want
                    z = z[1:] + z[:1]
                    assert z[-1] == want
                    count += 1
    return count


if __name__ == '__main__':
    print('eligibility tests', masks())
    stats = Counter()
    for s, p, r, k in [([(0, 0, 15)], [(0, 0, 0)], 0, 0), *cases()]:
        if len(s) > 8:
            continue
        selected = select(len(s), p[0][:2])
        assert all(bit(run(p, x), 0) == 0 for x in range(0, 1 << len(s), 2)
                   if not (x & selected))
        diagram(s, p, r, k, stats, selected)
    print('smaller offset', dict(stats))
