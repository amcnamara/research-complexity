"""Finite checks of identities, interval incidences and resource inequalities only."""

from itertools import product


def gray_rows():
    tests = 0
    for count in range(1, 10):
        for z in product(range(2), repeat=count):
            delta = tuple(x ^ (z[i-1] if i else 0) for i, x in enumerate(z))
            for row in range(2*count+1):
                gray = (row % 2) ^ ((row // 2) % 2)
                pieces = sum(x * (gray ^ (i % 2)) for i, x in enumerate(delta)
                             if 2*i+1 <= row)
                assert pieces % 2 == sum(z[:(row+1)//2]) % 2
                tests += 1
    return tests


def geometry():
    checks = 0
    for d in range(2, 14):
        rows = 1 << d
        spans = [[] for _ in range(rows)]
        starts = set()
        for h in range(d):
            step = 1 << h
            for k in range(rows//(2*step)-1):
                j = (2*k+1)*step
                start, end = j-1, j+2*step
                assert start not in starts
                starts.add(start)
                for i in range(start, end+1):
                    spans[i].append((h, k, start))
            for live in spans:
                assert len(live) <= h+3
                assert len({(level, k % 2) for level, k, _ in live}) == len(live)
                checks += 1
        assert len(starts) == rows-d-1
        for w in range(1, d+1):
            for low in range(0, d, w):
                length = 1 << (low+w+1)
                counts = {}
                for i, live in enumerate(spans):
                    band = [j for h, _, j in live if low <= h < low+w]
                    assert len(band) <= w+2
                    if i not in band:
                        continue
                    group = i // length
                    counts[group] = counts.get(group, 0) + 1
                    assert all(group-1 <= j//length <= group for j in band)
                    checks += 1
                assert max(counts.values(), default=0) <= 1 << (w+1)
    return checks


def common_parent():
    # Two arbitrary partitions of nine accepted parents into two labels.
    # Check the simultaneous fiber estimate at every admissible threshold.
    maps = list(product(range(2), repeat=9))
    checks = 0
    for first, second in product(maps, repeat=2):
        for t in range(1, 5):
            small = sum(first.count(x) < t or second.count(y) < t
                        for x, y in zip(first, second))
            assert small <= 4*(t-1)
            if 4*t < 9:
                assert small < 9
            checks += 1
    return checks


def thresholds():
    checks = 0
    for p in range(8, 14):
        n = 1 << p
        N = 1 << n
        d = n-p
        low, high = (1 << 21)*n**3, N//(64*n)
        for f in range(low.bit_length()-1, high.bit_length()):
            for S in {max(1 << f, low), min((1 << (f+1))-1, high)}:
                assert low <= S <= high
                assert S.bit_length() == f+1
                H = (2*f+6)*S+f+2
                assert H+1 <= 3*n*S and 2*S*f <= H <= 3*S*f
                g = f//2
                size = (n+g-1)//g
                free = S*f//(144*n)
                assert (7*size*g*(1 << g)+2*n*n+5*n
                        + 12*size*(1+n+free) <= S)
                assert 2*n*(H//n+2) <= N
                log_floor = (N//H).bit_length()-1
                a = max(5, log_floor//4)
                e = a*(d-a)-3*n-3
                assert e >= n and 6*e >= a*n and 4*a <= n
                r = H//e+1
                assert r*(1 << a) <= N//n and r*n*a <= 7*H
                assert log_floor+1 <= 8*a and r*4 < N*8 and r*e > H
                m = min(d, ((288*N-1)//(S*f)).bit_length())
                k = (n-1)//(m+2)
                assert m == d or (1 << m)*S*f >= 288*N
                assert 4*(m+2)*k >= n and k*(m+2) < n
                assert m+2 <= 5*log_floor
                checks += 1
    return checks


def fresh_budget():
    checks = 0
    for p in range(40, 4097):
        n = 1 << p
        d = n-p
        w = p+(p-1).bit_length()+12
        u = p+4+(p+1)//2
        bands = (d+w-1)//w
        assert max(w, u) <= 2*p and d >= 4*p*p
        assert 4096*n*p <= 1 << w < 8192*n*p
        assert 1+64*n*w <= 1 << (w-2)
        assert u+bands*(w-2) <= d
        assert (8*(w+2))**4 * n <= 1 << (4*((p+1)//2))
        checks += 1
    return checks


if __name__ == "__main__":
    for exercise in (gray_rows, geometry, common_parent, thresholds, fresh_budget):
        print(exercise.__name__, exercise())
