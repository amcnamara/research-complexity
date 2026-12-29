"""Six hidden rows: partial XOR, conditional address law, transcripts and costs."""

from collections import Counter
from itertools import product
from random import Random


def row_checks():
    tries = 0
    for status in product((-1,0,1), repeat=6):
        choices = [x.bit_count() % 2 for x in range(64)
                   if all(t == -1 or (x >> j & 1) == t for j,t in enumerate(status))]
        if -1 in status:
            assert choices.count(0) == choices.count(1) > 0
        else:
            assert len(choices) == 1
        tries += 1
    return tries


def field_checks():
    trials = 0
    # Four low positions used together. Two more direct positions may
    # lie anywhere. The toy parity field has distance eight.
    for s,t in product(range(8), repeat=2):
        def law(p):
            return Counter((z & 15, z >> s & 1, z >> t & 1)
                           for z in range(256) if z.bit_count() % 2 == p)
        assert law(0) == law(1)
        trials += 1
    return trials


def lazy(values, exterior, source, rng):
    cells, paid, calls = {}, set(), set()

    def ask(i, row):
        if (i,row) in cells:
            return cells[i,row]
        unknown = [j for j in range(6) if (i,j) not in cells]
        if len(unknown) == 1:
            assert row == unknown[0]
            if i not in calls:
                paid.add(i)
            cells[i,row] = (values[i] ^ exterior[i]) ^ (
                sum(cells[i,j] for j in range(6) if j != row) % 2)
        else:
            cells[i,row] = rng.randrange(2)
        return cells[i,row]

    def reveal(i):
        calls.add(i)
        data = [ask(i,j) for j in range(6)]
        assert (sum(data) % 2) ^ exterior[i] == values[i]
        return data

    direct = 0
    hist = []
    for act, i, j in source:
        if act:
            hist += reveal(i)
        else:
            # Candidate probe and its repeated printed copy are identical.
            bit = ask(i,j)
            assert ask(i,j) == bit
            hist.append(bit)
            direct += 1
        if len(hist) % 7 == 3 and hist[-1]:
            hist += reveal((i + sum(hist)) % len(values))
        assert 6*len(paid) <= direct
    return len(paid), len(calls)


if __name__ == "__main__":
    print("partial XOR, field comparisons", row_checks(), field_checks())
    rng = Random(39272)
    counts = Counter()
    for _ in range(512):
        n = 16
        inputs = [[rng.randrange(2) for _ in range(n)] for _ in range(2)]
        moves = [(0,i,j) for i in range(2) for j in range(6)]
        moves += [(rng.randrange(11) == 1, rng.randrange(n), rng.randrange(6))
                  for _ in range(90)]
        direct, shown = lazy(*inputs, moves, rng)
        counts.update(paid=direct, grants=shown)
    print("simulated events", counts)
    cases = 0
    for k in range(32, 65537, 32):
        for M in range(1, 257):
            t = k//(4*M)*M
            if t*64 < 15*k:
                continue
            assert (k//64//6 + t//720) * 80 <= t
            assert k//32 + k//64 < k//16
            cases += 1
    print("budget cases", cases)
