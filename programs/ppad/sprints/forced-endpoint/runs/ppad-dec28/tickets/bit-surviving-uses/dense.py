"""Finite checks of the aligned, paired changes. No instance search."""
from collections import Counter
from itertools import product


ZERO = ((), (0,))
COPY = (0, 1)
AND = (0, 0, 0, 1)
NAND = (1, 1, 1, 0)


def value(record, x):
    names, table = record
    j = 0
    for name in names:
        j = 2*j + (name in x)
    return table[j]


def serialize(rows, m):
    ell = m.bit_length()
    result = []
    used = Counter()
    for direction, pos in product(range(2), range(1, m+1)):
        names, tab = rows.get((direction, pos), ZERO)
        assert len(names) <= 2 and len(set(names)) == len(names)
        assert tuple(sorted(names)) == names and all(1 <= i <= m for i in names)
        for j in range(len(names)):
            assert any(tab[i] != tab[i ^ (1 << j)] for i in range(len(tab)))
        used.update(names)
        result.append(format(len(names), "02b"))
        for name in (*names, *(0 for _ in range(2-len(names)))):
            result.append(format(name, f"0{ell}b"))
        result.append("".join(map(str, tab)).ljust(4, "0"))
    result = "".join(result)
    assert len(result) == 2*m*(6+2*ell)
    assert max(used.values()) == 2
    return result, used


def fixture(s, pad):
    m = 9*s + pad
    width = s.bit_length()
    even = [b for b in range(2*s) if b.bit_count() % 2 == 0]
    odd = [b for b in range(2*s) if b.bit_count() % 2]
    base = even + odd
    beta = {b: (i+1) % s if i < s else i for i, b in enumerate(base)}
    w = [1] + list(range(2*s+1, 4*s))
    r = sorted(set(range(1, 4*s+1))-set(w))
    assert len(r) == len(w) == 2*s
    u = set(r[:s])
    v = u | {w[b] for b in even}
    trials = [(None, None)]
    for i in range(1, s):
        for j in range(width):
            trials.append((i, base.index(base[i] ^ (1 << j))))
    touched = set()
    tails = 0
    for change, (i, j) in enumerate(trials):
        gamma = base.copy()
        if change:
            assert i < s <= j
            gamma[i], gamma[j] = gamma[j], gamma[i]
        rows = {}
        for b in range(2*s):
            rows[0, w[b]] = (r[beta[b]],), COPY
            rows[1, w[b]] = (w[b], 4*s+1+b), AND
            rows[0, r[b]] = (r[b], 6*s+1+b), NAND if b < s else AND
            rows[1, r[b]] = (((w[gamma[b]],), COPY) if b < s
                             else ((w[gamma[b]], 7*s+1+b), AND))
        printed, used = serialize(rows, m)
        assert sum(used.values()) == 13*s
        core = set(range(1, 4*s+1))
        assert all(used[a] == 2 for a in core)
        assert all(any(i in core for i in row[0]) for row in rows.values())
        assert all((not any(i in core for i in row[0]) or
                    len({value(row, x) for x in (set(), core)}) == 1)
                   for (side, a), row in rows.items()
                   if (side == 1 and a in w) or (side == 0 and a in r))
        if not change:
            original = printed
            fixed = rows
        else:
            diff = {k for k, (a, b) in enumerate(zip(original, printed, strict=True)) if a != b}
            assert len(diff) == 2 and touched.isdisjoint(diff)
            touched.update(diff)
            assert {k for k in fixed if fixed[k] != rows[k]} == {(1, r[i]), (1, r[j])}
            assert all(fixed[k][1] == row[1] for k, row in rows.items())
        # Every private coordinate is zero on both words. This forces w in
        # the tail and every dead r there to vanish. Complete the live bits.
        def out(side, x):
            return {a for (d, a), row in rows.items() if side == d and value(row, x)}
        assert not out(1, set()) and out(0, set()) == u and not out(1, u)
        assert out(0, u) == v and (out(1, v) == u) == (change == 0)
        if change:
            assert out(1, v) == u - {r[i]}
        if s <= 8:
            found = []
            for digits in product((0, 1), repeat=s):
                x = {r[a] for a in range(s) if digits[a]}
                y = out(0, x)
                if out(1, y) == x:
                    found.append((x, y))
            assert found == ([(set(), u)] if change else [(set(), u), (u, v)])
            tails += 2**s
        else:
            for first in range(s):
                z = first
                seen = set()
                while z < s and z not in seen:
                    seen.add(z)
                    z = beta[gamma[z]]
                assert (z >= s if change else z == first and len(seen) == s)
    assert len(touched) == 2*(s-1)*width
    return len(trials), len(touched)//2, tails


if __name__ == "__main__":
    counts = [fixture(s, pad) for s in (2, 4, 8, 16, 32, 64) for pad in (0, 11)]
    print("descriptions, disjoint changes, exhaustive tail assignments",
          tuple(map(sum, zip(*counts, strict=True))))
