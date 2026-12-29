"""Two overlapping signed parts, raw corrections and paid control thresholds."""

from itertools import product


def added(x, mask, w):
    a = mask & ~x
    b = a
    while True:
        if b.bit_count() < w:
            yield b
        if not b:
            break
        b = (b-1) & a


def test():
    # The first signed pair controls part A. B takes A positively, a new
    # signed pair with one overlap, and opposite controls at both gates.
    words = range(8)
    masks = [3, 6]
    gate = [(u, v) for u in range(16) for v in range(16) if u | v == v]
    controls = [(z.bit_count() >= 2, (z & 5) == 5) for z in words]
    total = bad_cover = middle = 0
    for w, t1, (t20, t21) in product(range(1, 5), range(16), gate):
        sums = [0] * 8
        for k in range(1, 4 + 3*w):
            outputs = []
            for x in words:
                h = controls[x]
                raw = x.bit_count()
                r = raw + w*sum(h)
                signs = [raw + w*(1 + h[1-j]) >= k for j in (0, 1)]
                valid = r < k <= r + w
                if valid:
                    assert signs == [not y for y in h]

                def a(u):
                    return bool(t1 >> (u & 3) & 1) and (signs[0] or bool(x & 4))

                def b(u, inc):
                    return bool((t21 if inc else t20) >> (u >> 1) & 1) or signs[1]

                def local(mask, pred):
                    base = (x & mask).bit_count()
                    ranks = [(x & mask).bit_count()+e.bit_count()
                             for e in added(x, mask, w) if not pred(x | e)]
                    score = min([base+w]+ranks)
                    return score + (x & ~mask).bit_count() + w*sum(h) >= k

                first = local(masks[0], a)
                answer = k <= r or (valid and local(masks[1], lambda u: b(u, first)))
                outputs.append(answer)
                sums[x] += answer
                if valid:
                    low = all(a(x | e) for e in added(x, masks[0], w))
                    lower = all(b(x | e, low) for e in added(x, masks[1], w))
                    usual = b(x, a(x))
                    assert lower <= answer <= usual
                    bad_cover += int(lower < usual)
                    middle += 1
                total += 1
            for x in words:
                assert all(outputs[x] <= outputs[x | e] for e in (1, 2, 4))
        for x, y in enumerate(sums):
            r = x.bit_count() + w * sum(controls[x])
            assert r <= y <= r + w
    print(total, "cut inputs,", middle, "inside,", bad_cover, "strict intervals")
    assert bad_cover > 0


def prices():
    # Adverse raw mean, threshold phases, and empirical score classification.
    checks = 0
    for n in range(1, 18):
        for b in range(1, n + 2):
            for x, y in product(range(n + 1), repeat=2):
                t = int(x > y)
                costs = [sum(t+int(y >= h)-int(x >= h) for h in range(j, n+1, b))
                         for j in range(1, b+1)]
                assert sum(costs) == n*t+y-x and b*min(costs) <= sum(costs)
                for u in range(max(0, x-b+1), x+1):
                    V = 2*b
                    # Multiply all scores by four, allow both deviations.
                    cmp = 4*u+2*(b+V)
                    assert 4*(x+V)-(V-b) >= cmp > 4*x+(V-b)
                    checks += 1
    print(checks, "phase and sampled comparison checks")


if __name__ == "__main__":
    test()
    prices()
