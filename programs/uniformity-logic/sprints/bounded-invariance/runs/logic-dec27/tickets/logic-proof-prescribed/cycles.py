"""Several cycles of X and Y bits, without allocating the entire graph."""


def cycle(a, c):
    r = 2*c+1
    m = r*a
    axes = [[h*r + i for i in range(start, start+c) for h in range(a)]
            for start in (0, c)]
    xv, yv = axes
    zv = list(range(2*c, m, r))
    assert sorted(xv+yv+zv) == list(range(m))
    # Use indices in the actual selector order for the lower-bit test.
    for sites, start in zip(axes, (0, c)):
        for j, z in enumerate(sites):
            smaller = [h for h in range(m) if start <= h % r < start+c
                       and (h % r < z % r or (h % r == z % r and h < z))]
            assert set(smaller) == set(sites[:j])
        for u in range((1 << (a*c))-1):
            selected = {z for j, z in enumerate(sites) if u >> j & 1}
            flips = {z for j, z in enumerate(sites) if set(sites[:j]) <= selected}
            assert sum(1 << j for j, z in enumerate(sites)
                       if z in (selected ^ flips)) == u+1
    for j in range(m+1):
        assert max(2**j, 2**(m-j)) >= 2**a
    slots = set(range(0, m, r))
    # Explicitly enumerate the projected charge prefixes on earlier X0 bits.
    # At the short levels also filter every full prefix via the graph rule.
    bills = []
    for j, z in enumerate(sorted(slots)):
        targets = {sum((w >> i & 1) << (r*i) for i in range(j))
                   for w in range(2**j)}
        assert len(targets) == 2**j
        if z < 17:
            excluded = sum(1 << h for h in range(z+1) if h == z or h % r)
            assert {w for w in range(1 << (z+1)) if w & excluded == 0} == targets
        bills.append(len(targets))
    for v in range(2**a):
        chosen = {j*r for j in range(a) if v >> j & 1}
        forced = chosen | {1}
        assert sum(1 << j for j, h in enumerate(xv) if h in forced) == 2**a+v
        assert sum(bills[j] for j in range(a) if j*r in chosen) == v
    for d in (9, 13, 33):
        cp, cm = 2**(d-2), 2**(d-3)
        fixed = 2*(cp+cm)-1
        forward = sum(cp*2**j-3 for j in range(1, m+1))
        reverse = sum(cm*2**j for j in range(m, 0, -1))
        base = fixed + 3*m + forward + reverse
        assert base == 3*2**(d+m-2)-1
        assert base.bit_length() == (base+2**a-1).bit_length() == d+m
    return 2**a, 2*((1 << (a*c))-1), m+1


if __name__ == "__main__":
    tests = [cycle(a, c) for c in (3, 4) for a in range(1, 5)]
    print("choices, axis increments, gap positions", tuple(map(sum, zip(*tests))))
