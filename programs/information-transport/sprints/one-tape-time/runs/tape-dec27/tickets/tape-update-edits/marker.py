"""Unit walks for one counter frame. All decisions use the scanned symbol."""
from itertools import product


class Frame:
    def __init__(self, length):
        self.cells = list('|' + '.'*length + ':' + '.'*(1 << length) + ';')
        self.h = 1
        self.moves = 0
        self.changed = set()

    def here(self):
        return self.cells[self.h]

    def change(self, symbol):
        assert self.here() not in '|:;'
        if self.here() != symbol:
            self.cells[self.h] = symbol
            self.changed.add(self.h)

    def step(self, d):
        assert d in (-1, 1)
        self.h += d
        self.moves += 1
        assert 0 <= self.h < len(self.cells)

    def seek(self, symbol, d):
        while self.here() != symbol:
            self.step(d)

    def encode(self, stream, head_only):
        # Leave the last advance pending until the compressed form is ready.
        while True:
            self.change(stream.current())
            self.step(1)
            if self.here() == ':':
                break
            stream.advance()
        self.step(1)
        self.change('*')
        while True:
            self.seek(':', -1)
            self.step(-1)
            while self.here() == '0':
                self.change('1')
                self.step(-1)
            if self.here() == '|':
                # An underflow signals zero. Restore all counter cells.
                self.step(1)
                while self.here() != ':':
                    self.change('.')
                    self.step(1)
                break
            assert self.here() == '1'
            self.change('0')
            self.seek('*', 1)
            self.change('.')
            self.step(1)
            self.change('*')
        if head_only:
            self.seek('*', 1)
            self.change('.')
        else:
            self.seek(';', 1)
        stream.advance()

    def decode(self, head_only):
        if head_only:
            self.change('*')
        self.seek(':', -1)
        self.step(-1)
        while self.here() != '|':
            self.change('0')
            self.step(-1)
        while True:
            self.seek('*', 1)
            self.change('.')
            self.step(-1)
            if self.here() == ':':
                break
            self.change('*')
            self.seek(':', -1)
            self.step(-1)
            while self.here() == '1':
                self.change('0')
                self.step(-1)
            assert self.here() == '0'
            self.change('1')
        self.seek('|', -1)
        self.step(1)


class Stream:
    def __init__(self, bits):
        self.bits = bits
        self.i = 0

    def current(self):
        return self.bits[self.i]

    def advance(self):
        self.i += 1


def main():
    for length in range(1, 8):
        count = peak = 0
        for bits in product('01', repeat=length):
            for head_only in (False, True):
                stream = Stream(bits)
                f = Frame(length)
                initial = f.cells.copy()
                f.encode(stream, head_only)
                assert stream.i == length
                value = int(''.join(bits), 2)
                assert len(f.changed) == length + value + 1
                pos = length + 2 + value
                if head_only:
                    assert f.cells == initial and f.h == pos
                else:
                    initial[pos] = '*'
                    assert f.cells == initial and f.here() == ';'
                f.decode(head_only)
                assert tuple(f.cells[1:length+1]) == bits
                assert f.moves <= 64 * 4**length
                peak = max(peak, f.moves)
                count += 1
        print('length', length, 'runs', count, 'peak moves', peak)


if __name__ == '__main__':
    main()
