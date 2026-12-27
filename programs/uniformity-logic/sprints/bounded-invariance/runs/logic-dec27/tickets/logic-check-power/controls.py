"""Independent bit and row checks for a two-tape machine accepting at 0 and 2.

The generator uses positions and arithmetic. The checker consumes only blocks
and end tests from Tape. A test parameter can shrink the header and cycle count.
"""
from dataclasses import dataclass
from itertools import product

# 0 and 5 are STOP at the initial and forced final states. Each move reads
# two blanks. The two tapes use bits 1 and 2 of the data and head masks.
RULES = {1: (1, (-1, 1)), 2: (2, (1, -1)),
         3: (1, (-1, 1)), 4: (2, (1, -1))}
STOP = {0, 5}


def run(tags):
    """Generate legal projected rows from direct, simultaneous tape updates."""
    tape, heads, rows = {}, [0, 0], []
    for i, tag in enumerate(tags):
        row = []
        for pos in range(-i, i + 1):
            mask = sum(1 << j for j in range(2) if heads[j] == pos)
            row.append((tag, tape.get(pos, 0), mask))
        rows.append(row)
        if tag in STOP:
            break
        write, moves = RULES[tag]
        for j, pos in enumerate(heads):
            bit = 1 << j
            assert not (tape.get(pos, 0) & bit)
            tape[pos] = (tape.get(pos, 0) & ~bit) | (write & bit)
        heads = [p + m for p, m in zip(heads, moves)]
    return rows


def marks(r, k, rank):
    return [sum(1 << u for u in range(k) if rank // r**u % r == col)
            for col in range(r)]


def group(row, k, cycles):
    codes = [1 + 16*t + 4*v + h for t, v, h in row] + [0]
    r, b = len(codes), 7 + k
    cycle = ''.join(format((c << k) | a, f'0{b}b')
                    for rank in range(r**k)
                    for c, a in zip(codes, marks(r, k, rank)))
    return cycle * cycles


def encode(rows, k, cycles):
    return '0' * cycles + ''.join(group(row, k, cycles) for row in rows)


class Bad(Exception):
    pass


def require(ok):
    if not ok:
        raise Bad


@dataclass
class Tape:
    word: str
    b: int
    front: int = 0
    rear: int = 0
    peak: int = 0

    def header(self, count):
        # Both leave the left marker together. A bad header rejects at gap zero.
        require(self.word.startswith('0' * count))
        self.front = self.rear = count

    def read(self, pair=False):
        # Offsets count bits crossed. A full or partial paired read preserves
        # the gap. A leader-only read grows monotonically to its endpoint.
        new = self.word[self.front:self.front + self.b]
        self.front += len(new)
        if pair:
            old = self.word[self.rear:self.rear + len(new)]
            self.rear += len(new)
        self.peak = max(self.peak, self.front - self.rear)
        require(len(new) == self.b)
        if pair:
            return int(old, 2), int(new, 2)
        return int(new, 2)

    def eof(self):
        return self.front == len(self.word)


def predict(mask, last, old, previous, first):
    # last is saved from the validated copy's delimiter.
    short = mask ^ last
    shift = short & -short
    reset = shift - 1 if shift else mask
    return ((old & ~(shift | reset)) | (previous & shift)
            | (reset if first else 0))


def repeat(tape, k, last):
    mask = (1 << k) - 1
    first, previous = True, 0
    while True:
        old, new = tape.read(True)
        require(old >> k == new >> k)
        require(new & mask == predict(mask, last, old & mask, previous, first))
        if old >> k == 0:
            return new & mask
        previous, first = old & mask, False


def cell(code):
    require(1 <= code <= 96)
    return (code - 1) // 16, ((code - 1) // 4) % 4, (code - 1) % 4


def successor(tape, k, tag):
    mask = (1 << k) - 1
    write, moves = RULES[tag]
    first = tape.read()
    newtag = cell(first >> k)[0]
    require(newtag in ((3, 4) if tag in (1, 2) else (5,)))
    seen = 0

    def verify(block, left, middle, right, initial=False):
        nonlocal seen
        t, data, heads = cell(block >> k)
        require(block & mask == (mask if initial else 0))
        require(t == newtag and not (heads & seen))
        seen |= heads
        require(t in STOP or not (data & heads))
        require(data == ((middle[1] & ~middle[2]) | (write & middle[2])))
        for j, move in enumerate(moves):
            source = (left, middle, right)[1 - move]
            require(not ((source[2] ^ heads) & (1 << j)))

    blank = (None, 0, 0)
    left = middle = blank
    pending, initial = first, True
    while True:
        old, new = tape.read(True)
        if old >> k == 0:
            verify(pending, left, middle, blank)
            verify(new, middle, blank, blank)
            require(seen == 3 and tape.read() == 0)
            return newtag
        right = cell(old >> k)
        verify(pending, left, middle, right, initial)
        left, middle, pending, initial = middle, right, new, False


def scan(word, k, cycles):
    """No row width, position, source time or future input length in control."""
    t = Tape(word, 7 + k)
    mask = (1 << k) - 1
    try:
        t.header(cycles)
        initial = t.read()
        tag, bits, heads = cell(initial >> k)
        require(tag in (0, 1, 2) and bits == 0 and heads == 3)
        require(initial & mask == mask and t.read() == 0)
        while True:
            last, cycle = 0, 0
            while last != mask or cycle != cycles - 1:
                if last == mask:
                    cycle += 1
                last = repeat(t, k, last)
            if tag in STOP:
                return t.eof(), t.peak
            tag = successor(t, k, tag)
    except Bad:
        return False, t.peak


def test_tracks():
    checks = 0
    for r, k in product((2, 4), range(3)):
        mask = (1 << k) - 1
        for rank in range(r**k):
            old, want = marks(r, k, rank), marks(r, k, rank + 1)
            got = [predict(mask, old[-1], v, old[p-1], p == 0)
                   for p, v in enumerate(old)]
            for new in product(range(mask + 1), repeat=r):
                assert (list(new) == got) == (list(new) == want)
                checks += 1
    print(checks, 'track comparisons including malformed new masks')


def test_words():
    # Four genuine two-step histories, plus the immediate stop.
    runs = [run([0])] + [run([a, b, 5]) for a, b in product((1, 2), (3, 4))]
    valid = rejected = 0
    for k in range(4):
        b, d = 7 + k, 2 + k
        c = (16*b)**d if k == 0 else 2
        for rows in runs:
            word = encode(rows, k, c)
            sizes = [c*b*(2*s)**(d-1) for s in range(1, len(rows)+1)]
            assert len(word) == c + sum(sizes)
            assert scan(word, k, c) == (True, 2*b*len(rows))
            if k == 0:
                assert (2*b*len(rows))**d <= len(word)
            valid += 1
        # Keep all copies consistent, but mix two legal updates at different
        # tape positions, vary the common tag, or move a mark off a boundary.
        rows = runs[1]
        alt = runs[2][-1]
        mixed = [(t, (v & 1) | (u & 2), (h & 1) | (j & 2))
                 for (t, v, h), (_, u, j) in zip(rows[-1], alt)]
        changed = rows[1].copy()
        changed[-1] = (4, *changed[-1][1:])
        moved = [(t, v, h ^ int(i < 2)) for i, (t, v, h) in enumerate(rows[-1])]
        early = [(5, v, h) for _, v, h in rows[1]]
        bad_rows = [rows[:-1] + [mixed], [rows[0], changed, rows[2]],
                    rows[:-1] + [moved], [rows[0], early],
                    rows + [rows[-1]], rows[:2], [rows[0], rows[-1]]]
        for corrupt in bad_rows:
            assert not scan(encode(corrupt, k, c), k, c)[0]
            rejected += 1
        word = encode(rows, k, c)
        a = c + sizes[0]
        edits = [word + '0', word[:a], word[:c + 2*b] + word[a:],
                 word[:a] + word[a + sizes[1]//c:],
                 word[:a] + word[a:a + sizes[1]//c] + word[a:],
                 word[:a + b - 1], word[:a + b], word[:a + 5*b],
                 word[:a + 6*b - 1], word[:-1]]
        for bad in edits:
            ok, peak = scan(bad, k, c)
            assert not ok
            if k == 0:
                assert peak**d <= len(bad)
            rejected += 1
        if k == 0:
            assert len(word) == 1066240 and a == 188160
            # Reach the right marker at each possible bit boundary of the
            # first two expansions. Exact front-only and paired movement.
            assert scan(word[:c-1], k, c) == (False, 0)
            for x in range(2*b + 1):
                assert scan(word[:c+x], k, c) == (False, x)
                assert x**d <= c+x
            for x in range(4*b + 1):
                paid_peak = 2*b + min(x, b) + max(0, x-3*b)
                assert scan(word[:a+x], k, c) == (False, paid_peak)
                assert paid_peak**d <= a+x
            print(1 + (2*b+1) + (4*b+1), 'exact right-marker peaks at full scale')
        if k == 1:
            for i, x in enumerate(word):
                flip = word[:i] + str(1 - int(x)) + word[i+1:]
                assert not scan(flip, k, c)[0]
                assert not scan(word[:i], k, c)[0]
                rejected += 2
            print(len(word), 'proper cuts and as many single-bit flips at reduced count')
    print(valid, 'valid histories and', rejected, 'rejections across four powers')
    print('Actual constant for d=2, reduced header and cycle count for d=3,4,5')


if __name__ == '__main__':
    test_tracks()
    test_words()
