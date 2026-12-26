"""Integer checks of the weighted split lemma. No external packages."""
from itertools import product


def split():
    checked = reversed_bad = 0
    for p, q, r, s, u in product(range(-2, 3), repeat=5):
        left = p + u <= r
        right = q + u <= s
        if left and right:
            assert min(p, q)+u <= min(r, s)
            assert max(p, q)+u <= max(r, s)
        if left or right:
            assert min(p, q)+u <= max(r, s)
            reversed_bad += max(p, q)+u > min(r, s)
        for a in range(-3, 4):
            assert (min(p, q) >= a) == (p >= a and q >= a)
            assert (max(p, q) >= a) == (p >= a or q >= a)
        checked += 1
    assert reversed_bad
    print("increment and cut cases, wrong pivot rule", checked, reversed_bad)


def offsets():
    # Counts at three links on two possible words per position.
    # One vote per link in units of 4/12, rewards in units of 1/12.
    m, scale = 4, 12
    zero = (0, 0)
    cases = negative_end = 0
    for mid in product(tuple(product((0, 4), repeat=2)), repeat=m-1):
        h = (zero,) + mid + (zero,)
        for vals in product((0, 1), repeat=2*m):
            def net(i, x):
                return h[i+1][x]-h[i][x]-vals[2*i+x]
            a = [min(net(i, x) for x in range(2)) for i in range(m)]
            assert sum(map(abs, a)) <= 3*scale
            smallest = min(sum(net(i, x) for i, x in enumerate(row))
                           for row in product((0, 1), repeat=m))
            assert smallest == sum(a)
            v = [tuple(t-sum(a[:i]) for t in row) for i, row in enumerate(h)]
            assert all(-3*scale <= z <= 4*scale for row in v for z in row)
            assert v[0] == zero and v[-1] == (-smallest,)*2
            for i in range(m):
                for x in range(2):
                    assert v[i][x]+vals[2*i+x] <= v[i+1][x]
            negative_end += v[-1][0] < 0
            cases += 1
    # On the same two words at all positions an identical point mass
    # is a zero-drop list, so a negative endpoint is impossible here.
    assert negative_end == 0
    print("vote and reward tables", cases)


def layer_cake():
    # Three words carrying integer potentials between -3 and 4.
    hist = [r for r in product(range(5), repeat=3) if sum(r) == 4]
    count = 0
    for val in product(range(-3, 5), repeat=3):
        for p, q in product(hist, repeat=2):
            delta = [x-y for x, y in zip(p, q)]
            diffs = [sum(d for d, z in zip(delta, val) if z >= a)
                     for a in range(-2, 5)]
            mean = sum(d*z for d, z in zip(delta, val))
            assert mean == sum(diffs) and mean <= 7*max([0]+diffs)
            count += 1
    print("integrated drops", count)


if __name__ == "__main__":
    split()
    offsets()
    layer_cake()
