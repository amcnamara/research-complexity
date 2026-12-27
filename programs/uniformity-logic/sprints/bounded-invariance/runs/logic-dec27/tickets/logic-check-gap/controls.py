"""Finite structural controls for one-way two-head separation."""

from collections import deque
from itertools import product
from random import Random

LEFT, RIGHT = '<', '>'
ACCEPT, REJECT = 'accept', 'reject'


def run(step, word, horizon):
    """Concrete run with absolute positions, clamping and a rejection on repeat."""
    tape = LEFT + word + RIGHT
    seen, first = set(), {}
    state = a = b = 0
    for tick in range(horizon + 1):
        first.setdefault(abs(a - b), tick)
        if state in (ACCEPT, REJECT) or (state, a, b) in seen:
            return first, tick if state == ACCEPT else None
        seen.add((state, a, b))
        if tick < horizon:
            state, da, db = step(state, tape[a], tape[b])
            a = min(a + da, len(tape) - 1)
            b = min(b + db, len(tape) - 1)
    return first, None


def children(step, state, delta, text):
    """Delta is the signed distance of the second head from the first."""
    a, b = max(-delta, 0), max(delta, 0)
    state, da, db = step(state, text[a], text[b])
    a += da if text[a] != RIGHT else 0
    b += db if text[b] != RIGHT else 0
    for extra in ('01' + RIGHT if max(a, b) == len(text) else ('',)):
        yield state, b - a, (text + extra)[min(a, b):]


def windows(step, horizon=None):
    """Expose the first arrival to each interval type. No lag bound supplied."""
    start = (0, 0, LEFT)
    todo = deque([(start, 0)])
    seen, first, accepted = {start}, {}, None
    while todo:
        node, tick = todo.popleft()
        state, delta, _ = node
        first.setdefault(abs(delta), tick)
        if state == ACCEPT and accepted is None:
            accepted = tick
        if state in (ACCEPT, REJECT) or tick == horizon:
            continue
        for dest in children(step, *node):
            if dest not in seen:
                seen.add(dest)
                todo.append((dest, tick + 1))
    return first, accepted


def compare(step, horizon):
    first, accepted = {}, None
    for size in range(horizon + 1):
        for bits in product('01', repeat=size):
            hits, accept = run(step, ''.join(bits), horizon)
            for gap, tick in hits.items():
                first[gap] = min(first.get(gap, tick), tick)
            if accept is not None and (accepted is None or accept < accepted):
                accepted = accept
    assert windows(step, horizon) == (first, accepted)


def counter(width, terminal):
    """Force zero then all successive little-endian blocks ending in zero.
    The width and offset are part of finite control, different at each width.
    """
    def step(state, old, new):
        if state == 0:
            return ('init', 0, 0), 1, 1
        mode, i, carry = state
        if mode == 'init':
            if new != '0':
                return REJECT, 0, 0
            nxt = ('init', i + 1, 0) if i + 1 < width else ('count', 0, 1)
            return nxt, 0, 1
        if old not in '01' or new != str(int(old) ^ carry):
            return REJECT, 0, 0
        carry &= int(old)
        if i + 1 == width:
            if carry:
                return terminal, 0, 1
            return ('count', 0, 1), 1, 1
        return ('count', i + 1, carry), 1, 1

    return step


def main():
    for width in range(1, 9):
        word = ''.join(f'{i:0{width}b}'[::-1] for i in range(2**width)) + '0' * width
        time = 1 + width + width * 2**width
        for halt in (ACCEPT, REJECT):
            device = counter(width, halt)
            hits, accept = windows(device)
            assert (hits, accept) == run(device, word, time)
            assert hits[width + 1] == time and max(hits) == width + 1
            assert accept == (time if halt == ACCEPT else None)
            assert width + 1 not in run(device, word[:-1], time)[0]
    print('16 bounded counter controls passed, including a rejecting final move')

    # A coincidence followed by a change of leader, a stall, and a loop
    # that requests a move at the right end, where the move is clamped.
    turn = [(1, 1, 0), (2, 0, 1), (3, 0, 1), (ACCEPT, 0, 1)]
    cases = [lambda s, x, y: turn[s], lambda s, x, y: (0, 0, 0),
             lambda s, x, y: (0, 0, 1)]
    rng = Random(1701)
    for _ in range(96):
        table = {key: (rng.choice([0, 1, 2, ACCEPT, REJECT]),
                       rng.randrange(2), rng.randrange(2))
                 for key in product(range(3), '<01>', '<01>')}
        cases.append(lambda s, x, y, table=table: table[s, x, y])
    for step in cases:
        compare(step, 9)
    print(len(cases), 'machines agreed through nine instructions on all words through length nine')


if __name__ == '__main__':
    main()
