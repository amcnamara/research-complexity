"""Test the two actual cofactors (22), exposed blocks and case merges."""
from itertools import product
from check import possible, words


def masked(seq, width, high, row):
    flags = [possible(seq[i:i+width]) for i in range(0, len(seq), width)]
    if width < len(seq):
        if high and row:
            flags = [3] * len(flags)
        if not high and not row:
            flags = [0] * len(flags)
    return possible(flags)


def check_cases():
    for seq in product(range(4), repeat=4):
        for w in (1, 2, 4):
            flags = [possible(seq[i:i+w]) for i in range(0, len(seq), w)]
            for desired in (0, 1):
                accepts = any(sum(z) % 2 == desired and
                              all(u & (1 << a) for u, a in zip(flags, z))
                              for z in words(len(flags)))
                assert accepts == bool(possible(seq) & (1 << desired))
            for high in (False, True):
                for row in (False, True):
                    ref = w if w == 4 else 1
                    assert masked(seq, w, high, row) == masked(seq, ref, high, row)
    print("column patterns and mask placement checked for all 256 four-cell lines")


def chart(z):
    def rows(w, high):
        return all(masked(z[i:i+2], w, high, True) & 1 for i in (0, 2))
    def cols(w, high):
        return any(masked(z[j::2], w, high, False) & (1 << j) for j in (0, 1))
    r, s = rows(2, False), cols(2, True)
    assert r <= s
    return r, s, {(w, high): (rows(w, high), cols(w, high))
                  for w in (1, 2) for high in (False, True)}


def verify():
    tables = list(map(chart, product(range(4), repeat=4)))
    count = 0
    solo = set()
    for (rd, sd, d), (re, se, e) in product(tables, repeat=2):
        for high in (False, True):
            expected = (sd or se, True) if high else (False, rd or re)
            for u, v in product((1, 2), repeat=2):
                b = d[u, high][0] or e[1, high][0]
                a = d[1, high][1] or (high and e[v, high][1])
                assert (a, b) == expected
                assert a <= b
                j = rd or se
                assert (a or (b and not high)) == (a or (b and j))
                if not high and b:
                    assert se if e[1, high][0] else rd
                    solo.add((rd, se))
                if high and not a:
                    assert not j
                count += 1
    assert solo == {(True, False), (False, True), (True, True)}
    print("two-array inputs and mask schedules", count, "both solo duties witnessed")


if __name__ == "__main__":
    check_cases()
    verify()
