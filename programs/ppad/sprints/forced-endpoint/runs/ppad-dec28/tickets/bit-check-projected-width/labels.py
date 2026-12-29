"""Fixed two-edge family in the one-based, zero-padded format."""

from itertools import combinations, product


def row(width, label=0, low=0, high=0):
    assert label or not high
    return (f"{int(label != 0):02b}{label:0{width}b}" + "0" * width
            + f"{low}{high}00")


def pair(m, n, table, requests):
    assert n >= 4 and n & (n-1) == 0 and m >= 2*n+3
    w = m.bit_length()
    data = range(n, 2*n)  # one-based
    answers = [j for j in range(4, m+1) if j not in data][:n]
    s = [row(w)] * m
    p = s.copy()
    s[1], s[2] = row(w, low=1), row(w, 2, high=1)
    p[1] = row(w, 3, high=1)
    for j, value in zip(data, table, strict=True):
        s[j-1], p[j-1] = row(w, low=value), row(w, 3, high=value)
    for j, addr in zip(answers, requests, strict=True):
        s[j-1] = row(w, n + addr, high=1)
    raw = "".join(s + p)
    assert len(raw) == 2*m*(6+2*w)
    return raw, answers


def decoded(m, raw):
    w = m.bit_length()
    step = 6+2*w
    records = []
    for start in range(0, len(raw), step):
        r = raw[start:start+step]
        a = int(r[:2], 2)
        j = int(r[2:2+w], 2)
        assert a in (0, 1) and (a == 0 and j == 0 or a == 1 and 1 <= j <= m)
        assert int(r[2+w:-4], 2) == int(r[-4+(1 << a):], 2) == 0
        records.append((j, int(r[-4]), int(r[-3])))
    return records[:m], records[m:]


def read(rows, v):
    return sum((hi if j and v & (1 << (j-1)) else lo) << i
               for i, (j, lo, hi) in enumerate(rows))


def check_small():
    # Exhaust m=11 with n=4. The two maps use fixed unary or nullary rows.
    # Cache the head by the 5 bits to which the forward rows have access.
    m, n = 11, 4
    w, k = m.bit_length(), 2
    tails = list(range(1 << m))
    visible = 2 | (((1 << n)-1) << (n-1))
    cases = 0
    for data in product(range(2), repeat=n):
        mid = 2 | sum(x << (n+i-1) for i, x in enumerate(data))
        for addresses in product(range(n), repeat=n):
            raw, labels = pair(m, n, data, addresses)
            s, p = decoded(m, raw)
            for pos, addr in zip(labels, addresses, strict=True):
                start = (pos-1)*(6+2*w)+2
                name = raw[start:start+w]
                assert name[:-k] == f"{1:0{w-k}b}" and int(name[-k:], 2) == addr
            assert {j for j, _, _ in s if j} <= {2, *range(n, 2*n)}
            assert read(p, 0) == 0
            end = mid | 4 | sum(data[j] << (v-1)
                                for j, v in zip(addresses, labels, strict=True))
            forward = {v: read(s, v) for v in tails if v & visible == v}
            back = {y: read(p, y) for y in set(forward.values())}
            actual = [(u, forward[u & visible]) for u in tails
                      if back[forward[u & visible]] == u]
            assert actual == [(0, mid), (mid, end)] and end & 1 == 0
            cases += 1
    return cases, cases * len(tails)


def boundary():
    count = 0
    for k in range(2, 11):
        n = 1 << k
        # The zero-based placement ends with the one-based code 2n.
        assert (2*n) >> k != (n+1) >> k
        for m in (2*n+3, 4*n-1, 4*n, 4*n+2):
            data = [(i ^ (i >> 1)) & 1 for i in range(n)]
            for addresses in ([n-1]*n, list(range(n)), [i*i % n for i in range(n)]):
                raw, labels = pair(m, n, data, addresses)
                s, p = decoded(m, raw)
                mid = read(s, 0)
                end = read(s, mid)
                assert read(p, 0) == read(p, mid) == 0 and read(p, end) == mid
                assert len({0, mid, end}) == 3 and not end & 1
                assert [s[j-1][0] for j in labels] == [n+i for i in addresses]
                assert [(end >> (j-1)) & 1 for j in labels] == [data[i] for i in addresses]
                count += 1
    return count


def masks():
    # Test the same table with every placement of unmarked inputs.
    count = 0
    for k in (8, 9, 12, 13):
        b, p = k//2, k//4
        masks = [sum(1 << j for j in idx) for idx in combinations(range(b), p)]
        for code in range(1 << (1 << p)):
            # Write one table before choosing a query mask.
            table = {}
            for a in masks:
                for x in range(1 << p):
                    slots = [j for j in range(b) if a >> j & 1]
                    y = sum(((x >> i) & 1) << j for i, j in enumerate(slots))
                    name = (1 << k) + (a << (k-b)) + y
                    assert name not in table and (name >> k) == 1
                    table[name] = (code >> x) & 1
            for name, bit in table.items():
                mask = (name % (1 << k)) >> (k-b)
                word = 0
                for j in reversed(range(b)):
                    if mask >> j & 1:
                        word = 2*word + ((name >> j) & 1)
                assert bit == (code >> word) & 1
                count += 1
    return count


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    print("prints, candidate tails", check_small())
    print("boundary prints", boundary(), "masked entries", masks())
