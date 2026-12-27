"""Independent two-track hostile history checks. Run with python3 trace.py."""

from math import isqrt

B = 7
DELIM = 127
PUSH, INK, OUT, TEST, STOP = range(5)
ZERO = (0, 0)
BLANK = (ZERO, ZERO)  # contents, marker bits
# In state q either push the frontiers farther apart, or choose INK or OUT.
# The latter two enter a test state. Only TEST can lead to the final state.
MOVES = ((-1, 1), ZERO, (-1, 1), (1, -1))
WRITES = (ZERO, (1, 1), ZERO, ZERO)
NEXT = ((PUSH, INK, OUT), (TEST,), (TEST,), (STOP,))


class Invalid(Exception):
    pass


def require(test):
    if not test:
        raise Invalid


def cell(code):
    require(0 <= code < 80)
    tag = code >> 4
    bits = tuple((code >> j) & 1 for j in (3, 2, 1, 0))
    return tag, (bits[:2], bits[2:])


class Input:
    """Position and peak are external instrumentation. The control sees only
    fixed-size blocks and the front endmarker. Positions start at marker 0.
    """

    def __init__(self, word):
        self.word = '<' + word + '>'
        self.rear = self.front = self.peak = 0
        self.front = self.rear = 1  # joint move off left marker

    def end(self):
        return self.word[self.front] == '>'

    def block(self, joint=False):
        old = new = 0
        for _ in range(B):
            require(not self.end())
            new = 2 * new + int(self.word[self.front])
            if joint:
                old = 2 * old + int(self.word[self.rear])
            self.front += 1
            self.rear += int(joint)
            self.peak = max(self.peak, self.front - self.rear)
        return old, new


def verify(stream, target, start=(PUSH, INK, OUT)):
    """All data retained by the controller take values in fixed finite sets."""
    step, initial = cell(stream.block()[1])
    require(step in start and initial == (ZERO, (1, 1)))
    require(stream.block()[1] == DELIM)
    while step != STOP:
        scanned = target if step == TEST else ZERO
        move = MOVES[step]
        seen = [False, False]
        next_step, new = cell(stream.block()[1])
        require(next_step in NEXT[step])
        prev = BLANK
        old = BLANK
        # New currently represents the extra left cell. At every iteration
        # the rear supplies the right neighbor of the current old column.
        while True:
            a, b = stream.block(joint=True)
            tag, following = cell(b)
            require(tag == next_step)
            if a == DELIM:
                right = BLANK
            else:
                tag, right = cell(a)
                require(tag == step)
            for j in (0, 1):
                marked = old[1][j]
                if marked:
                    require(not seen[j] and old[0][j] == scanned[j])
                    seen[j] = True
                symbol = WRITES[step][j] if marked else old[0][j]
                require(new[0][j] == symbol)
                require(new[1][j] == (prev, old, right)[1 - move[j]][1][j])
            if a == DELIM:
                # Here following is the extra right cell.
                require(all(seen) and following[0] == ZERO)
                for j in (0, 1):
                    require(following[1][j] == (move[j] == 1 and old[1][j]))
                break
            prev, old, new = old, right, following
        require(stream.block()[1] == DELIM)
        step = next_step
    require(stream.end())


def run(word, target, **kwargs):
    stream = Input(word)
    try:
        verify(stream, target, **kwargs)
    except Invalid:
        return None
    assert stream.front == len(word) + 1
    return stream.peak


def encode(tag, contents, markers):
    code = tag
    for bit in contents + markers:
        code = 2 * code + bit
    return code


def binary(codes):
    return ''.join(format(code, '07b') for code in codes)


def history(growth, choices, label):
    """Generate fixtures by absolute coordinates. Unequal choices deliberately
    splice the two tracks, with the label function supplying the claimed action.
    """
    heads = [0, 0]
    tapes = [{}, {}]
    rows = []
    for i in range(growth + 3):
        if i < growth:
            actions = (PUSH, PUSH)
        elif i == growth:
            actions = choices
        elif i == growth + 1:
            actions = (TEST, TEST)
        else:
            actions = (STOP, STOP)
        row = []
        for x in range(-i, i + 1):
            tag = label(x) if i == growth else actions[0]
            row.append(encode(tag, tuple(t.get(x, 0) for t in tapes),
                              tuple(int(h == x) for h in heads)))
        rows.append(row + [DELIM])
        if actions[0] != STOP:
            for j, act in enumerate(actions):
                tapes[j][heads[j]] = WRITES[act][j]
                heads[j] += MOVES[act][j]
    return binary(sum(rows, []))


def projection(word, j):
    # Erase transition names. Retain the symbol and head bit of one tape.
    result = []
    for i in range(0, len(word), B):
        block = int(word[i:i+B], 2)
        if block == DELIM:
            result.append(None)
        else:
            _, (symbols, marks) = cell(block)
            result.append((symbols[j], marks[j]))
    return result


def check(word, target, t, **kwargs):
    peak = run(word, target, **kwargs)
    assert len(word) == B * (t + 1) * (t + 2)
    assert peak == 2 * B * (t + 1)
    assert peak <= B * (2*t + 8) <= 10 * B * (isqrt(len(word)) + 1)


def main():
    # Two separate starts check zero and one transition.
    initial = (ZERO, (1, 1))
    end = binary([encode(STOP, *initial), DELIM])
    check(end, ZERO, 0, start=(STOP,))
    one = binary([encode(TEST, *initial), DELIM,
                  encode(STOP, ZERO, (0, 1)), encode(STOP, *BLANK),
                  encode(STOP, ZERO, (1, 0)), DELIM])
    check(one, ZERO, 1, start=(TEST,))
    good = bad = hybrids = 0
    for g in (0, 1, 2, 4, 8, 32):
        tracks = []
        for j, (act, target) in enumerate(((INK, (1, 1)), (OUT, ZERO))):
            word = history(g, (act, act), lambda x: act)
            check(word, target, g + 2)
            tracks.append(projection(word, j))
            good += 1
            assert run(word, (1, 0)) is None
            if g <= 2:
                for k in range(len(word)):
                    flipped = word[:k] + str(1 - int(word[k])) + word[k+1:]
                    assert run(flipped, target) is None
                    assert run(word[:k], target) is None
                    bad += 2
                for extra in ('0', '1', binary([DELIM]), end):
                    assert run(word + extra, target) is None
                    bad += 1
                for i in range(0, len(word), B):
                    assert run(word[:i] + word[i+B:], target) is None
                    assert run(word[:i] + binary([DELIM]) + word[i:], target) is None
                    bad += 2
        for label in (lambda x: INK, lambda x: OUT, lambda x: INK if x <= 0 else OUT):
            fake = history(g, (INK, OUT), label)
            assert [projection(fake, j) for j in (0, 1)] == tracks
            assert run(fake, (1, 0)) is None
            hybrids += 1
    print(good + 2, 'valid traces including zero and one step')
    print(hybrids, 'hybrid tests rejected,', good, 'wrong read tuples rejected')
    print(bad, 'flips, strict prefixes, suffixes or block edits rejected')


if __name__ == '__main__':
    main()
