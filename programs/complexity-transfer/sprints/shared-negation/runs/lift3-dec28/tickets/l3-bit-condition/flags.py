"""Exhaustive small tests on signed rows with a one-dimensional difference."""
from itertools import product


def bits(x, n=3):
    return tuple(x >> i & 1 for i in range(n))


def xor(a, b):
    return [{x ^ y for x in u for y in v} for u, v in zip(a, b)]


def flags(values):
    return [{bits(x)[i] for x in values} for i in range(3)]


def branch(rows, j, guess, query, offset=True):
    # First two coordinates are the long label. The third is payload.
    norm = [flags([x ^ (bits(x)[j]*guess) for x in options]) for options in rows]
    ret = [set() for _ in range(4)]
    if not all(all(v) for v in norm):
        return ret
    a = flags([0])
    for k in (1, 2):
        if query & k:
            a = xor(a, norm[k])
    if offset:
        a = xor(a, norm[0])
    for h in range(4):
        z = xor(a, flags([bits(h)[j]*guess]))
        if all(bits(h)[i] in z[i] for i in range(2)):
            ret[h] = z[2]
    return ret


def meet(rows, delta, y, offset=True, bank=(0, 1)):
    result = [{0, 1} for _ in range(4)]
    for j, guess in product(bank, {0, delta}):
        for a, b in zip(result, branch(rows, j, guess, y, offset)):
            a &= b
    return result


def check():
    total = full = missing = 0
    for d, a, b in product((1, 2, 3, 5, 6, 7), range(8), range(8)):
        for rank_one in (False, True):
            space = (0, d) if rank_one else (0,)
            base = [[u ^ w for w in space] for u in (0, a, b)]
            for masks in product(range(1 << len(space)), repeat=3):
                rows = [[x for i, x in enumerate(v) if m >> i & 1]
                        for m, v in zip(masks, base)]
                for y in range(4):
                    x = (a if y & 1 else 0) ^ (b if y & 2 else 0)
                    actual = [set() for _ in range(4)]
                    for w in space:
                        actual[(x ^ w) & 3].add((x ^ w) >> 2)
                    ans = meet(rows, d, y)
                    assert all(r <= s for r, s in zip(ans, actual))
                    total += 1
                    if rows == base:
                        full += 1
                        assert ans == actual
                    missing += not any(ans)
    # One reliable bit, one deficient bit. The unit has opposite payloads.
    rows = [[0, 5], [0, 5], [0, 5]]
    assert meet(rows, 5, 1)[0] == {0}
    assert meet(rows, 5, 1, bank=(1,))[0] == {0, 1}
    assert meet(rows, 5, 0)[1] == {1}
    assert meet(rows, 5, 0, offset=False)[1] == set()
    assert meet([[0], [0], [0]], 5, 1)[1] == set()
    # Without zero as a candidate, a missing label could be invented at low rank
    # if the separating bank consists of the single informative bit.
    assert branch([[0], [0], [0]], 0, 5, 1)[1] == {1}
    print(dict(queries=total, full=full, silent=missing, controls=6))


if __name__ == "__main__":
    check()
