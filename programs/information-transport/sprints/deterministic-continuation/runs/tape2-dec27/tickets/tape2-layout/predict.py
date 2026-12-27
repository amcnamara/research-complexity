"""Functional checks for the length-free comparison and the gate counts in layout.md."""

from collections import Counter
from dataclasses import dataclass
from itertools import product
from random import Random


@dataclass(frozen=True)
class Model:
    # Each coordinate is specified by a list of binary parity masks and RHS bits.
    cells: tuple

    def lookup(self, address):
        hits = [i for i, system in enumerate(self.cells)
                if all((address & mask).bit_count() % 2 == b for mask, b in system)]
        assert len(hits) == 1
        return hits[0]


def model(slot_bits, rows, bias):
    """One binary affine map on the high bits per low slot."""
    cells = []
    for s, matrix in enumerate(rows):
        for key in range(1 << len(matrix)):
            low = [(1 << i, s >> i & 1) for i in range(slot_bits)]
            high = [(mask << slot_bits, (key ^ bias[s]) >> i & 1)
                    for i, mask in enumerate(matrix)]
            cells.append(tuple(low + high))
    return Model(tuple(cells))


def count(dim, system):
    """Count solutions over dim bits. Larger masks implicitly see leading zeros."""
    pivots = {}
    for mask, bit in system:
        mask &= (1 << dim) - 1
        while mask:
            p = mask.bit_length() - 1
            if p not in pivots:
                pivots[p] = (mask, bit)
                break
            m, b = pivots[p]
            mask ^= m
            bit ^= b
        if mask == 0 and bit:
            return 0
    return 1 << (dim - len(pivots))


def dyadic(dim, start, stop):
    assert 0 <= start <= stop <= 1 << dim
    while start < stop:
        size = 1 << ((stop - start).bit_length() - 1)
        if start:
            size = min(size, start & -start)
        yield tuple((1 << i, (start >> i) & 1) for i in range(size.bit_length() - 1, dim))
        start += size


# Record entries are (start, stop, model, seed). A constant model stores a raw bit.
RAW = Model(((),))


def compress(bits, start, stop, candidates):
    pieces = []
    failures = 0
    for choice, radius in candidates:
        last = [0] * len(choice.cells)
        quota = len(last) + 2 * radius
        run = start
        for i in range(start, stop):
            c = choice.lookup(i)
            if last[c] == bits[i]:
                continue
            if run < i:
                pieces.append((run, i, choice, tuple(last)))
            pieces.append((i, i + 1, RAW, (bits[i],)))
            run = i + 1
            last[c] = bits[i]
            quota -= 1
            if quota < 0:
                failures += 1
                start = run
                break
        else:
            if run < stop:
                pieces.append((run, stop, choice, tuple(last)))
            return pieces, failures
        if start == stop:
            return pieces, failures
    raise AssertionError('the truthful candidate was discarded')


def histogram(dim, pieces, target):
    totals = [[0, 0] for _ in target.cells]
    for start, stop, source, table in pieces:
        for prefix in dyadic(dim, start, stop):
            for key, rhs in enumerate(target.cells):
                for k, lhs in enumerate(source.cells):
                    totals[key][table[k]] += count(dim, prefix + lhs + rhs)
    return totals


def distance(totals):
    return sum(min(t) for t in totals)


def direct(bits, target):
    totals = [[0, 0] for _ in target.cells]
    for address, b in enumerate(bits):
        totals[target.lookup(address)][b] += 1
    return totals


def replay(pieces):
    return tuple(table[source.lookup(i)] for start, stop, source, table in pieces
                 for i in range(start, stop))


def small():
    choices = (RAW, model(0, [(1,)], [1]), model(1, [(1,), (2,)], [0, 1]),
               model(0, [(3, 3)], [1]))
    cases = 0
    for bits in product(range(2), repeat=8):
        for choice in choices:
            radius = distance(direct(bits, choice))
            pieces, failures = compress(bits, 0, 8, [(choice, radius)])
            assert failures == 0 and replay(pieces) == bits
            for target in choices:
                got = histogram(3, pieces, target)
                assert got == direct(bits, target)
                brute = min(sum(b != seed[target.lookup(i)] for i, b in enumerate(bits))
                            for seed in product(range(2), repeat=len(target.cells)))
                assert brute == distance(got)
                cases += 1
    print('exhaustive word and ordered model pairs', cases)


def switches():
    # Masks use more or fewer high bits than the tested prefix. Leading bits
    # can be unused or implicitly zero. Repeated and constant rows are legal.
    rng = Random(20261227)
    trials = Counter()
    target = model(1, [(5, 16), (7, 1)], [1, 2])
    wrong = model(0, [(257, 2)], [3])
    for _ in range(96):
        seed = [rng.getrandbits(1) for _ in target.cells]
        word = [seed[target.lookup(i)] for i in range(256)]
        for i in rng.sample(range(248), 3):
            word[i] ^= 1
        pieces = [(0, 1, RAW, (word[0],))]
        for dim in range(1, 9):
            end = 1 << dim
            free = min(8, end // 2 - 1)
            part, failures = compress(word, end // 2, end - free,
                                      [(RAW, 0), (wrong, 0), (target, 3)])
            trials[failures] += 1
            pieces.extend(part)
            assert replay(pieces) == tuple(word[:end - free])
            for check in (target, wrong):
                totals = histogram(dim, pieces, check)
                assert totals == direct(word[:end - free], check)
                if dim == 8 and check == target:
                    assert distance(totals) <= 3
            pieces.extend((i, i + 1, RAW, (word[i],)) for i in range(end - free, end))
        assert replay(pieces) == tuple(word)
    assert trials[2]
    print('phases by failed candidates', sorted(trials.items()))


def gates():
    cases = 0
    for n in (4096, 8192, 16384, 65535, 65536, 65537, 1 << 20):
        ell = (n - 1).bit_length()
        k = 1
        while 256 * n * k**3 <= n * n:
            lower = max(256 * n * ell, 256 * n * k**3)
            upper = min(n * n, 256 * n * (k + 1)**3 - 1)
            if lower <= upper:
                for s in sorted({lower, upper}):
                    f = ((n * k - 1) // ell).bit_length()
                    j = (k * ell - 1).bit_length()
                    p = 1 << (f + 2*j)
                    assert p * 32 < s * ell
                    h = 1 << (ell.bit_length() - 2)
                    d = 1 << ((s * ell // 128).bit_length() - 1)
                    assert p % h == d % h == 0
                    horner = 13 * (((n - f - j + f - 1) // f) * f*f +
                                   ((f + j - 1) // j) * j*j)
                    mux = 3 * (p + d) // h + 6 * h * (1 << h) + f + 2*j + d.bit_length() + 2
                    edits = (2*n + 3) * (s // (16*n))
                    assert horner + mux + edits + n + 4 <= s
                    cases += 1
            k += 1
    print('gate budget samples', cases)


if __name__ == '__main__':
    small()
    switches()
    gates()
