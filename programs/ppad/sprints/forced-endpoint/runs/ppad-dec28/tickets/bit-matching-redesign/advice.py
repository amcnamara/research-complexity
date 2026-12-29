"""Local matching, census, and wrong-message checks for the printed family."""
from collections import Counter
from itertools import combinations, product

from products import DIGITS, STAR, positive, step


def free(d, z):
    return z == STAR or d not in (z, 3+z % 2)


def blockers(w, z):
    return {i for i, (v, e) in enumerate(zip(w, z, strict=True)) if not free(v, e)}


def message(z):
    return tuple(e >> 1 for e in z)


def pairs(bits):
    return [[(1, 4), (2 if b else 0, 3)] for b in bits]


def selection(bits):
    return tuple(0 if b else 2 for b in bits)


def erased(z, slots):
    return tuple(STAR if i in slots else e for i, e in enumerate(z))


def upper_checks():
    words_seen = counts = 0
    for r in range(1, 5):
        for z in product(range(4), repeat=r):
            bits = message(z)
            rules = pairs(bits)
            holes = []
            for w in product(DIGITS, repeat=r):
                if blockers(w, z):
                    continue
                words_seen += 1
                v = step(w, rules)
                if v is None:
                    holes.append(w)
                else:
                    assert positive(w) != positive(v)
                    assert not blockers(v, z)
                    assert step(v, rules) == w
            assert holes == [selection(bits)]
            accepted = [w for w in product((0, 1), repeat=r)
                        if w.count(1) == z.count(0) and not blockers(w, z)]
            assert accepted == [tuple(int(e == 0) for e in z)]
            counts += 1
    return words_seen, counts


def wrong_messages():
    # In bank mode also leave the two bank copies of the alleged selection
    # unmatched, giving exactly three valid projections on the eventual row.
    events = Counter()
    for r in range(1, 5):
        for z in product(range(3), repeat=r):
            for s in range(1, r+1):
                for sample in combinations(range(r), s):
                    y = erased(z, sample)
                    bits = message(y)
                    rules = pairs(bits)
                    chosen = selection(bits)
                    for bank in (False, True):
                        used = set()
                        while True:
                            current = erased(z, used)
                            if bank:
                                w = chosen
                                bad = blockers(w, current)
                                if bad:
                                    events["invalid projection"] += 1
                            else:
                                for w in product(DIGITS, repeat=r):
                                    if blockers(w, current):
                                        continue
                                    v = step(w, rules)
                                    bad = set() if v is None else blockers(v, current)
                                    if bad or v is None:
                                        break
                                else:
                                    raise AssertionError("lost balance")
                                if bad:
                                    events["failed role"] += 1
                            if not bad:
                                # Replay reached a true survivor on the upper row.
                                assert w == chosen and not blockers(w, current)
                                assert not blockers(w, y)
                                assert blockers(w, z) <= used
                                events["replay"] += 1
                                break
                            i = min(bad)
                            # In these implementations the three final survivors
                            # all project to the same word.
                            assert i in sample and i not in used
                            used.add(i)
    return events


if __name__ == "__main__":
    print("words and census tests", *upper_checks())
    print("comparison events", dict(wrong_messages()))
