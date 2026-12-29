"""Finite sanity checks for trusted observations and use of physical names."""
from itertools import product
import subprocess
from patterns import BASE, PREV, ROOT, SITES, field, radius, tables, vertices

for path in (PREV / 'pairs.py', PREV / 'rim.py'):
    assert path.read_bytes() == subprocess.check_output(
        ['git', 'show', BASE + ':' + str(path.relative_to(ROOT))], cwd=ROOT)
from pairs import Family, groups  # noqa: E402


def shells():
    count = traces = 0
    for center, (tail, head) in SITES.items():
        yes, diff = tables(center)
        for near, site in product((False, True), (tail, head)):
            direct = set(vertices(site))
            for t in range(1, 22):
                def visible(ps):
                    return [p for p in ps if p not in direct and radius(p, site, near) == t]

                seen = visible(yes)
                if not seen:
                    continue
                mark, other = seen[0], visible(diff)[0]
                assert mark[1] % 128 != 0  # no base vertex can impersonate it
                for mode in range(4):
                    data = field(center, mode)
                    # Try every possible nonzero point as the witness.
                    for u, v in data:
                        dx, dy = u - mark[0], v - mark[1]
                        if dx % 128 == dy % 128 == 0:
                            assert dx == dy == 0
                    # Compare the two observations for the aligned proposal.
                    same = all(data.get(p, 0) == field(center, 1).get(p, 0)
                               for p in (mark, other))
                    actual = mode == 1 or (mode == 3 and site == head)
                    test = (site == head) if mode == 3 else same
                    assert test == actual
                    count += 1
            # All intervals through a point beyond the entire footprint.
            for R in range(23):
                for r in range(R+1):
                    obs = [p for p in product(range(-23, 57), repeat=2)
                           if p not in direct and r < radius(p, site, near) <= R]
                    views = [tuple(field(center, k).get(p, 0) for p in obs) for k in range(3)]
                    if views[0] != views[1]:
                        assert views[1] != views[2]
                    traces += 1
    print('single-shell tests', count, 'regular annuli', traces)


def mask(x, y, k, size):
    block = (1 << k) - 1
    return sum(int(((x ^ y) >> start) & block != 0) << j
               for j, start in enumerate(range(0, size, k)))


def array_tests():
    f = Family(4)
    b = 2
    left, right, one_way = [], [], []
    for x in range(f.N):
        tests = list(groups(f, b, x))
        forward = all(u or v for l, r in tests for u in l for v in r)
        backward = all(u and v for l, r in tests for u in l for v in r)
        one_way.append(forward and not backward)
        left.append(sum(int(all(l)) << i for i, (l, _) in enumerate(tests)))
        right.append(sum(int(all(r)) << i for i, (_, r) in enumerate(tests)))
    full = (1 << (f.n//b)) - 1

    # The two read orders, one copy per shore, really are permutations.
    for side in (0, 1):
        order = [e for i in f.rows for e in ([(i, i)] + f.shifts + f.chords) if e[side] == i]
        assert len(order) == f.M and set(order) == set(f.edges)

    # Check the marker fields of (2) and literal copies on equal and unequal arrays.
    accepted = 0
    for x, y in product(range(f.N), repeat=2):
        z = mask(x, y, 3, f.M)
        test = ((left[x] | right[y]) == full and (left[x] & right[y]) != full)
        truth = x == y and one_way[x]
        assert (test and z == 0) == truth
        copy = ((x << 16) + 4096 + 15 - 18) >> 16
        assert (x == y and (left[x] | right[copy]) == full and
                (left[x] & right[copy]) != full) == truth
        accepted += truth
    # If this were an unverified helper, a false bit would hide the mismatch.
    assert mask(0, 1, 3, f.M) == 1 and left[0] == full and right[1] != full
    for old, x, y in product(range(16), range(16), range(16)):
        flip = mask(x, y, 1, 4)
        assert (old ^ flip) ^ flip == old
    print('matched and mismatched arrays', f.N**2, 'accepted', accepted)

    # No carry into the raw array in either direction. Simulate erasure
    # of absolute copies and restoration after replacing data bits.
    p, flags = 9, 5
    step = 16 << (p+flags)
    for center in (False, True):
        for sx, sy, _ in SITES[center]:
            for s, v, delta in product((sx, sy), range(f.N), range(-18, 19)):
                whole = step*v + (16 << (p-1)) + s + delta
                assert whole // step == v
                erased = whole ^ (step*v)
                assert erased == (16 << (p-1)) + s + delta
                other = f.N - 1 - v
                assert (erased ^ (step*other)) == whole + (other-v)*step
    print('true site-coordinate translations', 4*2*f.N*37)


if __name__ == '__main__':
    shells()
    array_tests()
