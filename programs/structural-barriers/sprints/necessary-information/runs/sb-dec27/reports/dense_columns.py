"""Exact finite controls for the hour-two masked-column argument."""

from itertools import combinations, product
from math import comb


def columns(block, flipped):
    # Three high bits (two region bits) and seven local digits.
    # Three source columns, three full copies, one partial copy.
    def row(v):
        high = tuple((block >> i) & 1 for i in (2, 1, 0))
        low = tuple((v >> i) & 1 for i in range(7))
        source = (sum(low[:4]) % 2 ^ flipped, low[4] ^ low[5], low[5] ^ low[6])
        copies = []
        for pos in range(11):
            group, j = divmod(pos, 3)
            mask = group > 0 and block // 2 == group - 1
            copies.append(source[j] ^ mask)
        return high + low + (0,) + tuple(copies)

    words = [row(v) for v in range(128)]
    return tuple(sum(b << i for i, b in enumerate(col)) for col in zip(*words))


def moments(cols, degree):
    for n in range(1, degree + 1):
        for part in combinations(cols, n):
            bits = part[0]
            for col in part[1:]:
                bits &= col
            yield bits.bit_count()


def masks():
    base = [columns(b, 0) for b in range(8)]
    altered = [columns(b, 1) for b in range(8)]
    per_block = sum(comb(22, k) for k in range(1, 5))
    for b, (x, y) in enumerate(zip(base, altered)):
        # All other bit patterns follow by inclusion and exclusion.
        assert tuple(moments(x, 4)) == tuple(moments(y, 4))
        for i in range(11, 22):
            group, j = divmod(i - 11, 3)
            for cols in (x, y):
                mask = int(group > 0 and b // 2 == group - 1)
                assert cols[i] ^ cols[11 + j] == mask * ((1 << 128) - 1)
    full = (1 << 1024) - 1
    changes = set()
    for picks in product((0, 1), repeat=8):
        blocks = [altered[i] if p else base[i] for i, p in enumerate(picks)]
        cols = [sum(x << (128 * i) for i, x in enumerate(v)) for v in zip(*blocks)]
        assert len({min(v, full ^ v) for v in cols}) == len(cols)
        changes.add((cols[3] & cols[4] & cols[5] & cols[6] & cols[11]).bit_count())
    assert changes == set(range(0, 65, 8))
    print("Block moment checks", per_block * 8, "tables", 2**8, "order-five counts", sorted(changes))


def lists():
    # A 2 by 2 source. Include both pivot answers, either verdict,
    # both sign parities, either background parity and arbitrary masks.
    checks = 0
    for mask, sign, tail, verdict in product(range(16), range(2), range(2), range(2)):
        shift = mask ^ (15 * (sign ^ tail ^ (1 - verdict)))
        for events in product(range(4), repeat=4):
            # Bit v of each event means the run with pivot v halted
            # inside the interval with the selected verdict.
            actual = sum(
                all(event & ~(1 << (((table ^ shift) >> i) & 1)) == 0
                    for i, event in enumerate(events))
                for table in range(16)
            )
            assert actual == (0 if 3 in events else 2 ** events.count(0))
            checks += 1
    print("Verdict list checks", checks)


def layouts():
    # Compare two encodings of a legal pair after permuting all slots.
    # With two rows and a single column there are 14 slots. Six
    # designated indicator positions and the pivot can vary.
    from random import Random
    rng = Random(20261227)
    checks = 0
    for alpha, beta, tail in product(range(2), repeat=3):
        for _ in range(100):
            order = list(range(14))
            rng.shuffle(order)
            pos = [order.index(i) for i in range(14)]
            for row, pivot in product(range(2), repeat=2):
                left = [int(k == 2 * row + alpha) for k in range(4)]
                left += [int(k == beta) for k in range(2)]
                direct = left + [pivot, tail] + left[::-1]
                copy = [0] * 14
                copy[pos[7]] = tail
                copy[pos[6]] = pivot
                for j in (2 * row + alpha, 4 + beta):
                    copy[pos[j]] = copy[pos[13 - j]] = 1
                assert [direct[j] for j in order] == copy
                checks += 1
    print("Permuted words", checks)


if __name__ == "__main__":
    masks()
    lists()
    layouts()
