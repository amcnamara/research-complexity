"""Checks for the short channel, run alongside replay.py with python3 -B.

This is an independent format and size check, not a tape time simulator.
The parser receives the counted header length and suffix separately.
"""

from itertools import product
from math import isqrt

from replay import SEP, lift, run_consumer, valid


def b(x):
    return (x + 1).bit_length()


def length(n):
    return 1 << (3*(n.bit_length()-1)//5) if n else 0


def project(h, rest, delimiter=True):
    m = length(h + len(rest))
    invalid = '0'*m
    if not delimiter or len(rest) > h//b(h) or len(rest) % 10:
        return invalid
    rows, row, projected = [], [], []
    for i in range(0, len(rest), 10):
        t = int(rest[i:i+10], 2)
        if t == SEP:
            if not any(u < 512 for u in row):
                return invalid
            rows.append(row)
            row = []
            projected.append(t)
        elif t >= 512:
            row.append(t)
        elif valid(t):
            row.append(t)
            projected.append(t)
        else:
            return invalid
    if row or len(rows) != 3 or not (rows[0] == rows[1][::-1] == rows[2]):
        return invalid
    prefix = ''.join(f'{u:09b}' for u in projected)
    if len(prefix) >= m:
        return invalid
    return (prefix + '1').ljust(m, '0')


def filler():
    pages = lift([[(0, 1), (2, 3)], [(0, 3), (1, 2)], [(0, 2)], [(1, 3)]], 4)
    data = [0]*16
    for p, page in enumerate(pages):
        for a, v in page:
            bit = (a+v+p) % 2
            data[a] |= (2 + bit) << (6-3*p)
            data[v] |= (4 + bit) << (6-3*p)
    block_row = [t for i, x in enumerate(data) for t in (x, 512+i, 1023-i)]
    n = len(block_row)
    raw = ''.join(f'{t:010b}' for row in (block_row, block_row[::-1], block_row)
                  for t in row + [SEP])
    h = 32768
    accepted = project(h, raw)
    assert len(raw) == 1470 and len(accepted) == 512 and run_consumer(accepted)
    good = bad = 0
    for u in range(n):
        if u % 3 == 0:
            continue
        for offset in range(1, 10):
            positions = [10*(j*(n+1)+(n-1-u if j == 1 else u))+offset for j in range(3)]
            changed = list(raw)
            for pos in positions:
                one = raw[:pos] + str(1-int(raw[pos])) + raw[pos+1:]
                assert project(h, one) == '0'*512
                bad += 1
                changed[pos] = one[pos]
            assert project(h, ''.join(changed)) == accepted
            good += 1
    print(f'{bad} single-copy failures and {good} equal-output triple flips')
    for h in (0, 1, 17, 120, 16384, 32768, 65535):
        cap = h//b(h)
        assert project(h, '', False) == '0'*length(h)
        for size in (0, max(cap-1, 0), cap, cap+1, 3*cap+7):
            assert project(h, '0'*size) == '0'*length(h+size)
        for trial in (raw, raw[1:], raw[:-1], raw+'0', raw+'0'*10):
            output = project(h, trial)
            assert len(output) == length(h+len(trial))
            if trial != raw or len(trial) > cap or length(h+len(trial)) < 460:
                assert output == '0'*len(output)
    print('7 header sizes with delimiter, cap, tail and marker controls')


def crowded():
    tested = 0
    for labels in product((0, 1), repeat=16):
        blocks = [labels[i:i+4] for i in range(0, 16, 4)]
        changes = sum(a != v for a, v in zip(labels, labels[1:]))
        for tile in (0, 1):
            if sum(r[1] == tile for r in blocks) > 2:
                whole = sum(all(v == tile for v in r) for r in blocks)
                assert whole >= max(0, 3-changes)
                tested += 1
    print(f'65536 label strings, {tested} majority cases')


def schedules():
    count = 0
    for j in (256, 511, 1024, 2047, 4096, 8192):
        for n in (1 << j, (1 << (j+1))-1):
            for exponent in (j//8, j//3, j//2, 3*j//4, isqrt(j)):
                m_out = 1 << exponent
                for d in (3, 4, 8):
                    m = (m_out-28)//(27*d)
                    t = d*m
                    k = n//(200*t*b(n))
                    tail = 30*(t*k+1)
                    h = n-tail
                    assert k >= 2 and m > 0 and h >= n//2
                    assert 27*t+28 <= m_out < 27*(t+d)+28
                    assert tail <= h//b(h)
                    assert t*k*400*b(n) >= n
                    count += 1
    print(f'{count} exact integer parameter checks')


if __name__ == '__main__':
    filler()
    crowded()
    schedules()
