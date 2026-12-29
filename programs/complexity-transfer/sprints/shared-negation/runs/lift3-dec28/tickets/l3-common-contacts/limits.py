"""Reuse the selector in low digits only and stress the block boundaries."""
from selector import Test, value


def code(t, flags, r):
    W = 1 << t.k
    n, y = divmod(r, W)
    a = y//8
    if not flags:
        z = t.low(a)
        decoded = value(z[2:])
    elif len(flags) == 1:
        j, b = flags[0] or (2, 0)
        z = t.middle(flags[0], a)
        assert z[j] == b
        decoded = value(z[2:j]+z[j+1:])
    else:
        z = t.high(int(None in flags), a)
        decoded = t.high_inverse[z]
    label = n*W+value(z)
    assert abs(label-r) <= W-1
    assert n*(W//8)+decoded == r//8
    return label, z


def test(k, top, lo):
    W = 1 << k
    blocks = []
    for h in range(4):
        first = max(lo, h*W)
        last = min(top, (h+1)*W-1)
        if first > last:
            d = u = 0
        else:
            d, u = (first % W)//8, (last % W)//8
        blocks.append(Test(k, d, u))
    ctrls = [s for s in blocks[0].ctrl if s[1]]+[None]
    # All singleton choices, both high variants and top.
    cases = [[], *[[s] for s in ctrls], ctrls[:2], ctrls]
    values = 0
    for live in cases:
        prior = -1
        for r in range(4*W):
            z, _ = code(blocks[r//W], live, r)
            assert prior <= z
            prior = z
            values += 1
    tests = 0
    for j in range(5, k):
        c = 1-(j-5) % 2
        choices = [[], [(j, 1)], [(j, 1), None if c else (2, 1)]]
        for r in range(top+1):
            t = blocks[r//W]
            low, mid, hi = [code(t, choice, r) for choice in choices]
            assert low[0] < mid[0] < hi[0] and mid[1][j] == 1
            if lo <= r:
                assert hi[1][j] == 1
            tests += 1
        assert code(blocks[top//W], ctrls, top)[1][j] == 1
    return values, tests


if __name__ == "__main__":
    tot = [0, 0]
    for k in range(7, 11):
        W = 1 << k
        span = 8*((1 << ((k-5)//2))-1)
        for delta in (-1, 0, 1, 7, 8, span-1, W//2, W-1):
            top = 2*W+delta
            tot = list(map(sum, zip(tot, test(k, top, top-span))))
    print("ordered labels, isolated digits", tot)
