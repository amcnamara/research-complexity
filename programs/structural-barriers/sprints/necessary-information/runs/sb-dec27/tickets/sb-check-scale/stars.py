"""Adversarial fixed lists with two witness stars, including duplicates and nested sets."""
from fractions import Fraction
from math import comb, isqrt

SIGNS = (-1, 1)
CENTER = (2, 3, 4)


def right(s, k):
    return frozenset((s, *CENTER[:k]))


def decode(bit, z):
    # One exact bit, inverted on some questions.
    return -bit if z in (1, 2, 4) else bit


def first(label, y, z, tape):
    choice = z if z in SIGNS else label[0]
    return decode(choice*y*(-1 if tape == 0 else 1), z)


def send(tiles, x, t):
    n = len(tiles)
    witness = next(i for i, (s, _) in enumerate(tiles) if s == x)
    both = min(sum(s == a for s, _ in tiles) for a in SIGNS) > t
    bits = [-x] if both else []
    return [witness]+[None]*36, bits+[1]*(n//(t+1)-len(bits))


def follow(tiles, y, t, rows, bits):
    # The observer uses its estimate only on the named row. That row's
    # two scores have labels sign(row)*y. Its unique negative entry
    # determines the update, after which the whole column is determined.
    assert len(rows) == 37 and all(r is None for r in rows[1:])
    s = tiles[rows[0]][0]
    negative = next(yp for yp in SIGNS if s*yp < 0)
    multiplier = -negative*s
    assert len(bits) == len(tiles)//(t+1)
    fit = {i: multiplier*a for i, (a, _) in enumerate(tiles)}
    if min(sum(m == b for m in fit.values()) for b in SIGNS) > t:
        # The first public split uses y' = +1.
        fit = {i: a for i, a in fit.items() if a != bits[0]}
    return {i: y*a for i, a in fit.items()}


def filter_pairs(rights, scores, vote):
    remove = set()
    for i in scores:
        for j in scores:
            if j <= i:
                continue
            common = rights[i] & rights[j]
            if not common:
                continue
            sign = vote(min(common))
            remove.update(a for a in (i, j) if scores[a] != sign)
    return {i: s for i, s in scores.items() if i not in remove}


def report(scores, t):
    default = 1 if sum(scores.values()) >= 0 else -1
    names = [i for i, s in scores.items() if s != default]
    assert len(names) <= t
    return default, names + [None]*(t-len(names))


def answer(rights, record, z):
    default, names = record
    flip = any(i is not None and z in rights[i] for i in names)
    return decode(-default if flip else default, z)


def check():
    tested = wrong = opposite = 0
    for n in (1, 2, 4, 5, 8, 16):
        t = 1+isqrt((n-1)//n.bit_length())
        for plus in range(n+1):
            for offset in (None, *range(4)):
                tiles = [(1 if i < plus else -1, 3 if offset is None else (i+offset) % 4)
                         for i in range(n)]
                rights = [right(*tile) for tile in tiles]
                for x in SIGNS:
                    true = {i for i, (s, _) in enumerate(tiles) if s == x}
                    if not true:
                        continue
                    queries = set.union(set(), *(rights[i] for i in true))
                    description = send(tiles, x, t)
                    for y in SIGNS:
                        scores = follow(tiles, y, t, *description)
                        assert true <= scores.keys() and all(scores[i] == x*y for i in true)
                        for z in queries:
                            assert sum(first((x, 1), y, z, a) != decode(x*y, z)
                                       for a in range(3)) == 1
                        for sign in SIGNS:
                            def vote(z):
                                # Evaluate both possible majorities of the
                                # common noise block, including illegal comparisons.
                                return decode(first((x, 1), y, z, int(sign > 0)), z)
                            kept = filter_pairs(rights, scores, vote)
                            message = report(kept, t)
                            assert len(message[1]) == t
                            if sign == 1:
                                assert true <= kept.keys()
                                for z in queries:
                                    assert answer(rights, message, z) == decode(x*y, z)
                                    wrong += answer(rights, report(scores, t), z) != decode(x*y, z)
                                    tested += 1
                            else:
                                opposite += sum(answer(rights, message, z) != decode(x*y, z)
                                                for z in queries)
    assert wrong and opposite
    k = 257
    error = Fraction(sum(comb(k, j)*2**(k-j) for j in range((k+1)//2, k+1)), 3**k)
    assert 16**2*error < Fraction(1, 10**5)
    print("covered readings, failures without filtering, failures on reversed block",
          tested, wrong, opposite)
    print("common majority error below 1 /", 1 // error)


if __name__ == "__main__":
    check()
