"""Check the blockwise construction and subsequent sparse extraction.

Parameters in (9): two copies, three core bits per copy, weight cap 1.
Each side has two omission blocks of length two and two filler labels.
Check all short supports after projecting away the ignored private bank.
"""

from itertools import product
from extraction import bits, offers, subwords

R = 2
ELL = 6
WIDTH = 2
P = Q = 6
DL = DR = 2
M = ELL+R+P+Q
A = P-DL
B = R+ELL-WIDTH+Q-DR
D = M-1-A-B
assert (M, A, B, D) == (20, 4, 10, 5) and D == (M-1).bit_length()
CORE = (1 << ELL)-1
MARK = 3 << ELL
FULL = (1 << M)-1
ONES = 63 << (ELL+R)


def verdict(tab, u):
    if u.bit_count() > 1:
        return None
    return tab[u.bit_length()]  # Zero has index zero.


def rows(tab, z, witness, right):
    # One verifier bit per block. Accept a prescribed side if its witness
    # is the parity of the (possibly empty) selected block's index.
    blocks = (z & 7, z >> 3)
    if any(x.bit_count() > 1 for x in blocks):
        return False
    ok = [verdict(tab, x) == int(not right) and (x.bit_length() & 1) == (witness >> i & 1)
          for i, x in enumerate(blocks)]
    return all(ok) if right else any(ok)


def accepts(tab, z, aux, right):
    # Only positive threshold tests in the layer circuit. Even on a wrong
    # layer the simulated verifier never gets exactness for free.
    for i in range(WIDTH+1):
        j = ELL-i if right else i
        filler = i if right else WIDTH-i
        req = ((1 << filler)-1) << 4
        if z.bit_count() < j or aux & req != req or not (aux & 3 and aux & 12):
            continue
        # Complement of core coordinate c via threshold on the other five.
        neg = sum(1 << c for c in range(ELL) if (z & ~(1 << c)).bit_count() >= j)
        pos = z
        if right:
            pos, neg = neg, pos
        # Both polarities for each omission index (length-two blocks).
        plus = (aux & 1) | ((aux >> 1) & 2)
        minus = ((aux >> 1) & 1) | ((aux >> 2) & 2)
        # Evaluate the verifier in positive DNF on both sets of rails.
        for inp in subwords(pos):
            if (inp | neg) != CORE:
                continue
            for witness in subwords(plus):
                if witness | minus != 3:
                    continue
                if inp.bit_count() != i or rows(tab, inp, witness, right):
                    return True
    return False


def short(tab, right):
    # A single marker suffices on the left and is mandatory on the
    # right along with the other marker. Left marker supersets are automatic.
    out = set() if right else set(bits(MARK))
    for core, aux in product(range(64), repeat=2):
        size = core.bit_count()+aux.bit_count()
        if size > (B-R if right else A):
            continue
        if accepts(tab, core, aux, right):
            if right:
                out.add(core | MARK | (aux << (ELL+R+P)))
            else:
                out.add(core | (aux << (ELL+R)))
    return out


def feature(tab, x):
    if x.bit_count() >= 2:
        return 7
    return x if verdict(tab, x) is not None else 0


def encode(tab, x, y):
    u, v = feature(tab, x), feature(tab, y)
    return ONES | u | (v << 3) | (int(u == 7) << 6) | (int(v == 7) << 7)


def run():
    cases = covered = across = points = forced = 0
    for data in product((False, True, None), repeat=3):
        tab = (False,) + data
        cases += 1
        us, vs = short(tab, False), short(tab, True)
        assert all(s & t for s in us for t in vs)
        across += len(us)*len(vs)
        left = lambda z: any(not s & ~z for s in us)
        zero = lambda z: any(not t & z for t in vs)
        f = [x.bit_count() >= 2 or bool(verdict(tab, x)) for x in range(8)]
        for x, y in product(range(8), repeat=2):
            z = encode(tab, x, y)
            assert left(z) == (f[x] or f[y]) != zero(z)
            covered += 1
        # For each maximizing rejecting anchor, perform (7)-(8).
        axes = [encode(tab, x, 0) for x in range(8)]
        anchors = {encode(tab, 0, v) for v in range(8) if not f[v]}
        cap = max(z.bit_count() for z in anchors)
        for r in anchors:
            if r.bit_count() != cap:
                continue
            words = []
            for x, s in enumerate(axes):
                z = s & ~r
                # Ignore outside coordinates identically zero on this axis.
                outside = (7 | (1 << 6)) & ~r
                assert not z & ~outside
                t = D-(cap-A)
                def low(mask):
                    return bool(mask & MARK) or accepts(tab, mask & CORE,
                                                       (mask & ONES) >> 8, False)
                high = bool((r | z) & MARK) or not accepts(
                    tab, CORE & ~(r | z), (FULL ^ (r | z)) >> (ELL+R+P), True)
                mid = all(any(low((s & r) | p) for p, _ in row)
                          for row in offers(z, outside, D, t))
                assert not high or f[x]
                # Use one additional position to mark a full output.
                image = (outside | (1 << M)) if high else (z if mid else 0)
                words.append(image)
                if not high:
                    assert image.bit_count() <= D-1
                    assert left(r | image) == f[x] != zero(r | image)
                    forced += 1
                points += 1
            assert words[0] == 0
            assert all(not (words[x] & ~words[y]) for x in range(8)
                       for y in range(8) if not x & ~y)
    print("partial tables", cases, "opposite supports", across, "raw pairs", covered,
          "sparse conversion points", points, "nonfull", forced)


if __name__ == "__main__":
    run()
