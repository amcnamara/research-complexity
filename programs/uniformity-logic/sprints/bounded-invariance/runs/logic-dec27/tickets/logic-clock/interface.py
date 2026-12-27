"""Exercise the clock on the published SYNTAX finite-control program.

Use python3 -B interface.py. An optional argument selects a local copy
of the pinned rows.py if the sibling ticket has subsequently changed.
Only the isolated module's Heads driver is replaced. The program that
calls front(), pair() and at_end() is unchanged.
"""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import sys

from padding import column, markers, update


def load_rows(source):
    # logic-dec27/logic-syntax at 8fbddf57e266da9570d301865d710ef3ff69ec3d
    digest = 'e6b2faaac8fe0c8db0472e837952359561d3126cc86f10c4b4f56b02a48897ca'
    if sha256(source.read_bytes()).hexdigest() != digest:
        raise ValueError("Use the pinned SYNTAX rows.py named in clock.md")
    spec = spec_from_file_location("syntax_rows", source)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def clock_driver(rows, k, cycles, header, check_cap):
    """Finite control after fixing the code table and constants."""
    mask = (1 << k) - 1
    require = rows.require

    class ClockedHeads:
        def __init__(self, bits, codes):
            self.bits, self.codes = bits, codes
            self.b = (len(codes)-1).bit_length() + k
            self.left = self.right = self.peak = 0
            self.started = self.pending = False
            self.first = True

        def read(self, tandem):
            # Driver positions and observations are never returned to control.
            left, right = self.left, self.right
            amount = min(self.b, len(self.bits)-right)
            self.right += amount
            if tandem:
                self.left += amount
            gap = self.right-self.left
            self.peak = max(self.peak, gap)
            if check_cap:
                assert gap**(k+2) <= self.right
            require(amount == self.b)
            old = int(self.bits[left:self.left], 2) if tandem else 0
            return old, int(self.bits[right:self.right], 2)

        def flush(self):
            if not self.pending:
                return
            # The first copy has at least two columns. Its markers were all
            # in column zero, so the mask on the delimiter was zero.
            last, cycle = 0, 0
            while not (last == mask and cycle+1 == cycles):
                rule = update(last, mask)
                cycle += int(last == mask)
                previous, start = 0, True
                while True:
                    old, new = self.read(True)
                    expected = column(rule, old, previous, start)
                    require(new == ((old & ~mask) | expected))
                    if old >> k == 0:  # SYNTAX delimiter
                        last = expected
                        break
                    previous, start = old, False
            self.first, self.pending = True, False

        def projected(self, tandem):
            self.flush()
            old, new = self.read(tandem)
            require((new & mask) == (mask if self.first else 0))
            self.first = False
            a, b = old >> k, new >> k
            require(max(a, b) < len(self.codes))
            # Only a validated first copy can lead to another call. The
            # program rejects unexpected delimiters before making that call.
            self.pending = b == 0
            return self.codes[a], self.codes[b]

        def front(self):
            if not self.started:
                require(self.bits.startswith('0'*header))
                self.left = self.right = header
                self.started = True
            return self.projected(False)[1]

        def pair(self):
            return self.projected(True)

        def at_end(self):
            self.flush()
            return self.right == len(self.bits)

    return ClockedHeads


def group(codes, cells, k, cycles):
    r = len(cells)
    b = (len(codes)-1).bit_length()+k
    blocks = []
    for digits in product(range(r), repeat=k):
        for cell, mark in zip(cells, markers(r, digits), strict=True):
            blocks.append(format((codes.index(cell) << k) | mark, f'0{b}b'))
    return ''.join(blocks) * cycles


def controls(rows):
    # The only run accepts after one stationary transition.
    step = rows.Rule('i', (0,), (0,), (0,), 'f')
    codes, run = rows.compile_rows('i', {'f'}, [step], 1, 1)
    before = [rows.Cell(step, (0,), 1), None]
    after = [rows.Cell('f', (0,), head) for head in (0, 1, 0)] + [None]
    misplaced = [rows.Cell('f', (0,), head) for head in (1, 0, 0)] + [None]
    width = (len(codes)-1).bit_length()
    assert width == 3
    assert run(group(codes, before, 0, 1) + group(codes, after, 0, 1)) == (True, 12)

    edits = 0
    for k in (0, 1, 2, 3):
        b, c = width+k, 2
        rows.Heads = clock_driver(rows, k, c, c, False)
        early = '0'*c + group(codes, before, k, c)
        late = group(codes, after, k, c)
        assert run(early+late) == (True, 4*b)
        assert not run(early+group(codes, misplaced, k, c))[0]
        for bad in (early, early+late[4*b:], early+late+late, early[:-2*b]+late,
                    early+early[-2*b:]+late, early+late[:len(late)//2]):
            assert not run(bad)[0]
            edits += 1
        # A genuine immediate stop must also wait for the complete group.
        frozen, stop = rows.compile_rows('f', {'f'}, [], 1, 1)
        f = (len(frozen)-1).bit_length()+k
        w = '0'*c + group(frozen, [rows.Cell('f', (0,), 1), None], k, c)
        assert stop(w) == (True, 2*f)
        assert not stop(w[:-2*f])[0] and not stop(w+'0')[0]
        edits += 2
    print('reduced counts: 4 clock depths, 4 wrong transitions,', edits, 'edits')

    k, d, b = 1, 3, width+1
    c = (16*b)**d
    cutoff = c + c*b*2**(d-1)
    short = '0'*c + group(codes, before, k, 1) + group(codes, after, k, 1)
    assert len(short) < cutoff
    rows.Heads = clock_driver(rows, k, 1, c, True)
    assert run(short) == (True, 4*b)
    rows.Heads = clock_driver(rows, k, c, c, True)
    assert not run(short)[0]
    word = '0'*c + group(codes, before, k, c) + group(codes, after, k, c)
    assert len(word) == cutoff + c*b*4**(d-1)
    assert run(word) == (True, 4*b)
    assert not run(word[:cutoff])[0]
    # On extension, the terminal answer changes but the earlier peak persists.
    # The odd-zero cap accepts the original and excludes this automaton from
    # its all-input promise, even though the new word is rejected anyway.
    assert len(word) % 2 == 0 and (4*b)**d <= len(word)
    assert run(word + '0') == (False, 4*b)
    print('cubic first acceptance: short', len(short), 'cutoff', cutoff,
          'full', len(word), 'peak', 4*b)


if __name__ == '__main__':
    default = Path(__file__).resolve().parents[1] / 'logic-syntax' / 'rows.py'
    controls(load_rows(Path(sys.argv[1]) if len(sys.argv) > 1 else default))
