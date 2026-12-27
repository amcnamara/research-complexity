"""Finite replay of the alternating language. Run python3 -B scan.py."""
from itertools import product


def transition(state, bit, cell):
    """Return new control, symbol, work displacement, input advance."""
    # '$' is EOF. The work alphabet is '_<>01'.
    if state == 'init':
        return 'first', '<', 1, 0
    if state == 'reject':
        return ('no', cell, 0, 0) if bit == '$' else ('reject', cell, 0, 1)
    if state in ('first', 'header'):
        if bit == '$':
            return 'no', cell, 0, 0
        if bit == '1':
            return 'header', cell, 1, 1
        if state == 'first':
            return 'reject', cell, 0, 1
        return 'rewind', '>', -1, 1
    if state == 'rewind':
        if cell == '<':
            return (0, 1, True), cell, 1, 0
        return 'rewind', cell, -1, 0
    blocks, direction, fresh = state
    if cell in '<>':  # Even if the head is already on EOF.
        assert not fresh
        return (min(3, blocks + 1), -direction, True), cell, -direction, 0
    if bit == '$':
        return ('yes' if fresh and blocks == 3 else 'no'), cell, 0, 0
    if blocks and bit != cell:
        return 'reject', cell, 0, 1
    return (blocks, direction, False), bit, direction, 1


def run(word):
    tape = {}
    h = p = bounces = 0
    state = 'init'
    for steps in range(1, 2 * len(word) + 3):
        bit = word[p] if p < len(word) else '$'
        old = tape.get(h, '_')
        state, written, move, advance = transition(state, bit, old)
        if old in '01':
            assert old == written
        if old in '<>' and isinstance(state, tuple) and state[0] > 0:
            bounces += 1
        tape[h] = written
        h += move
        p += advance
        if state in ('yes', 'no'):
            assert bit == '$' and p == len(word)
            m = word.find('0')
            assert steps == len(word) + 2 + (m + 1 if m > 0 else 0) + bounces
            return state == 'yes'
    raise AssertionError(('over budget', word))


def strings(m):
    return map(''.join, product('01', repeat=m))


def accepted(m, k):
    for x in strings(m):
        yield '1' * m + '0' + ((x + x[::-1]) * ((k + 1) // 2))[:k * m]


def main():
    # Generate the YES list before running the machine, with no parser in common.
    bound = 16
    legal = {w for m in range(1, bound + 1)
             for k in range(3, (bound - m - 1) // m + 1)
             for w in accepted(m, k)}
    short = 0
    for n in range(bound + 1):
        for w in strings(n):
            assert run(w) == (w in legal), w
            short += 1
    cuts = splices = 0
    for m in range(1, 6):
        for k in range(3, 7):
            words = list(accepted(m, k))
            for j in range(k * m + 1):
                rows = {}
                i = m + 1 + j
                for w in words:
                    rows.setdefault(w[:i], set()).add(w[i:])
                assert len(set(map(frozenset, rows.values()))) == 2 ** min(j, m, k*m - j)
                if m <= j <= (k-1)*m:
                    assert len(rows) == 2**m and all(len(r) == 1 for r in rows.values())
                    for w in words:
                        for v in words:
                            assert run(w[:i] + v[i:]) == (w == v)
                            splices += 1
                cuts += 1
    print(f'{short} words through {bound} bits, {cuts} cuts, {splices} interior splices')


if __name__ == '__main__':
    main()
