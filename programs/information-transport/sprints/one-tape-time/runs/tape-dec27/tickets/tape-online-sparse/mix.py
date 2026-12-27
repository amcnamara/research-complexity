"""Check reply covers and recombine visits with hidden local choices.

Run with python3 -B mix.py. The visit generator is pinned in replay.md.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path


record = run_path(str(Path(__file__).resolve().parents[1] /
                      'tape-online-replies' / 'histories.py'))['record']


def words(n):
    return [''.join(bits) for bits in product('01', repeat=n)]


def oracle(w):
    # Rare YES at even lengths, rare NO at odd lengths. Empty is fixed.
    h = len(w) // 2
    return int(bool(w) and ((w[:h] == w[h:]) if len(w) % 2 == 0
                            else (w[:h] + '0' != w[h:])))


def interleave(order, x, y):
    take = iter(x), iter(y)
    w = ''.join(next(take[i]) for i in order)
    assert all(next(it, None) is None for it in take)
    return w


@cache
def occupied(order):
    common = len(order) % 2
    return {x for x in words(order.count(0))
            if any(oracle(interleave(order, x, y)) != common
                   for y in words(order.count(1)))}


def adaptive(tail, stop, stats):
    # x and y each supply two visible bits and three private choices.
    # Guessing may change both the submitted fragments and local calls.
    table = {}
    classes = defaultdict(list)
    for x, y in product(words(5), repeat=2):
        key, layout, hist, frag = record(x, y, tail, stop, oracle, stats)
        tags = tuple(row if row in occupied(tuple(order)) else None
                     for (order, _, _), row in zip(layout, frag[0], strict=True))
        table[x, y] = key, layout, hist, frag, tags
        classes[key].append((x, y))
        stats['junctions with submitted prefix'] += sum(k[0] == 'live' for k in key)
    for key, donors in classes.items():
        stats['ordinary records'] += 1
        shape = table[donors[0]][1]
        assert all(table[t][1] == shape for t in donors)
        tags_by_visible = defaultdict(set)
        for a, b in donors:
            tags_by_visible[a[2::2], b[2::2]].add(table[a, b][4])
        stats['ambiguous projected inputs'] += sum(len(s) > 1 for s in tags_by_visible.values())
        for left, right in product(donors, repeat=2):
            _, _, lh, lf, lt = table[left]
            _, _, rh, rf, rt = table[right]
            joint = table[left[0], right[1]]
            violations = set()
            for i, (order, m, reply) in enumerate(shape):
                word = interleave(order, lf[0][i], rf[1][i])
                assert len(word) == m
                if oracle(word) != reply:
                    violations.add(reply)
            stats['donor pairs'] += 1
            if violations:
                assert lt != rt
                stats['lost only NO'] += violations == {0}
                stats['lost only YES'] += violations == {1}
            if lt == rt:
                assert not violations
                assert joint[0] == key
                assert joint[2] == [lh[0], rh[1]]
                assert joint[3] == [lf[0], rf[1]]
                stats['safe pairs'] += 1
                stats['changed local counts'] += (
                    sum(len(ans) for _, ans in lh[1]) !=
                    sum(len(ans) for _, ans in rh[1]))
                stats['safe with pooled row'] += None in lt


def matrices(stats):
    # Exact rational probabilities for the light-row experiment, using
    # independent column draws. Ones denote the designated sparse color.
    for mask in range(1 << 16):
        rows = [(mask >> (4*i)) & 15 for i in range(4)]
        k = mask.bit_count()
        if not 1 <= k <= 8:
            continue
        d = 1 + isqrt(k - 1)
        heavy = sum(r.bit_count() >= d for r in rows)
        assert heavy <= d
        tags = {i if r else None for i, r in enumerate(rows)}
        assert len(tags) <= 1 + k
        p = Fraction(1, 2*d)
        for i, r in enumerate(rows):
            if r.bit_count() >= d:
                hit = Fraction(1, 2*heavy)
            else:
                hit = p * (1-p)**r.bit_count() / 2
            assert hit >= Fraction(1, 8*d)
            for j, t in enumerate(rows):
                if (i if r else None) == (j if t else None):
                    assert r == t
            stats['common entries'] += 4 - r.bit_count()
        stats['matrices'] += 1
    # Check that each light rectangle has no rare cell for each pattern.
    for row, cols in product(range(16), repeat=2):
        if not row & cols:
            assert all(not (row >> j & 1) for j in range(4) if cols >> j & 1)


if __name__ == '__main__':
    stats = Counter()
    for tail, stop in product([False, True], repeat=2):
        adaptive(tail, stop, stats)
    matrices(stats)
    assert all(stats[t] > 0 for t in ['ambiguous projected inputs', 'lost only YES',
                                      'lost only NO', 'safe with pooled row',
                                      'changed local counts'])
    assert stats['junctions with submitted prefix'] > stats['submitted names']
    for key, val in sorted(stats.items()):
        print(key, val)
