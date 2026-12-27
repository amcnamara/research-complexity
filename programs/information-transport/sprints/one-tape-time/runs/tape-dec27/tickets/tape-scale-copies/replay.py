"""Finite checks of the interval comparison. No machine or oracle is simulated."""

from itertools import product
from math import isqrt


def partition(lo, hi, mask):
    if lo == hi:
        return []
    ends = [lo] + [j for j in range(lo + 1, hi) if mask >> (j - lo - 1) & 1] + [hi]
    return list(zip(ends, ends[1:]))


def instances():
    # Every split of a word into source phrases, every length of pending
    # prefix, and all nonempty visit intervals partitioning what is left.
    for length in range(1, 9):
        for phrase_mask in range(1 << (length - 1)):
            phrases = partition(0, length, phrase_mask)
            for cut in range(length + 1):
                before = [(0, cut)] if cut else []
                for visit_mask in range(1 << max(0, length - cut - 1)):
                    after = partition(cut, length, visit_mask)
                    yield length, phrases, cut, before + after, len(after)


def check_intervals():
    cases = crossing = aligned = pending_only = 0
    for length, phrases, cut, writing, visits in instances():
        parts = [(max(x, u), min(y, v)) for x, y in phrases for u, v in writing
                 if max(x, u) < min(y, v)]
        assert [i for l, r in parts for i in range(l, r)] == list(range(length))
        starts = {x for x, _ in phrases} & {u for u, _ in writing}
        assert len(parts) == len(phrases) + len(writing) - len(starts)
        assert len(parts) <= len(phrases) + visits
        assert [i for l, r in parts if l >= cut for i in range(l, r)] == list(range(cut, length))
        cases += 1
        crossing += int(any(l < cut < r for l, r in phrases))
        aligned += int(len(starts) > 1)
        pending_only += int(cut == length)
    return cases, crossing, aligned, pending_only


def check_copy():
    count = 0
    for size in range(1, 7):
        for entry in product((0, 1), repeat=size):
            for lo in range(size):
                for hi in range(lo + 1, size + 1):
                    for step, flip in product((-1, 1), (0, 1)):
                        base = lo if step == 1 else hi - 1
                        target = tuple(x ^ flip for x in entry[lo:hi][::step])
                        for i in range(hi - lo):
                            for j in range(i + 1, hi - lo + 1):
                                offset = base + step * i
                                rec = tuple(entry[offset + step * k] ^ flip for k in range(j - i))
                                assert rec == target[i:j]
                                count += 1
    return count


def history():
    # Toy diagonal relation. Each later prefix carries an identical
    # pointer into the first word. Pointers alone do not fix its value.
    words = [x + x for x in product((0, 1), repeat=3)]
    refs = [(0, 0, 3) for _ in words]
    crossed = 0
    for i, j in product(range(len(words)), repeat=2):
        assert refs[i] == refs[j]
        ok = words[i][:3] + words[j][3:] in words
        assert ok == (i == j)
        crossed += int(not ok)
    return crossed


def ceildiv(x, y):
    return (x + y - 1) // y


def cubic():
    # Evaluate upper bounds on gate counts symbolically at dyadic n.
    # This assumes the given rank ceiling. No field maps are constructed.
    count = 0
    for logn in range(128, 513, 8):
        n = b = 1 << logn
        t = isqrt(logn * n * n) // 256
        e = (t.bit_length() - 1) // 2
        p = logn // 2
        assert 3 * e >= logn
        main = 32 * b * ceildiv(t, e) * ((1 << e) + t)
        assert main * e <= 128 * b * t * t
        into = 4 * ceildiv(b, p) * ((1 << p) + 8 * b)
        out = 4 * ceildiv(8 * b, p) * ((1 << p) + b)
        multiply = 2 * into + 8 * b + out
        total = main + t * (2 * multiply + into + out) + 8 * b**2
        assert total < n**3 // 4
        count += 1
    return count


if __name__ == "__main__":
    print("partitions, cut inside phrase, shared internal start, fully pending", check_intervals())
    print("restricted copies", check_copy())
    print("failed mixed replies for matching pointers", history())
    print("cubic cost examples", cubic())
