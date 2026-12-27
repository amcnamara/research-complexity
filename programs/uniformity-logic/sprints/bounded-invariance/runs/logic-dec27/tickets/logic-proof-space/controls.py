"""Finite trace checks for proof.md. No proof search or formula solving."""

from itertools import product


def legal_trace(events, width):
    """Specification on a supplied trace, with a global dictionary."""
    known, high = {}, 0
    for address, bit in events:
        high = max(high, address)
        if high - address >= width or known.setdefault(address, bit) != bit:
            return False
    return True


def rolling_trace(events, width):
    """The same supplied bits, checked at offsets behind the maximum."""
    high = 0
    window = [None] * width
    for address, bit in events:
        if address > high:
            shift = min(address - high, width)
            window = [None] * shift + window[:width - shift]
            high = address
        offset = high - address
        if offset >= width or window[offset] not in (None, bit):
            return False
        window[offset] = bit
    return True


def traces():
    checked = 0
    alphabet = list(product(range(4), range(2)))
    for size in range(6):
        for events in product(alphabet, repeat=size):
            for width in range(1, 4):
                assert rolling_trace(events, width) == legal_trace(events, width)
                checked += 1
    # A reread within the window must agree, even at arbitrarily large offsets.
    for start in (0, 2**80):
        assert rolling_trace([(start, 0), (start+3, 1), (start, 0)], 4)
        assert not rolling_trace([(start, 0), (start+3, 1), (start, 1)], 4)
        assert not rolling_trace([(start, 0), (start+4, 1), (start, 0)], 4)
    # The first bit at both ends of a round trip on the proof.
    n = 4096
    trip = [(i, i % 2) for i in range(n)]
    trip += trip[-2::-1]
    forged = trip[:-1] + [(0, 1)]
    assert forged[0][1] != forged[-1][1]
    assert not rolling_trace(forged, n)
    assert rolling_trace(trip, n)
    assert not rolling_trace(trip, (n+1).bit_length()**2)
    # Independent guesses can make X and its negation look simultaneously true.
    assert not rolling_trace([(0, 1), (0, 0)], 1)
    return checked


def overflow(digits, e):
    """Simulate complete sweeps including the final return and halt."""
    tape = [0] * digits
    cost = 0
    while True:
        carry = 1
        for i in range(digits):
            carry, tape[i] = divmod(tape[i] + carry, 2**e)
            cost += 1
        cost += digits + 1  # from delimiter to origin, then stationary control
        if carry:
            assert not any(tape)
            return cost


def clock():
    for length in range(1, 9):
        for e in (1, 2):
            assert overflow(length, e) == (2*length+1) * 2**(e*length)
    # Sample prefix convention. Mark digit and delimiter, return, choose stop.
    prefix = 3
    times = []
    for m in range(1025):
        v = m + 1
        length = v.bit_length()
        final = prefix + (2*length + 1) * 2**(2*length)
        assert final >= m
        assert (final+1).bit_length() >= length
        assert not times or final > times[-1]
        times.append(final)
        # Continue instead. One choice step, carry through the trailing ones,
        # write the first zero as one, extend delimiter on overflow and return.
        carry_len = (v ^ (v+1)).bit_length() - 1
        prefix += 1 + 2*carry_len + 1 + 2*(carry_len == length)
    for failure in range(len(times)):
        # A length-only producer with its only false output at this length.
        for n in (0, max(0, failure-1), failure, min(failure+1, 1024), 1024):
            assert (times[failure] <= times[n]) == (failure <= n)
    return len(times)


def space(t):
    return (t+1).bit_length()**2


def rows():
    # Move right throughout, accept and halt at 25. Later query cannot pad it.
    assert space(0) == 1
    assert space(25) == 25 < 26 <= space(31) == 36
    # A different machine moving right for 31 steps DOES fit at acceptance.
    assert 32 <= space(31)
    # A joint transition, not an independent choice of writes for each tape.
    writes = {(0, 0), (1, 1)}
    splice = (0, 1)
    assert all(any(step[i] == splice[i] for step in writes) for i in range(2))
    assert splice not in writes
    # Stress name order by printing the largest then smallest address per block.
    count = 0
    for t in range(129):
        width = 7 * space(t)
        trace = []
        for i in range(t+1):
            high = (min(i+1, t)+1)*width - 1
            trace += [(high, 1), (i*width, 0)]
        assert rolling_trace(trace, 2*width)
        if t:
            assert not rolling_trace(trace, 2*width-1)
        count += 1
    return count


def decisions():
    """Toy stages with given hits, delayed discoveries and exact string checks."""
    count = 0
    for first in (None, 0, 1, 7, 30):
        for n in range(33):
            def matches(t, s):
                # Incorrect programs can produce a different true statement.
                # The correct code is at index 4 and halts within (t+1)^2.
                wrong = ("other", t)
                correct = ("goal", t)
                output = correct if s > 4 and s >= (t+1)**2 and first != t else wrong
                return output == correct

            delay = 3*(first+1) if first is not None else None
            limit = delay if delay is not None else 5 + (n+1)**2
            for s in range(limit+1):
                if delay is not None and s >= delay:
                    answer = first <= n
                    break
                if all(matches(t, s) for t in range(n+1)):
                    answer = False
                    break
            else:
                raise AssertionError("stage bound exhausted")
            assert answer == (first is not None and first <= n)
            count += 1
    return count


if __name__ == "__main__":
    print("address traces", traces())
    print("strict clock and late-error lengths", clock())
    print("row schedules", rows())
    print("toy stage decisions", decisions())
