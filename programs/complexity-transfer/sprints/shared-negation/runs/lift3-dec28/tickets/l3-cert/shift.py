"""Finite controls for adding a coarse count to ordered prefix segments."""

from itertools import product


def segments(signs):
    # Code 1 for a required negative, 2 for positive, 3 for both.
    starts = [0]
    pivot = []
    for p, sign in enumerate(signs):
        if sign & 1 and len(pivot) == len(starts):
            starts.append(p)
        if sign & 2 and len(pivot) < len(starts):
            pivot.append(p)
    if len(pivot) < len(starts):
        pivot.append(len(signs) - 1)
    return starts, pivot


def crossed(t, p, xs, cuts, tail, corrupt):
    # Phi(d) uses the last cut at most d, false if absent.
    def phi(d):
        return next((x for c, x in zip(cuts[::-1], xs[::-1]) if c <= d), False)

    flags = [True]
    pairs = []
    exact = True
    for i in reversed(range(t)):
        supply = any(f and phi(((2 * j + 1) << i) - 1)
                     for j, f in enumerate(flags))
        actual = bool((p if exact else corrupt) >> i & 1)
        flags = [f and bit for f in flags for bit in (supply, actual)]
        pairs.append((actual, supply))
        exact &= actual != supply
    value = phi((1 << t) - 1) if tail is None else (tail if exact else not tail)
    for a, b in pairs[::-1]:
        value = a and b or (a or b) and value
    return value, exact


def lookup(r, a, q):
    size = 1 << r
    table = {i: q >= i for i in range(1 - size, size)}
    for j in range(r):
        table = {i: table.get(i + (a & (1 << j)), False) for i in table}
    answer = [table[-i] for i in range(size)]
    assert answer == [q >= a - i for i in range(size)]
    return answer


def replay():
    words = probes = mismatches = reduced = 0
    for t in (1, 2, 3):
        n = 1 << t
        # All tables through four labels, then up to three occupied labels.
        for signs in product(range(4), repeat=n):
            if n == 8 and sum(bool(x) for x in signs) > 3:
                continue
            if not any(signs):
                continue
            starts, pivot = segments(signs)
            size = len(starts)
            for r in {max(1, (size - 1).bit_length()), t, t + 1}:
                capacity = 1 << r
                h = capacity - size + 1
                reduced += r < t
                for p, sign in enumerate(signs):
                    if not sign:
                        continue
                    index = sum(c <= p for c in starts) - 1
                    for q in {0, h // 2, h - 1}:
                        target = index + q
                        a = 0
                        for j in reversed(range(r)):
                            trial = a + (1 << j)
                            xs = lookup(r, trial, q)[:size]
                            for noise in (0, n - 1):
                                win, _ = crossed(t, p, xs, starts, None, noise)
                                assert win == (target >= trial)
                                probes += 1
                            if win:
                                a = trial
                        assert a == target
                        xs = lookup(r, a, q)[:size]
                        for bit in (0, 1):
                            if not sign & (1 << bit):
                                continue
                            for noise in (0, n - 1):
                                out, same = crossed(t, p, xs, pivot, bool(bit), noise)
                                assert same == (p == pivot[index])
                                assert out == bit
                                mismatches += not same
                                words += 1
    assert mismatches and reduced
    print("digit probes, signed outputs, mismatches, shorter schedules",
          probes, words, mismatches, reduced)


def spacing():
    tested = 0
    for ports in range(2, 65):
        for slots in range(1, 2 * ports + 1):
            width = ports // slots + 1
            assert ports // width < slots
            for h in range(ports):
                b = max(1, (h + 1) // width)
                assert (h + 1) <= 2 * b * width
                for start in range(h + 1, ports + 1):
                    loss = start // width - (start - h - 1) // width
                    assert max(1, loss) >= b
                    assert h + 1 < (loss + 1) * width
                    tested += 1
    print("coarse weight drops", tested)


if __name__ == "__main__":
    replay()
    spacing()
