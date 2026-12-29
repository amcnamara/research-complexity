"""Small finite controls for a single projected reply in a positive circuit."""

from itertools import product


def form(a, x):
    return (a & x).bit_count() % 2


def values(mask):
    return [x for x in range(4) if mask >> x & 1]


def subs(mask):
    return [u for u in range(16) if not u & ~mask]


def positive(a, b):
    # All words in the affine hull, using only ANDs and ORs on membership flags.
    def present(word, left, right):
        return all(any(left[f][j] and right[f][j ^ form(f, word)] for j in range(2))
                   for f in range(4))

    def signs(mask):
        return [[any(form(f, x) == j and mask >> x & 1 for x in range(4))
                 for j in range(2)] for f in range(4)]

    left, right = signs(a), signs(b)
    return sum(1 << x for x in range(4) if present(x, left, right))


def check():
    plus = {(i, j): positive(i, j) for i, j in product(range(16), repeat=2)}
    totals = partial = exact = good = silence = nontrivial = 0
    for i, j in product(range(16), repeat=2):
        raw = {x ^ y for x in values(i) for y in values(j)}
        closure = set(values(plus[i, j]))
        assert raw <= closure
        nontrivial += raw != closure
    for e, f, h, b in product(range(8), repeat=4):
        totals += 1
        fibers = [0]*4
        tagged = []
        for x in range(8):
            r = 2*form(e, x)+form(f, x)
            a, z = form(h, x), form(b, x)
            fibers[r] |= 1 << (2*a+z)
            tagged.append((r, a, z))
        onto = all(fibers)
        unique = len({(r, a) for r, a, _ in tagged}) == 8
        if unique:
            good += 1
            for r, a, z in tagged:
                for q in subs(fibers[r]):
                    flags = (q >> (2*a)) & 3
                    assert flags in (0, 1 << z)
                    silence += flags == 0
                    if q == fibers[r]:
                        assert flags == 1 << z
        for r, t in product(range(4), repeat=2):
            correct = fibers[r ^ t]
            if onto:
                assert plus[fibers[r], fibers[t]] == correct
                exact += 1
            for left in subs(fibers[r]):
                for right in subs(fibers[t]):
                    assert not plus[left, right] & ~correct
                    partial += 1
    print("systems, partial sums, full onto sums, injective, silent, strict hulls")
    print(totals, partial, exact, good, silence, nontrivial)


def counterexamples():
    # First two bits name the fiber, third bit is the sender label.
    x = 1
    sender = lambda y: form(4, y)
    receiver = lambda y: form(5, y)
    fiber = [v for v in range(8) if v % 4 == x % 4]
    assert {sender(v) for v in fiber if sender(v) == sender(x)} == {0}
    assert {sender(v) for v in fiber if sender(v) == receiver(x)} == {1}
    assert {sender(v) for v in fiber if form(0, v) == form(0, x)} == {0, 1}
    # Correct label with wrong right side need not give the right data bit.
    assert form(1, x) == 1
    assert {form(1, v) for v in range(8) if v % 4 == 0 and sender(v) == sender(x)} == {0}


if __name__ == "__main__":
    counterexamples()
    check()
