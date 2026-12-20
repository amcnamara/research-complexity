"""Shared blank example. Event answers in units of 1/6144."""
from fractions import Fraction as F
from itertools import product

N = 6144
a = 3
q = (4090, 3066)


def event_rows():
    columns = []
    for z in range(7):
        columns.append([((2045 if z < 4 else 3066)
                         if (x < 4) == (z < 4) and x != z else 0) for x in range(7)])
    for x0, x1 in product(range(4), range(4, 7)):
        columns.append([a if x in (x0, x1) else 0 for x in range(7)])
    assert all(sum(col[x] for col in columns) == N for x in range(7))
    return columns


def events(columns):
    # Visit every report event by updating one column of its row sums.
    b = [0]*7
    old = 0
    for i in range(1 << len(columns)):
        new = i ^ (i >> 1)
        if i:
            col = columns[(old ^ new).bit_length()-1]
            sign = 1 if new > old else -1
            for x in range(7):
                b[x] += sign*col[x]
        old = new
        shared = max(0, max(b)-N+a)
        assert 0 <= shared <= min(a, min(b))
        for t, rows in enumerate((b[:4], b[4:])):
            total = max(shared, max(rows)-N+q[t])
            assert 0 <= total-shared <= q[t]-a
            for z in rows:
                assert 0 <= z-total <= N-q[t]
    return 1 << len(columns)


def supports(columns):
    count = 0
    for mask in range(1, 128):
        allowed = [col for col in columns if all(col[x] for x in range(7) if mask >> x & 1)]
        if not allowed:
            continue
        c, d = (mask & 15).bit_count(), (mask >> 4).bit_count()
        if c and d:
            assert c == d == 1
        assert c <= 3 and d <= 2
        count += 1
    return count


def bounds():
    # 0.2766 < (2/3) log2(4/3) < 0.2768 and
    # 0.2924 < (1/2) log2(3/2) < 0.2926.
    assert 2**(3*2766) < F(4, 3)**20000 < 2**(3*2768)
    assert 2**(2*2924) < F(3, 2)**10000 < 2**(2*2926)
    assert F(2924*2044-2768*2045, 10000) > 31
    assert F(2926, 10000)+F(1, 2048) < F(294, 1000)
    assert F(2766, 10000)+F(1, 3) > F(609, 1000)
    # 2048 h(3/2048) + 6 < 40.
    assert F(2048, 3)**3 * F(2048, 2045)**2045 < 2**34
    assert F(40, 2048) < F(20, 1000)
    assert F(1, 3*2**31) < F(1, 2**32)


if __name__ == "__main__":
    columns = event_rows()
    print("Event answers:", events(columns))
    print("Nonempty compatible input subsets:", supports(columns))
    bounds()
    print("Bit brackets passed")
