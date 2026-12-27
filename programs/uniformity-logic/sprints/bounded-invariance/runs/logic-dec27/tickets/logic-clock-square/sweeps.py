"""Count every transition of the binary blank-tape timer in transfer.md.
The test procedure is abstract. It can latch success only in the first stage.
"""


def length_map(m, d):
    h = (m+1).bit_length()
    return 2*h + 3 + (2*h + 2) * (2**(d*h) + m+1)


def run(seed, d, success_tick=None):
    """One branch, with seed supplied low digit first. The left marker
    occupies 0. Each digit carries [first, power field, countdown bit].
    Indices, totals, expected ticks and assertions are observer data.
    """
    # Write the two identical strings, each carrying one copy of m+1.
    timer, data = ["L"], ["L"]
    pos = ticks = 1
    for bit in seed:
        assert bit in (0, 1)
        timer.append([len(timer) == 1, 0, bit])
        data.append(bit)
        pos += 1
        ticks += 1
    if not seed or seed[-1] == 0:
        return None
    timer.append("R")
    data.append("R")
    pos -= 1
    ticks += 1
    while timer[pos] != "L":
        pos -= 1
        ticks += 1
    ticks += 1  # stay on L to launch both procedures
    h = len(seed)
    assert ticks == 2*h + 3
    m = int("".join(map(str, reversed(seed))), 2) - 1
    radix = 2**d
    stage, signal = 1, False
    elapsed = sweeps = 0

    def tick():
        nonlocal elapsed, ticks, signal
        ticks += 1
        if stage == 1:
            elapsed += 1
            signal |= elapsed == success_tick

    while True:
        assert pos == 0 and timer[pos] == "L"
        pos += 1
        tick()
        carry = 1
        nonzero = False
        while timer[pos] != "R":
            cell = timer[pos]
            if stage == 1:
                carry, cell[1] = divmod(cell[1] + carry, radix)
            else:
                a = cell[2] - carry
                carry, cell[2] = int(a < 0), a % 2
                nonzero |= bool(cell[2])
            pos += 1
            tick()
        if stage == 2:
            assert not carry
        done = bool(carry) if stage == 1 else not nonzero
        pos -= 1
        tick()
        while True:
            first = timer[pos][0]
            pos -= 1
            tick()
            if first:
                break
        sweeps += 1
        assert ticks == 2*h+3 + sweeps*(2*h+2)
        assert pos == 0
        if done and stage == 1:
            assert sweeps == radix**h
            assert all(c[1] == 0 for c in timer[1:-1])
            stage = 2
        elif done:
            assert sweeps == radix**h + m+1
            assert [a[2] for a in timer[1:-1]] == [0]*h
            assert data[1:-1] == list(seed)
            return ticks, signal, len(timer)


def main():
    cases = 0
    steps = 0
    for d, limit in ((1, 128), (2, 32), (3, 8), (4, 4)):
        previous = 0
        for m in range(limit):
            seed = tuple(map(int, bin(m+1)[:1:-1]))
            h = len(seed)
            first = (2*h+2)*2**(d*h)
            predicted = length_map(m, d)
            assert previous < predicted and predicted >= m
            previous = predicted
            assert run(seed+(0,), d) is None
            for when, accept in ((None, False), (1, True), (first-1, True),
                                 (first, True), (first+1, False)):
                ticks, signal, width = run(seed, d, when)
                assert ticks == predicted and signal == accept
                assert width == h+2 <= 3*(ticks+1).bit_length()**2
                cases += 1
                steps += ticks
    assert run((), 1) is None
    print(cases, "timer branches,", steps, "transitions")
    larger = 0
    for d in (1, 2, 3, 11, 64):
        for h in range(1, 129):
            for m in (2**(h-1)-1, 2**h-2):
                assert length_map(m, d) < length_map(m+1, d)
                assert (m+2)**d <= 2**(d*h) <= (2*(m+1))**d
                larger += 1
    print(larger, "endpoint comparisons including repeats")


if __name__ == "__main__":
    assert __debug__
    main()
