"""Finite header, sharing, interval and count controls. No hardness claims."""
from itertools import product, combinations


def label(data, switches, tail):
    base = all(switches)
    lower = tail if all(x == 3 for x in data) else 0
    return base*(n//2)+lower


def roles():
    # Toy logical blocks. A data pair succeeds iff nonempty.
    # The dedicated last bit is zero only for the extra easy negative.
    points = set()
    total = 0
    for data in product(range(4), repeat=m):
        for special in [0, 1]:
            if data.count(0)+(1-special) > 1:
                continue
            yes = 0 not in data and special
            for switches in product(range(2), repeat=m):
                for tail in range(n//2):
                    a = label(data, switches, tail)
                    z = all(x == 3 for x in data)
                    points.add((int(yes), a, z, special))
                    total += 1
    assert {(y, a) for y, a, *_ in points} == set(product(range(2), range(n)))
    for i, l in combinations(range(n), 2):
        if (i, l) == (0, n//2):
            continue
        for y, a, z, special in points:
            flag = special and (l != n//2 or z)
            if y and a == i:
                assert flag
            if not y and a == l:
                assert not flag
    cases = 0
    for i in range(m):
        for row in (1, 2):
            data, switches = [3]*m, [1]*m
            data[i] = row
            switches[i] = 0
            assert label(data, switches, n//2-1) == 0
            data[i], switches[i] = 0, 1
            assert label(data, switches, n//2-1) == n//2
            cases += 1
    return total, len(points), cases


def counts():
    checks = forced = 0
    for size in range(1, 161):
        for fine in range(1, 5):
            coarse = n*fine
            if size < coarse:
                continue  # the coarse selector must have at least two ranks
            k = (size//coarse).bit_length()
            assert (size//fine).bit_length() == k+j
            for wt, a, f in product(range(size+1), range(n), range(2)):
                r = wt//coarse
                value = wt + coarse*(f+a.bit_count())
                assert (value >= coarse*(r+1+a.bit_count())) == f
                assert (wt+fine*f >= fine*(1+wt//fine)) == f
                checks += 1
            for changes in product((None, 0, 1), repeat=j):
                if all(c is None for c in changes):
                    continue
                true_bit = int(0 not in changes)
                f = 1-true_bit
                a = true_bit*(n-1)
                complements = [1-true_bit if c is None else c for c in changes]
                live = [l for l in range(n)
                        if all((true_bit if (l >> i & 1) else complements[i])
                               for i in range(j))]
                for wt in (0, size//2, size):
                    value = wt+coarse*(f+a.bit_count())
                    answer = any(value >= coarse*(wt//coarse+1+l.bit_count()) for l in live)
                    assert answer != f
                    forced += 1
    return checks, forced


def interval_checks():
    # Exhaust every ordered-pair family on five labels; check covering,
    # maximum disjoint packing and the width-W subdivision.
    universe = [(a, b) for b in range(1, 5) for a in range(b)]
    total = 0
    for pattern in range(1 << len(universe)):
        for width in range(1, 6):
            hard = [(a, b) for i, (a, b) in enumerate(universe)
                    if pattern >> i & 1 and b-a < width]
            cuts = []
            for a, b in hard:
                if not cuts or a >= cuts[-1]:
                    cuts.append(b)
            optimum = max(sum(mask >> i & 1 for i in range(len(hard)))
                          for mask in range(1 << len(hard))
                          if all(b <= x or y <= a
                                 for (a, b), (x, y) in combinations(
                                     [v for i, v in enumerate(hard) if mask >> i & 1], 2)))
            assert optimum == len(cuts)
            boundaries = sorted(set([0, 5]+cuts+list(range(width, 5, width))))
            for l, r in zip(boundaries, boundaries[1:]):
                assert r-l <= width and not any(l <= a < b < r for a, b in hard)
            total += 1
    return total


if __name__ == "__main__":
    m = 3
    for j in range(1, 6):
        n = 1 << j
        print(j, roles(), counts())
    print("intervals", interval_checks())
