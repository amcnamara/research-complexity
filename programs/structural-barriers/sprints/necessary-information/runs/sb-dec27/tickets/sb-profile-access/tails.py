"""Exact controls for the two length contracts, with script-driven visits."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random


def visit(word, state, remaining):
    """A persistent two-bit exterior. None supplies zeros indefinitely."""
    moves = 0
    for j in range(1+((state+word) % 4)):
        at_end = remaining == 0
        word = (3*word+state+int(at_end)+1) % 4
        if (word+j) % 3 != 0:
            if remaining is not None:
                remaining = max(0, remaining-1)
            moves += 1
    return word, (word ^ state) & 1, remaining, moves


@lru_cache(None)
def first(side, entries):
    word = 2*side
    for state in entries:
        word, result, _, moves = visit(word, state, None)
    return result, moves


@lru_cache(None)
def second(side, entries, choice):
    mark, u = choice
    word = 2*side
    remaining = None
    for j, state in enumerate(entries):
        if j == mark:
            remaining = u
        word, result, remaining, _ = visit(word, state, remaining)
    assert remaining == 0
    return result


def exercise(schedule, states, r, stats):
    # Interior advances either once or not at all between visits.
    words, entries, key = [0, 2], [(), ()], [None, None]
    true_count = count = r
    for i, (side, state) in enumerate(zip(schedule, states)):
        if i and states[i-1]:
            count = max(0, count-1)
            true_count = max(0, true_count-1)
        words[side], answer, true_count, _ = visit(words[side], state, true_count)
        entries[side] += (state,)
        seq = entries[side]
        if key[side] is None:
            result, moves = first(side, seq)
            if count > min(r+1, moves):
                count -= moves
                stats["zero"] += 1
            else:
                stats["tie" if moves == count and count else
                      ("at entry" if count == 0 else "partway")] += 1
                key[side] = len(seq)-1, count
        else:
            stats["later"] += 1
        if key[side] is not None:
            count = 0
            result = second(side, seq, key[side])
        assert (result, count) == (answer, true_count)


def histories():
    stats = Counter()
    runs = 0
    for s, v in product(product((0, 1), repeat=5), repeat=2):
        for r in range(17):
            exercise(s, v, r, stats)
            runs += 1
    print("scripts, visits by response", runs, dict(stats))
    assert len(stats) == 5 and sum(stats.values()) == 5*runs


def erased(steps):
    # 0 before marker, 1 at marker. Enumerate exactly the local paths.
    starts = {(False,), (True,)}
    for go in steps:
        starts = {s+(new,) for s in starts for new in (False, True)
                  if (go and not s[-1]) or new == s[-1]}
    return starts


def unary(steps, n):
    sequence = [n == 0]
    for go in steps:
        n = max(n-go, 0)
        sequence.append(n == 0)
    return tuple(sequence)


def traces():
    total = joined = paths = 0
    for length in range(10):
        for steps in product(range(2), repeat=length):
            expected = {unary(steps, n) for n in range(length+2)}
            assert erased(steps) == expected
            for cut in range(length+1):
                assert {u+v[1:] for u in erased(steps[:cut]) for v in erased(steps[cut:])
                        if u[-1] == v[0]} == expected
                joined += 1
            total += 1
            paths += len(expected)
    print("advance words, paths, splits", total, paths, joined)


def make_table(F, side):
    m, a = 256, 8
    def cell(x, j):
        if x < 128:
            return int(j < a) & ((x.bit_count() ^ side) & 1)
        if x < 192:
            return int(j < a) & F[x-128]
        return int(x == 192+j)

    digits = [sum(((x >> j) & 1) << x for x in range(m)) for j in reversed(range(a))]+[0]
    data = [sum(cell(x, j) << x for x in range(m)) for j in range(a*a)]
    return digits+data


def profile(A, B):
    full = (1 << 256)-1
    assert len(A) == len(B) == 73
    assert [j for j, (p, q) in enumerate(zip(A, B)) if p != q] == list(range(9, 17))
    assert all((u ^ v).bit_count() == 128 for u, v in zip(A[9:17], B[9:17]))
    for T in (A, B):
        assert len({min(x, full ^ x) for x in T}) == 73
    pairs = [(p | ((full ^ p) << 256), q | ((full ^ q) << 256)) for p, q in zip(A, B)]
    count = 0
    for degree in range(5):
        for subset in combinations(pairs, degree):
            l = r = (1 << 512)-1
            for p, q in subset:
                l &= p
                r &= q
            assert ((l & full).bit_count(), l.bit_count()) == ((r & full).bit_count(), r.bit_count())
            count += 1
    print("eight digits, base and doubled counts each", count)


def lookup(F, i, intended, actual):
    block = 1 << (min(len(F), intended+1).bit_length()-1)
    high, low = divmod(i, block)
    remaining = max(0, actual-(intended-low))
    return F[high*block+remaining]


def queries():
    rng = Random(177)
    F = [rng.randrange(2) for _ in range(64)]
    A, B = make_table(F, 0), make_table(F, 1)
    profile(A, B)
    count = changes = 0
    for i, r in product(range(64), range(257)):
        value = lookup(F, i, r, r)
        assert F[i] == value
        for j in range(9, 17):
            assert (A[j] >> (128+i)) & 1 == value == (B[j] >> (128+i)) & 1
        count += 1
        if r:
            changes += int(lookup(F, i, r, r-1) != value)
    assert changes > 0
    print("promised lookups, changed answers on a short input", count, changes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    traces()
    histories()
    queries()
