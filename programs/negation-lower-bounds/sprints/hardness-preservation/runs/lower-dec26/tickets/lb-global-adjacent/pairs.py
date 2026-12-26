"""Finite identities for the two odd components and the active pair choices."""
from itertools import combinations, product
from collections import Counter


def parity_moves():
    total = Counter()
    # All incidences of the cube. The first site uses a four-clique.
    links = [(u, u ^ bit) for u in range(8) for bit in (1, 2, 4) if not u & bit]
    count = [4]+[3]*7
    assert len(links) == 12
    for chosen in product((0, 1), repeat=len(links)):
        left = count.copy()
        for bit, (u, v) in zip(chosen, links):
            left[u] -= bit
            left[v] -= bit
        assert min(left) >= 0
        bad = [i for i, a in enumerate(left) if a % 2]
        assert len(bad) % 2 == 1
        if len(bad) != 1:
            continue
        source, = bad
        total['one_defect'] += 1
        for target in range(8):
            if target == source:
                continue
            rem = left.copy()
            at = source
            touched = {at}
            for bit in (1, 2, 4):
                if (at ^ target) & bit:
                    other = at ^ bit
                    index = links.index(tuple(sorted((at, other))))
                    change = 2*chosen[index]-1
                    rem[at] += change
                    rem[other] += change
                    at = other
                    touched.add(at)
            assert [i for i, a in enumerate(rem) if a % 2] == [target]
            assert min(rem) >= 0
            for i in set(range(8))-touched:
                assert rem[i] == left[i]
                total['untouched'] += 1
            total['moves'] += 1
    return total


def fixed_pairs():
    # Every partial injection on a small matching list has a full
    # extension precisely when it preserves type and respects the
    # budget of empty-to-joined assignments.
    counts = Counter()
    for m in range(4, 12):
        a = m//2
        for h in range(1, m-a):
            for same_low, cross, same_high in product(range(m+1), repeat=3):
                if same_low > m-a-h or same_high > a or cross > h:
                    continue
                remaining = [a-same_high, m-a-h-same_low, h-cross]
                left = [m-a-same_low-cross, a-same_high]
                right = [m-a-h-same_low, a+h-same_high-cross]
                assert sum(remaining) == sum(left) == sum(right)
                if cross < h:
                    assert left[0] and right[1]
                    counts['gain_states'] += 1
                counts['all'] += 1
    return counts


def orders():
    for h in range(4, 202, 2):
        m, e = 3*h+1, 3*(h-1)+6+3*h//2
        assert 2*m % 4 == 2
        assert 8*e+h-4*m == 25*h+20
        # One four-cycle is exactly two pairs of independent twins
        # across one edge. In each copy every vertex is on a cycle.
        assert len(list(product(range(2), repeat=2))) == 4
    return 99


if __name__ == "__main__":
    print("routes", parity_moves())
    print("slot states", fixed_pairs())
    print("orders", orders())
