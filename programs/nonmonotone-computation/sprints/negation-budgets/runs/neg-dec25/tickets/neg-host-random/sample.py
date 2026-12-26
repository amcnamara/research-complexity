"""Exact checks for the sampled positive sum, including both error terms."""
from itertools import product, accumulate

# Two three-edge paths and one pair. Each block uses consecutive local indices.
SIZES = (3, 3, 1)
ENDS = tuple(accumulate(SIZES, initial=0))
N = ENDS[-1]
K = 2*max(SIZES)
H = 3
D = 2
B = 32


def path(n, x):
    comp = [0]
    for j in range(n):
        comp.append(comp[-1] + 1 - ((x >> j) & 1))
    sizes = [comp.count(c) for c in set(comp)]
    big = [int(comp.count(c) >= H) for c in comp]
    excess = sum(max(0, s-H) for s in sizes)
    return comp, big, excess, all(s >= H or s % 2 == 0 for s in sizes), all(
        s % 2 == 0 for s in sizes)


def table(n):
    rows = []
    for x in range(1 << n):
        info = path(n, x)
        b = sum(info[1])
        w = x.bit_count()
        credit = K*w-b
        out = []
        for t in range(1, K*n+1):
            j = (t-1)//K + 1
            # Dual circuit fed with omission thresholds. The reconstructed
            # input is x at weight j and can be wrong above or below j.
            y = sum((int((x & ~(1 << i)).bit_count() < j) << i) for i in range(n))
            test = sum(path(n, y)[1]) <= K*j-t
            out.append(w > j or (w >= j and test))
        assert out == [t <= credit for t in range(1, K*n+1)]
        rows.append((w, credit, info))
    for x, (_, h, _) in enumerate(rows):
        for j in range(n):
            assert h <= rows[x | (1 << j)][1]
    return rows


def offset_test(value, threshold, weight, stride, step, n):
    # Uses only the permitted upper bounds on weight.
    return any(weight < stride*(i+1) and value >= threshold + step*stride*i
               for i in range(n//stride+1))


def buckets():
    checks = 0
    for stride in range(1, 6):
        for weight, step, t in product(range(17), (1, 7, 12), range(-3, 8)):
            target = step*(weight//stride)*stride + t
            for value in (target-1, target, target+1):
                assert offset_test(value, t, weight, stride, step, 16) == (value >= target)
                checks += 1
    return checks


def exact():
    tables = [table(n) for n in SIZES]
    draws = list(product(range(1 << len(SIZES)), range(1 << N)))
    m = len(draws)
    got = good = bad = 0
    for x in range(1 << N):
        rows = [tables[i][(x >> ENDS[i]) & ((1 << n)-1)] for i, n in enumerate(SIZES)]
        w = x.bit_count()
        bits = [v for _, _, info in rows for v in info[1]]
        b = sum(bits)
        r = sum(info[2] for _, _, info in rows)//H
        correct = all(info[4] for _, _, info in rows)
        assert r < B//2
        total = moment = 0
        for blocks, edges in draws:
            y = 0
            for i, n in enumerate(SIZES):
                if (blocks >> i) & 1:
                    y += D*rows[i][1]
                else:
                    included = (x & edges) >> ENDS[i] & ((1 << n)-1)
                    y += D*D*K*included.bit_count()
            total += y
            difference = y+b-D*K*w
            moment += difference**2
            if abs(difference) > B//8:
                bad += 1
                continue
            good += 1
            # Here the weight is known exactly. The coarse variant is
            # checked by buckets() and in the finite range calculation.
            start = D*K*w
            z = y+b+r+B//8
            low, high, count = 0, B, 0
            while high > low+1:
                mid = (low+high)//2
                if z >= start+mid:
                    low = mid
                else:
                    high = mid
                count += 1
            assert 2**count == B and start+low == z
            absent = [z-bit >= start+low for bit in bits]
            assert all(a+bv == 1 for a, bv in zip(absent, bits))
            selected = [j for j in range(B) if j <= r and z-r+j >= start+low]
            assert selected == [r]
            result = all(info[3] for _, _, info in rows)
            offset = 0
            for _, _, (comp, marks, _, _, _) in rows:
                for j, c in enumerate(comp):
                    if absent[offset+j]:
                        continue
                    even, odd = True, False
                    for l, other in enumerate(comp):
                        yes = marks[l] and c == other
                        no = absent[offset+l] or (marks[l] and c != other)
                        assert yes != no
                        even, odd = (even and no) or (odd and yes), (even and yes) or (odd and no)
                    result = result and even
                offset += len(comp)
            assert result == correct
            got += 1
        assert total == m*(D*K*w-b)
        assert moment == m*((D-1)*sum(sum(info[1])**2 for _, _, info in rows)
                            + D*K**2*(D-1)**2*w)
    assert got == good and bad
    return len(draws), 1 << N, good, bad


def scales():
    count = 0
    for c in (1, 2, 7, 12):
        for length in range(120, 513):
            for n in (1 << length, (2 << length)-1):
                side = length+1
                while (2*side)**3 <= n:
                    side *= 2
                assert side**3 <= n < (2*side)**3
                budget = 1 << (length-(length.bit_length()-1)-c)
                d = 1
                while 4096*(2*d)**3*side**2*n <= budget**2:
                    d *= 2
                if 4096*side**2*n > budget**2:
                    continue
                step = d*2*side
                stride = budget//(8*step)
                assert stride >= 1 and step*(stride-1) < budget//8
                assert 2*n//((1 << (c+3))*(length+1)) < budget//2
                variance = 4*d*side*n + d**3*(2*side)**2*n
                assert 8*64*variance <= budget**2
                assert 4096*(2*d)**3*side**2*n > budget**2
                count += 1
    return count


if __name__ == "__main__":
    print("dyadic endpoints", scales(), "bucket comparisons", buckets())
    print("draws, inputs, within tolerance, outside tolerance", *exact())
