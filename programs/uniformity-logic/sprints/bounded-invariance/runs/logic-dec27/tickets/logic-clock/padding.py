"""Finite checks for the interleaved clock. Run with plain python3.

The toy history has continuation (00) or stop (01) repeated throughout
each row, then a delimiter (10). Code 11 is invalid. The low k bits of
every block, even the delimiter, carry k independent markers. History
semantics beyond this toy data projection belong to the row verifier.
"""
from itertools import product


def length(t, k, cycles, header):
    return header + cycles * (k + 2) * sum((2*s)**(k+1) for s in range(1, t+2))


def markers(r, digits):
    """Odometer reference. This encoder uses indices, the checker does not."""
    return tuple(sum((col == pos) << j for j, pos in enumerate(reversed(digits)))
                 for col in range(r))


def copies(i, t, k):
    r = 2*i + 2
    for digits in product(range(r), repeat=k):
        masks = markers(r, digits)
        yield ''.join(format(((2 if col == r-1 else int(i == t)) << k) | mask,
                             f'0{k+2}b')
                      for col, mask in enumerate(masks))


def encode(t, k, cycles, header):
    return '0'*header + ''.join(''.join(copies(i, t, k)) * cycles
                                for i in range(t+1))


def update(last_mask, all_bits):
    """Masks of digits to reset, shift one cell right, or copy verbatim."""
    pivot = (last_mask + 1) & ~last_mask & all_bits
    reset = (pivot - 1) & all_bits  # all digits wrap when pivot is zero
    return reset, pivot, all_bits ^ (reset | pivot)


def column(rule, old, previous, first):
    reset, pivot, keep = rule
    return (reset if first else 0) | (previous & pivot) | (old & keep)


class Reject(Exception):
    pass


def require(ok):
    if not ok:
        raise Reject


def scan(word, k, cycles, header, *, check_cap=False):
    """Simulate a two-head scanner, returning acceptance and measured peak.

    Head positions are external. Only instrumentation measures the gap.
    Header size, block width and cycle limit are fixed at compile time.
    The checker never gets the logical row width, step or target length.
    """
    b, all_bits = k + 2, (1 << k) - 1
    near = far = peak = 0

    def read(pair):
        nonlocal near, far, peak
        start = far
        # Simultaneous moves when pair is true. Truncation rejects on EOF.
        amt = min(b, len(word) - far)
        far += amt
        if pair:
            near += amt
        peak = max(peak, far-near)
        if check_cap:
            # A leader-only chunk increases lag by one per bit. Between
            # endpoints lag**d - far is convex. Paired moves keep lag fixed.
            assert (far-near)**(k+2) <= far
        require(amt == b)
        right = int(word[start:far], 2)
        left = int(word[near-b:near], 2) if pair else None
        return left, right

    try:
        require(word.startswith('0' * header))  # both advance together
        near = far = header
        _, initial = read(False)
        data = initial >> k
        require(data < 2 and initial & all_bits == all_bits)
        require(read(False)[1] == 2 << k)
        last_mask = cycle = 0
        while True:
            if last_mask == all_bits and cycle + 1 == cycles:
                if data == 1:
                    require(far == len(word))
                    return True, peak  # optional catch-up only decreases lag
                # Start a wider row. Align the old delimiter with the
                # extra cell on the right, then read the new delimiter.
                _, first = read(False)
                data = first >> k
                require(data < 2 and first & all_bits == all_bits)
                while True:
                    old, new = read(True)
                    require(new == data << k)
                    if old >> k == 2:
                        break
                require(read(False)[1] == 2 << k)
                last_mask = cycle = 0
                continue

            rule = update(last_mask, all_bits)
            cycle += int(last_mask == all_bits)
            previous, first_col = 0, True
            while True:
                old, new = read(True)
                mask = column(rule, old, previous, first_col)
                require(new == ((old & ~all_bits) | mask))
                if old >> k == 2:
                    last_mask = mask
                    break
                previous, first_col = old, False
    except Reject:
        return False, peak


def check_carries():
    checked = 0
    for k in range(5):
        for r in range(2, 8):
            rows = [markers(r, ds) for ds in product(range(r), repeat=k)]
            for index, old in enumerate(rows):
                rule = update(old[-1], (1 << k) - 1)
                actual = tuple(column(rule, v, old[i-1] if i else 0, i == 0)
                               for i, v in enumerate(old))
                assert actual == rows[(index + 1) % len(rows)]
                assert (old[-1] == (1 << k) - 1) == (index == len(rows)-1)
                checked += 1
    return checked


def check_small():
    # Reduced constants exercise end conditions without expanding huge words.
    exhaustive = edits = 0
    for k in (0, 1):
        allowed = {encode(t, k, 1, 1) for t in range(2)}
        for n in range(14):
            for bits in product('01', repeat=n):
                word = ''.join(bits)
                assert scan(word, k, 1, 1)[0] == (word in allowed)
                exhaustive += 1
    for k in (0, 1, 2, 3):
        for t in (0, 1, 2):
            for c in (1, 2, 3):
                word = encode(t, k, c, c)
                assert len(word) == length(t, k, c, c)
                assert scan(word, k, c, c) == (True, (k+2)*(2*t+2))
                assert length(t+1, k, c, c) - len(word) == c*(k+2)*(2*t+4)**(k+1)
    for k in (0, 1, 2):
        c, t = 2, 1
        w = encode(t, k, c, c)
        for i in range(len(w)+1):
            for v in (w[:i]+'0'+w[i:], w[:i]+'1'+w[i:]):
                assert not scan(v, k, c, c)[0]
                edits += 1
            if i == len(w):
                continue
            flip = str(1-int(w[i]))
            for v in (w[:i], w[:i]+w[i+1:], w[:i]+flip+w[i+1:]):
                assert not scan(v, k, c, c)[0]
                edits += 1
        # Delete or duplicate a whole copy, a full cycle or a logical group.
        start = c
        for i in range(t+1):
            group = list(copies(i, t, k))
            width = len(group[0])
            for size in (1, len(group), c*len(group)):
                for j in range(0, c*len(group), size):
                    lo = start + j*width
                    hi = lo + size*width
                    for v in (w[:lo]+w[hi:], w[:lo]+w[lo:hi]+w[lo:]):
                        assert not scan(v, k, c, c)[0]
                        edits += 1
            start += c*len(group)*width
    return exhaustive, edits


def check_full():
    # Use the actual constant in the proof, including a strict improvement.
    for k, t in ((0, 2), (1, 1)):
        d, b = k+2, k+2
        c = (16*b)**d
        w = encode(t, k, c, c)
        assert len(w) == length(t, k, c, c)
        assert scan(w, k, c, c, check_cap=True) == (True, b*(2*t+2))
        for bad in (w[:c-1], w[:c+1], w[:c+2*b-1], w+'0', w[:-1],
                    w[:c] + '1'*(2*b) + w[c+2*b:]):
            assert not scan(bad, k, c, c, check_cap=True)[0]
        print(f'd={d} full t={t} length={len(w)} peak={b*(2*t+2)}')
    # Negative control. Keep the long header, require just one cycle.
    c = (16*3)**3
    short = encode(1, 1, 1, c)
    assert len(short) < length(0, 1, c, c)
    assert scan(short, 1, 1, c, check_cap=True) == (True, 12)
    assert not scan(short, 1, c, c, check_cap=True)[0]
    print(f'one-cycle attack length={len(short)} zero-step cutoff={length(0, 1, c, c)}')


def check_timer():
    """Tick the reverse reduction's multitape clock, including the rewind."""
    cases = 0
    for a, depth in product((1, 3), range(5)):
        previous = 0
        for m in range(10):
            tape = '<' + '1'*m + '>'
            heads = [0]*depth
            ticks = 1 + m + 1  # left marker, stream, right marker
            pos = len(tape)-1
            while tape[pos] != '<':
                pos -= 1
                ticks += 1
            ticks += 1  # enter simulation

            def timer(j):
                nonlocal ticks
                if j == 0:
                    ticks += a
                    return
                i = j-1
                assert heads[i] == 0
                while True:
                    timer(j-1)
                    ticks += 1
                    if tape[heads[i]] == '>':
                        break
                    heads[i] += 1
                while tape[heads[i]] != '<':
                    heads[i] -= 1
                    ticks += 1
                ticks += 1

            timer(depth)
            ticks += 1  # release the saved answer
            r = m+2
            # Independent expanded polynomial for the nested loops.
            budget = a*r**depth + 2*sum(r**j for j in range(1, depth+1))
            assert ticks == 2*r + budget + 1 and ticks > previous and not any(heads)
            previous = ticks
            cases += 1
    return cases


if __name__ == '__main__':
    print('carry transitions', check_carries())
    print('exhaustive words and hostile edits', check_small())
    check_full()
    print('reverse timer cases', check_timer())
