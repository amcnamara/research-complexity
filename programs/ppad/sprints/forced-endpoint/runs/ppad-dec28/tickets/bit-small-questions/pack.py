"""Synthetic length and truth-table checks. No oracle calls or SAT evaluation."""
from itertools import product


def logceil(n):
    assert n > 0
    return (n - 1).bit_length()


def rootceil(s, d):
    lo, hi = 0, s + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**d >= s:
            hi = mid
        else:
            lo = mid + 1
    return lo


def body_length(j, s):
    u = logceil(2*s+3)
    return s + 1 + (1 << j) + j*(2*s + 3 + s*(4 + 2*u) + u)


def record(s):
    u = logceil(2*s+3)
    wire = lambda t: format(t, '0%db' % u)
    bits = ['1'*(s+1), '0', '1'*s, '0']
    for k in range(s):
        # Two constants, s+1 free sites, then s gates in order.
        bits.extend(('0110', wire(k+2), wire(s+2+k)))
    bits.append(wire(2*s+2))
    return ''.join(bits)


def read(p, j, d):
    s = p.index('0')
    t = s + 1 + (1 << j)
    u = logceil(2*s+3)
    for _ in range(j):
        m = p.index('0', t) - t
        t += m + 1
        g = p.index('0', t) - t
        t += g + 1
        assert m == s+1 and g == s
        for gate in range(g):
            t += 4
            for _ in range(2):
                assert int(p[t:t+u], 2) < 2+m+gate
                t += u
        assert int(p[t:t+u], 2) < 2+m+g
        t += u
    assert t == body_length(j, s)
    assert p[t:] == '0'*(1 << rootceil(s, d))


def chains(j):
    # All decision tables with j hypothetical oracle bits. Store just
    # the final sets of possible chains of each alternating length.
    rows = range(1 << j)
    count = 0
    for bits in product(range(2), repeat=len(rows)):
        levels = [{0}]
        for _ in range(j):
            levels.append({a for a in rows if any(
                (b & a) == b and bits[a] != bits[b] for b in levels[-1])})
        for actual in rows:
            answers = [any((a & actual) == a for a in ends)
                       for ends in levels[1:]]
            assert answers == sorted(answers, reverse=True)
            assert (bits[0] ^ (sum(answers) % 2)) == bits[actual]
            count += 1
    return count


if __name__ == '__main__':
    assert __debug__
    packings = budgets = 0
    for j in range(5):
        for d in range(2, 6):
            for s in range(133):
                body = '1'*s + '0' + '0'*(1 << j) + record(s)*j
                assert len(body) == body_length(j, s)
                read(body + '0'*(1 << rootceil(s, d)), j, d)
                packings += 1
            for q in (1, 2, 3, 8, 19):
                for p in (1, 3, 15, 200, 1000):
                    s = q*p**d
                    assert rootceil(s, d) <= rootceil(q, d)*p
                    if p >= 200:
                        assert body_length(j, s) * 2 < (1 << p)
                    budgets += 1
    print('exact packages', packings, 'root budgets', budgets)
    print('decoder and answer pairs', [chains(j) for j in range(4)])
