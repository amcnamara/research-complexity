"""Small physical composition of a joint row check and a carry counter.

A deterministic blank-tape machine writes one, moves left, writes one on
the new blank, moves right and stops in state 2. Both reads must be blank.
Each cell has a common tag, symbol and head bit. Code zero is the delimiter.
The toy uses the actual constants for alpha=4, b=4 and r=2.
"""
from itertools import product

D, S, P = 4, 6, 4096
BLANK = (0, 0)


class Bad(Exception):
    pass


def require(test):
    if not test:
        raise Bad


def cell(data, tag):
    require(1 + 4*tag <= data <= 4 + 4*tag)
    return ((data-1)//2) % 2, (data-1) % 2


def check(word):
    # The offsets and peak only drive the immutable word and check the
    # experiment. Each successful full or partial chunk reaches its
    # maximum separation at its endpoint.
    lo = hi = peak = 0

    def read(pair):
        nonlocal lo, hi, peak
        block = word[hi:hi+S]
        hi += len(block)
        if pair:
            other = word[lo:lo+len(block)]
            lo += len(block)
        peak = max(peak, hi-lo)
        assert 0 <= lo <= hi <= len(word) and 2**peak <= (hi+2)**4
        require(len(block) == S)
        if pair:
            return divmod(int(other, 2), D), divmod(int(block, 2), D)
        return divmod(int(block, 2), D)

    def copy():
        carry, full = 1, True
        while True:
            (old, a), (new, b) = read(True)
            carry, expected = divmod(a + carry, D)
            require(old == new and b == expected)
            full &= b == D-1
            if old == 0:
                require(not carry)
                return full

    def grow(tag):
        def verify(left, middle, right, pending):
            symbol = 1 if middle[1] else middle[0]
            mark = right[1] if tag == 0 else left[1]
            require(pending == (symbol, mark))
            if tag == 0 and mark:
                require(symbol == 0)  # state 1 must also read a blank

        first, digit = read(False)
        require(digit == 0)
        pending = cell(first, tag+1)
        left = middle = BLANK
        while True:
            (old, _), (new, digit) = read(True)
            require(digit == 0)
            target = cell(new, tag+1)
            if old == 0:
                verify(left, middle, BLANK, pending)
                verify(middle, BLANK, BLANK, target)
                require(read(False) == (0, 0))
                return
            right = cell(old, tag)
            verify(left, middle, right, pending)
            left, middle, pending = middle, right, target

    try:
        require(word.startswith('0'*P))  # synchronized header
        lo = hi = P
        require(read(False) == (2, 0) and read(False) == (0, 0))
        for tag in (0, 1):
            full = False
            while not full:
                full = copy()
            grow(tag)
        require(hi == len(word))  # leader at right marker after STOP
    except Bad:
        return False, peak
    return True, peak


def row(data, x):
    return ''.join(format(D*v + (x//D**i) % D, '06b') for i, v in enumerate(data))


def group(data):
    return ''.join(row(data, x) for x in range(D**len(data)))


def main():
    a, b, z = (2, 0), (6, 7, 5, 0), (9, 11, 12, 9, 9, 0)
    header = '0' * P
    pre = header + group(a)
    mid = group(b)
    end = row(z, 0)
    word = pre + mid + end
    assert len(word) == P + 6*(2*16 + 4*256 + 6) == 10468
    assert check(word) == (True, 36)
    faults = [word+'0', pre + end, header + row(a, 0) + row(a, 15) + mid + end,
              pre + mid[:24] + mid[-24:] + end, pre + mid + row(z, 1)]
    # Every copy can agree on the same wrong update, so equality of
    # payloads on the delay alone is insufficient.
    for wrong in ((6, 5, 5, 0), (5, 7, 6, 0), (6, 7, 0, 0), (6, 7, 5, 5)):
        faults.append(pre + group(wrong) + end)
    for i in (0, 1, 3, 4, 15, 16, 127, 254, 255):
        p = len(pre) + 24*i
        faults.extend([word[:p] + word[p+24:], word[:p] + word[p:p+24] + word[p:]])
        for j in range(p, p + 24):
            faults.append(word[:j] + str(1 - int(word[j])) + word[j+1:])
    for bad in faults:
        assert not check(bad)[0]
    cuts = 0
    for start, old in ((P, 0), (len(pre), 2*S), (len(pre)+len(mid), 4*S)):
        for extra in range(old + 2*S):
            expected = old + min(S, extra) + max(0, extra - S - old)
            assert check(word[:start+extra]) == (False, expected)
            cuts += 1
    print(len(word), 'bits, peak 36,', len(faults), 'bad words and', cuts, 'growth cuts passed')

    cases = 0
    for (num, den), payload in product(((2, 1), (5, 4), (101, 100),
                                         (1001, 1000), (1000001, 1000000)),
                                        (1, 2, 4, 21, 123)):
        r = den*payload // (num-den) + 1
        s = payload+r
        slack = num*r - den*s
        threshold = (2*num*r + slack-1)//slack
        exponent = (den*s*threshold + num-1)//num
        assert slack > 0 and (threshold-1)*slack < 2*num*r <= threshold*slack
        for w in (2, 4, threshold-1, threshold, threshold+1, 2*threshold):
            credit = exponent if w <= threshold else r*(w-2)
            assert den*s*w <= num*credit
            cases += 1
    print(cases, 'symbolic rational endpoints passed')


if __name__ == '__main__':
    assert __debug__
    main()
