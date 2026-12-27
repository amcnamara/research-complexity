"""Finite controls for the slot proof. No real-power rounding is used."""
from itertools import product
from math import comb


def subsets(values):
    for bits in product((0, 1), repeat=len(values)):
        yield frozenset(v for v, flag in zip(values, bits) if flag)


def capacity(m, c, d):
    return sum(comb(d, j)*c**(d-j)*m**j for j in range(d+1))


def arithmetic():
    rows = prunes = 0
    for u, v, t, up in product(range(1, 10), range(1, 10), range(2, 65), (0, 1)):
        add = int(up and u <= v)
        k, degree, a_size = t**v+add, t**u+add, t**v
        if degree < 5:
            continue
        m = degree-3
        if up:
            assert (degree-1)**v < k**u <= degree**v
            space = capacity(m, 2, v)
            assert (k-1)**u <= space < k**u
            prunes += int(space > (k-1)**u)
        else:
            assert degree**v <= k**u < (degree+1)**v
        for a in (1, 2, 3):
            assert capacity(m, 3-add, 2*a*v) == a_size**(2*a*u)
        rows += 1
    print("power cases, with spare preliminary capacity", rows, prunes)


def passes(slots, diagonal, good, alphabet, h):
    """Each slot is a tuple of nonempty sets of possible letter readings.
    Use the largest edit relation compatible with all successful voters.
    """
    if not diagonal <= slots or not all(any(a in w[0] for w in diagonal)
                                        for a in alphabet):
        return False
    for w in slots:
        for s in w:
            if not s or not s <= alphabet or (s & good and len(s) > 1):
                return False
        if w in diagonal and any(w[0] & good != s & good for s in w):
            return False
    for j in range(h):
        for w in slots:
            targets = [z for z in slots if all(w[i] & good == z[i] & good
                                               for i in range(h) if i != j)]
            if not all(any(a in z[j] for z in targets) for a in good):
                return False
    return True


def words():
    # At u=2, v=1, t=3 the ceiling has eight preliminary slots.
    # Two passing letters and two failing letters merged throughout.
    good, failed = frozenset([0, 1]), frozenset([2, 3])
    letters = good | failed
    readings = [frozenset([x]) for x in good]+[failed]
    all_words = list(product(readings, repeat=2))
    diagonal = {w for w in all_words if w[0] == w[1]}
    passed = [s for s in subsets(all_words) if passes(s, s & diagonal, good, letters, 2)]
    assert passed == [frozenset(all_words)] and len(passed[0]) == 9
    ordinary = {w for w in all_words if failed not in w}
    assert len(ordinary) == 4 and passes(ordinary, ordinary & diagonal, good, good, 2)
    assert not passes(ordinary, ordinary & diagonal, good, letters, 2)
    ambiguous = (good, failed)
    assert not passes(set(all_words) | {ambiguous}, diagonal, good, letters, 2)
    # With checks at only the two live letters, full preliminary coverage
    # remains necessary for any number of failed letters.
    for h in range(1, 5):
        slots = set(product(readings, repeat=h))
        diag = {w for w in slots if len(set(w)) == 1}
        assert passes(slots, diag, good, letters, h)
        for missing in slots:
            assert not passes(slots-{missing}, diag-{missing}, good, letters, h)
    print("two-digit subsets, passes, required words, capacity", 2**len(all_words),
          len(passed), len(passed[0]), capacity(6, 2, 1))


def counter(seq, radix):
    v = len(seq[0])
    if seq[0] != (0,)*v:
        return False
    for j, digits in enumerate(seq):
        if (digits == (radix-1,)*v) != (j == len(seq)-1):
            return False
        if j+1 < len(seq):
            carry = True
            for d, new in zip(digits, seq[j+1]):
                if new != (d+int(carry)) % radix:
                    return False
                carry &= d == radix-1
    return True


def counters():
    tried = valid = 0
    for t, v in [(2, 2), (3, 1), (5, 1)]:
        alphabet = list(product(range(t), repeat=v))
        for size in range(t, t**v+2):
            for seq in product(alphabet, repeat=size):
                tried += 1
                if counter(seq, t):
                    valid += 1
                    assert seq == tuple(digits[::-1] for digits in alphabet)
    assert valid == 3
    print("counter sequences, valid", tried, valid)


def directed(pairs):
    """Private binary trees of depth two, typed separately for each side."""
    edges = {}
    roles = [set() for _ in range(6)]

    def connect(x, y):
        assert x != y
        edges.setdefault(x, set()).add(y)
        edges.setdefault(y, set()).add(x)

    def leaf(a, b, side):
        p = a
        for i in range(3):
            q = (side, a, i, b >> (2-i))
            roles[i if side == 0 else 5-i].add(q)
            connect(p, q)
            p = q
        return p

    for a, b in pairs:
        connect(leaf(a, b, 0), leaf(b, a, 1))
    assert all(len(neighbors)+1 <= 5 for neighbors in edges.values())  # coding edge
    return edges, roles


def images():
    letters = set(range(3))
    tests = 0
    for pairs in subsets(list(product(letters, repeat=2))):
        graph, roles = directed(pairs)
        for source in subsets(list(letters)):
            for rev in (False, True):
                s = source
                for color in (roles[::-1] if rev else roles)+[letters]:
                    s = color & {y for x in s for y in graph.get(x, ())}
                expected = ({a for a, b in pairs if b in source} if rev
                            else {b for a, b in pairs if a in source})
                assert s == expected
                tests += 1
    print("directed images and preimages", tests)


if __name__ == "__main__":
    arithmetic()
    words()
    counters()
    images()
