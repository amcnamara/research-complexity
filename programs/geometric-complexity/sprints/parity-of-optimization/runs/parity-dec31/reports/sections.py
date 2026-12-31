"""Finite geometric controls for sections.md, using prescribed wall signs."""
from itertools import combinations, product


def charts(bits):
    if not bits:
        yield None, ()
    elif len(bits) % 2:
        for a in bits:
            for _, tail in charts(tuple(i for i in bits if i != a)):
                yield a, tail
    else:
        a = bits[0]
        for b in bits[1:]:
            for _, tail in charts(tuple(i for i in bits[1:] if i != b)):
                yield None, ((a, b),) + tail


def signs(m):
    # Pair prices 1 ± 1/2, in doubled units. The same strict signs hold
    # along the segment to the all-ones limit, excluding the endpoint.
    E = list(combinations(range(2*m), 2))
    b = m*(m-1)//2-1
    L = 2*b+2*len(E)+1
    assert m*(2*m-1)-2*b-2 == m*m
    chart_count = patch_count = 0
    for (off, left), (_, right) in product(charts(range(m)), charts(range(m, 2*m))):
        y0 = {e: -2 if e in left+right else 0 for e in E}
        u = [m*(-1 if j == off else 1)+b*y0[j, m] for j in range(m)]
        assert max(u) == m and all(max(u)+y0[e] <= m for e in E)
        for keep in product(*(left+right)):
            chart_count += 1
            p = set(keep)
            z = next(i for i in keep if i >= m)
            singular = [2 if i == z else -2*L if i in p else 0 for i in range(2*m)]
            varying = [e for e in E if set(e) <= p]
            # Removing any extra selected position, or comparing with
            # the empty word, certifies the claimed strict winner.
            assert singular[z] == 2 and -2*L+3*(len(p)-1) < 0
            assert all(y0[e] == 0 for e in varying)
            codes = set()
            for values in product((1, 3), repeat=len(varying)):
                f = dict(zip(varying, values))
                arm = [m*singular[j]+b*f.get((j, m), 0)
                       for j in range(m) if u[j] == m]
                assert max(arm) == 0
                code = 0
                for e in reversed(E):
                    # An excluded arm never returns after restriction.
                    other = max(arm)+f.get(e, 0)
                    assert y0[e] < 0 or other != 2
                    code = 2*code + int(y0[e] < 0 or other < 2)
                assert code not in codes
                codes.add(code)
            assert len(codes) == 2**len(varying)
            patch_count += len(codes)
    print(m, chart_count, patch_count)
    return chart_count, patch_count


def sections():
    # Upper edges through (0,0), (2,4), (5,1), (6,-2).
    f = (0, 2, 4, 3, 2, 1, -2)
    for t in range(-4, 5):
        exposed = [t*k+v for k, v in enumerate(f)]
        for k in range(len(f)-1):
            assert (f[k]-f[k+1] == t) == (
                exposed[k] == exposed[k+1] == max(exposed))
    # A half-integral kink invalidates the inference for real heights.
    left, middle, right = (0, 0), (1, 2), (2, 0)  # doubled coordinates
    assert left[1] == right[1] < middle[1] and 2*middle[0] == left[0]+right[0]


def tags():
    count = 0
    for s in range(1, 9):
        e = 6
        A, R = 2**(2*s+1), 2**(2*s+e+1)
        W = s*2**s+e
        assert s*2**s < A and W < R
        left = sorted(R*c*(1+A*q) for c in range(1, s*2**s+1)
                      for q in range(2**e))
        assert all(x+W < y for x, y in zip(left, left[1:]))
        count += len(left)
    print('tag intervals', count)


if __name__ == '__main__':
    sections()
    tags()
    trials = [signs(m) for m in range(2, 6)]
    print('charts and patches', tuple(map(sum, zip(*trials))))
