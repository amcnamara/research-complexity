"""Compare exact numbers of eligible words, including unseen suffixes."""
from functools import cache
from itertools import product
from random import Random

YES, NO = -1, -2


def literal(table, bits):
    tape = '<' + bits + '>'
    q = i = j = peak = 0
    seen = set()
    while q >= 0:
        if (q, i, j) in seen:
            return None
        seen.add((q, i, j))
        q, a, b = table[q, tape[i], tape[j]]
        i = min(len(tape) - 1, i+a)
        j = min(len(tape) - 1, j+b)
        peak = max(peak, abs(i-j))
    return peak if q == YES else None


def count(table, m, bound):
    """Branch only on first exposure of a bit. Sum over unseen completions."""
    @cache
    def walk(q, i, j, cells):
        if abs(i-j) > bound:
            return 0
        lo, hi = min(i, j), max(i, j)
        # Remove in-place steps, including clipped moves, before recursing.
        stationary = set()
        while q >= 0:
            if q in stationary:
                return 0
            stationary.add(q)
            q, a, b = table[q, cells[i-lo], cells[j-lo]]
            x = i + int(a and i <= m)
            y = j + int(b and j <= m)
            if (i, j) != (x, y):
                break
        else:
            return (1 << max(0, m-hi)) if q == YES else 0
        new = ('',)
        if max(x, y) > hi:
            new = ('0', '1') if hi < m else ('>',)
        return sum(walk(q, x, y, (cells + bit)[min(x, y)-lo:]) for bit in new)
    return walk(0, 0, 0, '<')


def machine(states):
    return {key: (NO, 0, 0) for key in product(range(states), '<01>', '<01>')}


def examples():
    # Peak four. Only length six accepts, with a final gap of zero.
    exact = machine(8)
    for q, a, b in exact:
        if q < 7 and a != '>':
            exact[q, a, b] = (q+1, 1, int(q >= 4))
        if q == 7 and a == '>':
            exact[q, a, b] = (YES, 0, 0) if b == '>' else (7, 1, 1)
    assert count(exact, 6, 4) == 64
    assert not any(count(exact, m, (m+1).bit_length()) for m in range(8))

    # Four zeros suffice for raw acceptance. Coefficient one first works
    # at length seven. The last advance is also the accepting instruction.
    tail = machine(5)
    tail[0, '<', '<'] = (1, 1, 1)
    for q in range(1, 5):
        tail[q, '0', '0'] = (q+1 if q < 4 else YES, 1, 0)
    assert count(tail, 4, 4) == 1
    for m in range(12):
        assert count(tail, m, (m+1).bit_length()) == (0 if m < 7 else 2**(m-4))

    # Move together, change leader, and require the old bit upon a reread.
    turn = machine(5)
    turn[0, '<', '<'] = (1, 1, 1)
    turn[1, '1', '1'] = (2, 1, 0)
    turn[2, '0', '1'] = (3, 0, 1)
    turn[3, '0', '0'] = (4, 0, 1)
    turn[4, '0', '>'] = (YES, 0, 0)
    assert count(turn, 2, 1) == 1
    # The first bit is now strictly inside the interval for two steps.
    # A fresh guess upon moving the second head to it gives a false positive.
    conflict = machine(5)
    conflict[0, '<', '<'] = (1, 1, 0)
    conflict[1, '0', '<'] = (2, 1, 0)
    conflict[2, '1', '<'] = (3, 1, 0)
    conflict[3, '>', '<'] = (4, 0, 1)
    conflict[4, '>', '1'] = (YES, 0, 0)
    assert count(conflict, 2, 3) == 0
    return [exact, tail, turn, conflict]


def main():
    rng = Random(824)
    machines = examples()
    for _ in range(160):
        t = machine(4)
        for key in t:
            t[key] = (rng.choice([0, 1, 2, 3, YES, NO]), rng.randrange(2), rng.randrange(2))
        machines.append(t)
    trials = words = 0
    for table in machines:
        for m in range(8):
            peaks = [literal(table, ''.join(bits)) for bits in product('01', repeat=m)]
            words += len(peaks)
            for cap in range(m+2):
                assert count(table, m, cap) == sum(p is not None and p <= cap for p in peaks)
                trials += 1
    print(len(machines), "machines,", words, "literal runs,", trials, "exact counts passed")


if __name__ == '__main__':
    assert __debug__
    main()
