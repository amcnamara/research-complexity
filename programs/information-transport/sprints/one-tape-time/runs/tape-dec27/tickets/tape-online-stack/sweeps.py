"""Stack order, position, format, and cost tests for the dyadic layout."""
from collections import Counter
from itertools import product
from math import isqrt


def sizes(n, cap):
    N = 1 << (n-1).bit_length()
    j = 4
    while cap * (1 << j) < N:
        j += 1
    m, b = 1 << j, 1 << (j//2-2)
    assert cap * m >= N and m * cap <= 16 * N
    assert N % b == 0 and j+3+2*b <= m
    assert 16*b*b <= m <= 32*b*b
    return N, j, b


def batches(N, b, cap, lag):
    for a in range(0, N, b*cap):
        r = min(cap, (N-a)//b)
        yield a, r, lag


def symbolic(n, cap, count):
    N, j, b = sizes(n, cap)
    h = N.bit_length()-1
    m = 1 << j
    assert 1 <= cap <= isqrt(n-1)+1
    count['layouts'] += 1
    count['multi-bit layouts'] += b > 1
    count['cube root or smaller cap'] += cap**3 <= n
    calls = 0
    for e in range(h):
        lag = 1 << e
        seen = bytearray(n)
        for a, r, _ in batches(N, b, cap, lag):
            stack = []
            pos = a
            moves = a  # from the origin
            count['batches'] += 1
            count['partial'] += r < cap
            count['nested'] += r > 1
            count['short lag'] += lag < b
            for _ in range(r):
                assert len(stack) < cap
                stack.append(tuple(range(pos, pos+b)))
                pos += b
                moves += b
            assert len(stack) == r
            count['at cap'] += r == cap
            count['half-lag batches'] += 2*lag == n
            count['span at turn'] += pos - a
            for t in reversed(range(r)):
                start = a + t*b + lag
                moves += abs(pos-start)
                pos = start
                assert stack
                source = stack.pop()
                for i in source:
                    assert pos == i+lag and pos < 2*N and i < N
                    if pos < n:
                        assert not seen[i]
                        seen[i] = 1
                    pos += 1
                    moves += 1
                calls += 1
            assert not stack
            moves += pos  # back to the origin
            assert moves == 2*a + 4*r*b + 2*max(lag-b, 0)
            assert moves <= 5*N
            count['moves'] += moves
        assert seen == b'\x01'*(n-lag) + b'\x00'*lag
        count['edges'] += n-lag
    assert calls == h*(N//b)
    count['frames'] += calls
    count['appends'] += m*calls
    count['stack steps'] += (m+2)*calls


def reply(word):
    """The earlier family, evaluated only on explicitly short examples."""
    m = len(word)
    if m < 16 or m & (m-1):
        return False
    j = m.bit_length()-1
    b = 1 << (j//2-2)
    if word[:j+1] != '1'*j+'0' or '1' in word[j+3+2*b:]:
        return False
    tag = word[j+1:j+3]
    u, v = word[j+3:j+3+b], word[j+3+b:j+3+2*b]
    if tag == '10':
        return sum(a == c == '1' for a, c in zip(u, v)) % 2 == 1
    return (tag == '00' and u == v) or (tag == '01' and u != v)


def small(x, z, j, cap, wrong=False):
    """Literal pushes, appends, and pops. Only the test harness sees depth."""
    n = len(x)
    N = 1 << (n-1).bit_length()
    m, b = 1 << j, 1 << (j//2-2)
    x, z = x.ljust(2*N, '0'), z.ljust(2*N, '0')
    stack = []
    value = False
    for e in range(N.bit_length()-1):
        for a, r, lag in batches(N, b, cap, 1 << e):
            for i in range(r):
                assert len(stack) < cap
                stack.append([])
                start = a + i*b
                for bit in '1'*j + '010' + x[start:start+b]:
                    stack[-1].append(bit)
            for i in (range(r) if wrong else reversed(range(r))):
                start = a + i*b + lag
                for bit in z[start:start+b] + '0'*(m-j-3-2*b):
                    stack[-1].append(bit)
                assert len(stack[-1]) == m
                value ^= reply(''.join(stack.pop()))
            assert not stack
    return value


def exact(count):
    for n in range(2, 7):
        cap = isqrt(n-1)+1
        for pair in product('01', repeat=2*n):
            x, z = ''.join(pair[:n]), ''.join(pair[n:])
            target = sum(x[i] == z[k] == '1' for k in range(n)
                         for i in range(k) if (k-i) & (k-i-1) == 0) % 2
            # j=4 uses the normal short-input width. j=6 forces two-bit blocks.
            for j in (4, 6):
                assert small(x, z, j, cap) == target
                count['exact runs'] += 1
                count['wrong-order failures'] += small(x, z, j, cap, True) != target
    assert small('1000', '0100', 4, 2)
    assert not small('1000', '0100', 4, 2, True)


if __name__ == '__main__':
    stats = Counter()
    for n in range(2, 97):
        for cap in range(1, isqrt(n-1)+2):
            symbolic(n, cap, stats)
    for e in range(7, 15):
        for n in (2**e - 1, 2**e, 2**e + 1):
            for cap in sorted({1, 2, isqrt(n-1)+1}):
                symbolic(n, cap, stats)
    exact(stats)
    for key in sorted(stats):
        print(key, stats[key])
