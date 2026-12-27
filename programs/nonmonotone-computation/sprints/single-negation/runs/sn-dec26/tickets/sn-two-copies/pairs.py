"""Actual-axis encoding (13)-(14), with two data bits and one witness bit."""

from itertools import product

from extraction import bits, subwords

WIDTH = 1
GROUP = 4
FULL = (1 << GROUP)-1
MARK = 1 << GROUP
P = Q = 6  # private labels per side as in (9)
M = 2*(GROUP+1)+P+Q
A = P-2
B = 2+2*GROUP-2*WIDTH+Q-2
D = M-A-B-1
assert M == 22 and D == (M-1).bit_length() == 5


def given(x):
    return x.bit_count() >= 5 or (x.bit_count() >= 4 and (x & ~1).bit_count() < 4)


def record(x):
    if x.bit_count() != 4:
        return None
    if any(((x >> (2*i)) & 3) not in (1, 2) for i in range(4)):
        return None
    return x & 1, (x >> 2 & 1)+2*(x >> 4 & 1), x >> 6 & 1


def mapped(x, pair):
    rec = record(x)
    if rec is not None:
        sign, z, witness = rec
        if (pair[z][sign] >> witness) & 1:
            return 1 << z
    return FULL | MARK if given(x) else 0


def feature(s, u):
    # Each nonconstant position reads just one of the blocks.
    return ((1 << P)-1) | (s << P) | (u << (P+GROUP+1))


def test():
    pairs = anchors = patterns = sign_checks = holes = ordered = 0
    choices = [(0, 0)] + [(e, 0) for e in range(1, 4)] + [(0, e) for e in range(1, 4)]
    # Index zero is a reserved rejecting word. Both witnesses work there.
    for tail in product(choices, repeat=3):
        pair = ((3, 0),) + tail
        images = [mapped(x, pair) for x in range(256)]
        pairs += 1
        for x, code in enumerate(images):
            assert given(x) == (x.bit_count() > 4 or x.bit_count() == 4 and bool(x & 1))
            for bit in bits(x):
                assert not images[x ^ bit] & ~code
                ordered += 1
        if (0, 0) in pair:
            holes += 1
        false = [x for x in range(256) if not given(x)]
        for direction in range(2):
            def bank(x, y):
                s, u = images[x], images[y]
                return feature(u, s) if direction else feature(s, u)

            cap = max(bank(0, w).bit_count() for w in false)
            assert cap == max(bank(w, 0).bit_count() for w in false) == P+WIDTH
            t = D-(cap-A)
            assert t == WIDTH+2-1
            for w in false:
                r = bank(0, w)
                if r.bit_count() != cap:
                    continue
                assert w.bit_count() == 4 and record(w) is not None
                anchors += 1
                yes, no = set(), set()
                for x in range(256):
                    if x.bit_count() != 4:
                        continue
                    q = bank(x, 0) & ~r
                    if given(x):
                        if q.bit_count() <= t:
                            yes.add(q)
                    elif q.bit_count() < D:
                        no.update(u for u in subwords(q) if u.bit_count() <= t)
                    if record(x) is not None:
                        sign, data, witness = record(x)
                        if pair[data][sign] >> witness & 1:
                            assert q == 1 << (P+direction*(GROUP+1)+data)
                            patterns += 1
                assert not yes & no
                for data, (minus, plus) in enumerate(pair):
                    u = 1 << (P+direction*(GROUP+1)+data)
                    assert (u in yes) == bool(plus)
                    assert (u in no) == bool(minus)
                    sign_checks += 1
    print("pairs with reserved negative", pairs, "with holes", holes, "bank edges", ordered,
          "maximizers", anchors, "valid patterns", patterns, "axis signs", sign_checks)


if __name__ == "__main__":
    test()
