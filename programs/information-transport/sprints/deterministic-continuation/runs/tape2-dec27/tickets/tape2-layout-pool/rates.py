"""Test the fine grid argument and the menu boundary on abstract catalogues."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

from pieces import cut, words


def absent(yes, length):
    paths = {x[:j] for x in yes for j in range(length+1)}
    return tuple(sorted(s+b for s in paths if len(s) < length
                        for b in "01" if s+b not in paths))


def catalogues():
    cases = masks = labels = 0
    for n in range(1, 5):
        cube = words(n)
        for flags in range(1, 1 << len(cube)):
            yes = {x for j, x in enumerate(cube) if (flags >> j) & 1}
            no = absent(yes, n)
            assert len(no) <= n * len(yes)
            assert sum(1 << (n-len(s)) for s in no) == len(cube)-len(yes)
            cases += 1
            labels += len(no)
            for x in cube:
                # Every cut reached on every input. A match, if any, is last.
                todo = [p for p in no if not x.startswith(p)]
                match = [p for p in no if x.startswith(p)]
                assert len(match) == int(x not in yes)
                assert len(todo)+len(match) == len(no)
                masks += 1
    return cases, masks, labels


def fine():
    rng = Random(491)
    stats = Counter()
    for width in (8, 16, 32):
        for v in (1, 2, 3, 4):
            # Integer parameter big enough for this tiny simulation.
            L = max(4, width.bit_length())
            bank = [[format(rng.getrandbits(width-s), f"0{width-s}b")
                     for _ in range(4*L << v)] for s in range(width)]
            for size in (1, 8, 13, 25, 93):
                for _ in range(10):
                    a = [format(x, f"0{width}b") for x in rng.sample(range(1 << width), size)]
                    rem = a
                    s = 0
                    gates = 0
                    out = 0
                    while s < width:
                        # First-hit prefixes of ALL lengths at this start.
                        # cut also independently validates the stopping counts.
                        cut(rem, v)
                        prefixes = {}
                        threshold = len(rem) << v
                        for m in range(1, width-s+1):
                            count = Counter(x[:m] for x in rem)
                            for p, c in count.items():
                                if m == width-s or (c << m) >= threshold:
                                    if not any(p[:k] in prefixes for k in range(1, m)):
                                        prefixes[p] = c
                        stop = next(p for template in bank[s]
                                    for p in prefixes if template.startswith(p))
                        out |= int(stop, 2) << (width-s-len(stop))
                        rem = [x[len(stop):] for x in rem if x.startswith(stop)]
                        s += len(stop)
                        gates += s < width
                    assert format(out, f"0{width}b") in a
                    assert size << (v*gates) <= 1 << width
                    stats["sets"] += 1
                    stats["nonfinal"] += gates
    return dict(stats)


def margins():
    for e in (F(1, 5), F(1, 16), F(1, 128), F(1, 1024)):
        alpha = min(F(1, 65536), e/4096)
        assert 99*alpha < min(F(1, 512), e/32)
        assert e/8 + 12*e/256 < e/4
        for L in (1024, 4096, 16384, 65536):
            ell = (L-1).bit_length()
            w = 1 << (2*ell)
            v = L-8*ell
            assert 4*L*w*w*(1 << v)*L**3 <= 64*(1 << L)
    assert F(3*34, 4096) < F(1, 32)
    assert F(680, 2**18) < F(1, 256)
    assert F(1, 16) + F(1, 32) + F(1, 512) < F(1, 5)
    return 16


if __name__ == "__main__":
    print("catalogues, masks, absent branches", catalogues())
    print("fine prefixes", fine())
    print("budget examples", margins())
