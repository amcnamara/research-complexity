"""Small exhaustive checks of the log, adjacent scans and two-bank encoding."""
from itertools import product


def L(t):
    return (t+1).bit_length()


def width(t):
    return max(1, L(t)**3 // 8)


def cap(t):
    return min(t, L(t)**4)


def size(t):
    return 2*t*width(t)


def words(n):
    return (''.join(x) for x in product('01', repeat=n))


def pair(a, b):
    return ''.join(x+y for x, y in zip(a, b, strict=True))


def rows_stream(rows):
    return ''.join(pair(a, b) for a, b in zip(rows, rows[1:]))


def expand(t, w, b, z):
    assert len(z) == w+b
    row = z[:w]
    out = [row]
    for i in range(t):
        if i < b:
            j = i % w
            row = row[:j]+z[w+i]+row[j+1:]
        out.append(row)
    return out


def decode(t, w, b, s):
    if len(s) != 2*t*w or s[1::2][:-w] != s[::2][w:]:
        return None
    data = s[:2*w:2]
    for i in range(t):
        for j in range(w):
            p = 2*(i*w+j)
            if i < b and i % w == j:
                data += s[p+1]
            elif s[p] != s[p+1]:
                return None
    return data


def pages(rows, w, b):
    # Boundaries, with the last partial sweep carrying its unchanged suffix.
    return [rows[0]]+[rows[min(i, b)] for i in range(w, b+w, w)]


def scan(t, w, b, data):
    out = []
    for i in range(b):
        k, j = divmod(i, w)
        old, new = data[k:k+2]
        for h, (a, c) in enumerate(zip(old, new, strict=True)):
            if k*w+h >= b and a != c:
                return None
            out.append((c if h < j else a)+(c if h <= j else a))
    return ''.join(out)+pair(data[-1], data[-1])*(t-b)


def banks(data, W, tail):
    # Initialize interleaved, freeze during a pass group, replace the old page.
    k, p = len(data)-1, len(data[0])
    start = pair(data[0], data[1]).ljust(W, '0')
    changes = ''
    row = start
    for i in range(k):
        changes += row
        if i+1 < k:
            row = ''.join(data[i+2][j//2] if j < 2*p and j%2 == i%2 else a
                          for j, a in enumerate(row))
            changes += row
    return rows_stream(expand(len(changes)+tail, W, len(changes), start+changes))


def unbank(stream, k, p, W, tail):
    # Physical Y has one update opportunity even during stable rounds.
    U = (2*k-1)*W
    if decode(U+tail, W, U+tail, stream) is None:
        return None
    out = ''
    for i in range(U+tail):
        phase, rep = divmod(i, W)
        edge = phase//2
        block = stream[2*i*W:2*(i+1)*W]
        old, new = block[::2], block[1::2]
        if '1' in old[2*p:]+new[2*p:]:
            return None
        for j in range(2*p):
            if old[j] != new[j] and not (i < U and phase%2 and j%2 == edge%2):
                return None
        if i >= U:
            out += old[k%2:2*p:2]
        elif phase%2 == 0 and rep < p:
            a, c = old[:2*p:2], old[1:2*p:2]
            out += pair(c, a) if edge%2 else pair(a, c)
    return out


def views(data, tail):
    p = len(data[0])
    return ''.join(pair(x, y)*p for x, y in zip(data, data[1:]))+data[-1]*tail


def check_log():
    total = legal = nlogs = partial = 0
    for t, w in [(1, 1), (2, 2), (3, 2), (4, 2), (2, 3)]:
        for b in range(1, t+1):
            good = set()
            for s in words(2*t*w):
                total += 1
                z = decode(t, w, b, s)
                if z is not None:
                    legal += 1
                    assert rows_stream(expand(t, w, b, z)) == s
                    good.add(z)
            assert good == set(words(w+b))
            for z in words(w+b):
                rows = expand(t, w, b, z)
                a = pages(rows, w, b)
                assert scan(t, w, b, a) == rows_stream(rows)
                nlogs += 1
                if b % w:
                    partial += 1
                    a[-1] = a[-1][:-1]+str(1-int(a[-1][-1]))
                    assert scan(t, w, b, a) is None
    # Reporting only changed values is ambiguous at the first two opportunities.
    a, b = expand(2, 2, 2, '0010'), expand(2, 2, 2, '0001')
    def changed(rows):
        return ''.join(y for xrow, yrow in zip(rows, rows[1:])
                       for x, y in zip(xrow, yrow, strict=True) if x != y)
    assert a[0] == b[0] and changed(a) == changed(b) == '1'
    assert a[1][0] != b[1][0]
    print(f"log candidates {total}, legal {legal}, verified {nlogs}, partial faults {partial}")


def check_banks():
    ok = 0
    for p, k in ((1, 1), (1, 2), (2, 3), (3, 2)):
        W, tail = 2*p+1, 3
        for data in product(words(p), repeat=k+1):
            s = banks(data, W, tail)
            assert unbank(s, k, p, W, tail) == views(data, tail)
            ok += 1
    n = hits = 0
    # Test every log, including those causing a late unauthorized update.
    k, p, W, tail = 2, 1, 2, 2
    t = (2*k-1)*W+tail
    expected = {banks(z, W, tail) for z in product(words(p), repeat=k+1)}
    for z in words(W+t):
        n += 1
        stream = rows_stream(expand(t, W, t, z))
        valid = unbank(stream, k, p, W, tail) is not None
        assert valid == (stream in expected)
        hits += valid
    assert hits == 2**((k+1)*p)
    assert unbank(rows_stream(expand(t, W, t, '0'*(W+t-1)+'1')), k, p, W, tail) is None
    print(f"bank round trips {ok}, adversarial logs {n}, canonical {hits}")


def check_scales():
    count = 0
    for n in (*range(1, 16385), 2**18, 2**28, 2**128):
        f = (n+2)**64
        k, p = L(n), L(n)**3
        W, K, P = width(f), L(f), L(f)**3
        assert (cap(n)+width(n)-1)//width(n) <= K
        assert n <= f and width(n) <= P
        assert W >= 2*p and (2*k-1)*W <= cap(f) <= f-n
        assert cap(f) == K**4
        assert size(f) < size((n+3)**64)
        assert width(n)+cap(n) <= 2*k**4
        count += 1
    print(f"scale pairs {count}")


if __name__ == '__main__':
    check_log()
    check_banks()
    check_scales()
