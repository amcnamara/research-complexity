"""Small exact controls for the two directions. No assumption of a proof finder."""
from itertools import product


def L(n):
    return (n+1).bit_length()


def width(t):
    return max(1, L(t)**3 // 8)


def N(t):
    return 2*t*width(t)


def paired(rows):
    return ''.join(a+b for u, v in zip(rows, rows[1:]) for a, b in zip(u, v, strict=True))


def unpack(t, stream):
    if t < 1 or len(stream) != N(t):
        return None
    w = width(t)
    old, new = stream[::2], stream[1::2]
    if old[w:] != new[:-w]:
        return None
    return (old[:w],) + tuple(new[i:i+w] for i in range(0, len(new), w))


def bits(n):
    return (''.join(r) for r in product('01', repeat=n))


def groups():
    hits = total = 0
    for t in (1, 2, 3):
        words = set()
        for z in bits(N(t)):
            r = unpack(t, z)
            if r is not None:
                assert paired(r) == z
                words.add(z)
            total += 1
        assert len(words) == 2 ** ((t+1)*width(t))
        hits += len(words)
        for k in (1, 2):
            covered = {paired(tuple(d[i] for i in s))
                       for d in product(bits(width(t)), repeat=k)
                       for s in product(range(k), repeat=t+1)}
            assert covered == {z for z in words if len(set(unpack(t, z))) <= k}
    # With k=2 a good mixed stream forces a dictionary also containing 000.
    query = paired(('0', '1', '0'))
    bad = paired(('0', '0', '0'))
    assert query != bad and unpack(2, query) is not None
    containing = 0
    for d in product('01', repeat=2):
        c = {paired(tuple(d[i] for i in s)) for s in product(range(2), repeat=3)}
        if query in c:
            assert bad in c
            containing += 1
    assert containing == 2
    # Splicing across a boundary violates equality. Changing old/new
    # together gives a valid matched sequence, but breaks constancy.
    assert unpack(2, '0011') is None
    assert unpack(2, query) == ('0', '1', '0')
    assert query[::2] != query[1::2]
    print(f"streams {total}, matched {hits}, mixed covering lists {containing}")


def freeze(n, x):
    assert len(x) <= L(n)**3
    t = (n+2)**8
    row = '1'*len(x) + '0' + x
    assert len(row) <= width(t)
    return row.ljust(width(t), '0')


def address(row, j):
    # One pass over the old bits, including checking all the spare bits.
    length = 0
    start = None
    answer = None
    for p, c in enumerate(row):
        if start is None:
            if c == '1':
                length += 1
            else:
                start = p
        elif p <= start+length:
            if p-start == j:
                answer = c
        elif c != '0':
            raise ValueError
    if start is None or start+length >= len(row) or j > length+1:
        raise ValueError
    return '<' if j == 0 else '>' if j == length+1 else answer


def checks():
    calls = 0
    for n, x in [(0, ''), (0, '1'), (8, '11'), (256, '0110'*30)]:
        row = freeze(n, x)
        for j in (*range(len(x)+2), *range(len(x), -1, -1)):
            assert address(row, j) == ('<'+x+'>')[j]
            calls += 1
        try:
            address(row[:-1]+'1', 0)
        except ValueError:
            pass
        else:
            raise AssertionError("unused tail accepted")
    # The first differing read is on the second traversal.
    old, new = freeze(256, '0110'*30), freeze(256, '0110'*29+'0111')
    assert address(old, 120) != address(new, 120)
    # A nonfrozen matched trace can switch just before the reread.
    assert paired((old, new))[::2] != paired((old, new))[1::2]
    # Simulate the time/extent comparison, including an over-budget last move.
    def eligible(n, t, peak):
        return t <= n and peak <= L(t)**2
    assert eligible(0, 0, 1)
    assert eligible(1024, 30, 25) and not eligible(1024, 30, 26)
    assert 26 <= L(1024)**2
    print(f"address lookups {calls}, full return, changed bit, spare bits and actual halt checked")


def scales():
    prev = -1
    for n in range(65536):
        t = (n+2)**8
        assert width(t) >= 2*L(n)**3+1 and t >= n+1 and prev < N(t)
        prev = N(t)
        s = n+1
        assert N(s) < N(s+1)
        for k in (1, 2, 7, 31):
            # A sufficient lower bound for the timer length in bits.
            assert k*width(s) + 2*L(s)+1 <= ((k+4)*L(s))**3
    count = 0
    for bad in product((False, True), repeat=6):
        for h in range(N(7)):
            j = max([t for t in range(1, 7) if N(t) <= h], default=0)
            assert any(b and N(t) <= h for t, b in enumerate(bad, 1)) == any(bad[:j])
            count += 1
    print(f"65536 scale pairs, 262144 seed bounds, {count} prefix queries")


if __name__ == '__main__':
    groups()
    checks()
    scales()
