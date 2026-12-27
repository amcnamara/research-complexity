"""Two finite controls. The simulator owns the heads, input and blank tape.
The transition sees only its state and the pair of scanned symbols.
"""
from functools import cache
from itertools import product
from random import Random

END, LEFT, RIGHT = 2, 'L', 'R'


@cache
def transitions(state, bit, cell):
    """Each option is (next control, new work symbol, input step, work step)."""
    def step(q, advance=0, move=0, write=cell):
        return ((q, write, advance, move),)

    def halt(answer=False):
        return step(('halt', bool(answer)))

    tag = state[0]
    if tag == 'start':
        return step(('ones', state[1], False, False), move=1, write=LEFT)
    if tag == 'ones':
        _, early, any_pair, half = state
        if bit == END:
            return halt()
        if bit == 0:
            if half or not any_pair:
                return halt()
            return step(('rewind', ('select', early)), 1, -1, RIGHT)
        if half:
            return step(('ones', early, True, False), 1, 1, (0, 0))
        return step(('ones', early, any_pair, True), 1)
    if tag == 'rewind':
        if cell == LEFT:
            return step(state[1], move=1)
        return step(state, move=-1)
    if tag == 'select':
        if state[1]:
            return halt() if bit == END else step(('x0', True, bit, 0), 1)
        # Exactly one branching transition after a valid header.
        return tuple((('x0', False, b, 0), cell, 0, 0) for b in (0, 1))
    if tag == 'finish':
        return halt(bit == END and state[1])
    _, early, b, parity = state
    if cell == RIGHT:
        if tag in ('x0', 'x1') or (tag == 'y0' and b == 0):
            following = {'x0': 'x1', 'x1': 'y0', 'y0': 'y1'}[tag]
            return step(('rewind', (following, early, b, parity)), move=-1)
        assert (b == 0 and tag == 'y1') or (b == 1 and tag == 'y0')
        if early:
            return halt(bit == END and parity)
        return halt() if bit != b else step(('finish', parity), 1)
    if bit == END:
        return halt()
    lo, hi = cell
    if tag == 'x0':
        return step(state, 1, 1, (bit, hi))
    if tag == 'x1':
        return step(state, 1, 1, (lo, bit))
    if tag == 'y0':
        return step(('y1' if b else 'y0', early, b, parity ^ (lo & bit)), 1, 1-b)
    assert tag == 'y1'
    return step(('y0' if b else 'y1', early, b, parity ^ (hi & bit)), 1, 1)


def run(word, guess=None):
    """None selects the early format. A bit chooses the sole branch when present."""
    state = ('start', guess is None)
    tape = {}
    head = cursor = elapsed = moves = choices = 0
    while state[0] != 'halt':
        bit = word[cursor] if cursor < len(word) else END
        options = transitions(state, bit, tape.get(head))
        if len(options) == 2:
            assert choices == 0 and guess in (0, 1)
            choices += 1
            event = options[guess]
        else:
            event, = options
        state, tape[head], advance, motion = event
        assert advance in (0, 1) and motion in (-1, 0, 1)
        assert bit != END or not advance
        cursor += advance
        head += motion
        elapsed += 1
        moves += abs(motion)
        # These measurements and the end test belong only to the harness.
        assert moves <= elapsed <= 3*len(word)+12
    return state[1], elapsed, moves, choices


def specification(word, early):
    m = word.find(b'\x00')
    if m < 2 or m % 2 or len(word) != 3*m+2:
        return False, None
    b = word[m+1] if early else word[-1]
    start = m+1+int(early)
    x = word[start:start+m]
    y = word[start+m:start+2*m]
    def target(i):
        return 2*(i % (m//2)) + (2*i)//m if b else i
    return bool(sum(u*y[target(i)] for i, u in enumerate(x)) % 2), b


def test():
    stats = [0]*4
    def check(word):
        yes, _ = specification(word, True)
        late, b = specification(word, False)
        for guess, expected in ((None, yes), (0, late and b == 0), (1, late and b == 1)):
            answer, steps, moves, branches = run(word, guess)
            assert answer == expected
            m = word.find(b'\x00')
            assert branches == int(guess is not None and m >= 2 and m % 2 == 0)
            stats[0] += 1
            stats[1] += answer
            stats[2] = max(stats[2], steps-3*len(word))
            stats[3] = max(stats[3], moves)
    short = valid = long = 0
    for n in range(17):
        for w in product((0, 1), repeat=n):
            check(bytes(w))
            short += 1
    for m in (2, 4, 6, 8):
        # All 2m+1-bit tails cover both placements of the selector.
        header = bytes([1])*m+b'\x00'
        for w in product((0, 1), repeat=2*m+1):
            check(header+bytes(w))
            valid += 1
    rng = Random(601)
    for m in (10, 14, 16, 30, 32, 34, 126, 128, 130, 1024):
        header = bytes([1])*m+b'\x00'
        for _ in range(3):
            w = header+bytes(rng.randrange(2) for _ in range(2*m+1))
            for size in (m-1, m, m+1, m+2, 2*m, 3*m, 3*m+1, len(w), len(w)+1):
                check((w+b'\x01')[:size])
                long += 1
    print('all short words, all valid tails, longer cases', short, valid, long)
    print('executions, accepts, max time minus 3N, max moves', *stats)


if __name__ == '__main__':
    test()
