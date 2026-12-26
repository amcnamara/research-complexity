"""Apply the projected interpolant to concrete ordinary and dual signals."""

from itertools import product
from replay import bit, book, build, columns


def raw_words(c, dual, full, xx):
    xmask, ymask, positions = book(c)
    first, second = (ymask, xmask) if dual else (xmask, ymask)
    for w in (first, second):
        inp = [full * bit(w, i) for i in range(4)]
        inp.extend(full * (bit(c, i) == v) for i in range(2) for v in (0, 1))
        inp.extend(xx[i] if bit(positions, i) == j else 0
                   for i in range(4) for j in range(2))
        yield [a ^ (full if dual else 0) for a in inp] + [0, full]


def call(spec, arguments, inputs, full):
    raw = [0] * spec["N"]
    coords = [0,1,2,3] + [v for pair in spec["rails"] for v in pair] + spec["data"]
    for target, source in zip(coords, arguments, strict=True):
        raw[target] = inputs[source]
    return spec["net"].evaluate(raw, full)


def project_tests():
    spec = build(False)
    full, xx = columns(4)
    original = tuple(range(16))
    # Positions 0..3 are guard ports, 4..7 are index rails, 8..15 are
    # row slots, 16 and 17 are constants at input of the inner function.
    guard_maps = [original[:4], (1,0,3,2), (16,17,16,17), (16,)*4,
                  (4,5,6,7), (9,10,4,17), (12,14,8,8), (11,16,8,16)]
    index_maps = [original[4:8], (5,4,6,7), (5,4,7,6), (0,1,2,3),
                  (8,10,12,14), (9,11,13,15), (8,11,6,7), (0,6,1,7), (8,11,17,16)]
    for c in range(4):
        index_maps.append(tuple(16 + (bit(c, i)==b) for i in range(2) for b in (0,1)))
    slot_maps = [original[8:], original[8:][::-1], original[8:12]*2,
                 (12,13,14,15,0,5,11,11), (8,)*8]
    n = skip = changed = mixed = claims = 0
    for c, dual in product(range(4), (False, True)):
        lo, hi = raw_words(c, dual, full, xx)
        X, Y, _ = book(c)
        for w, addr, data in product(guard_maps, index_maps, slot_maps):
            route = w + addr + data
            l, h = [call(spec, route, x, full) for x in (lo, hi)]
            w0, w1 = l[spec["W"]], h[spec["W"]]
            escape, drop = 0, 0
            for i in range(4):
                if not bit(Y, i):
                    escape |= h[i]
                if bit(X, i):
                    drop |= ~l[i] & full
            # Discard the whole key if property 2 fails at even one x.
            if w0 & ~escape or ~w1 & ~drop & full:
                skip += 1
                continue
            n += 1
            L, U = l[spec["L"]], h[spec["U"]]
            mask = L & ~U
            terms = [0]*len(spec["a"])
            used = 0
            for other in range(4):
                if c == other:
                    continue
                test = full
                for i in range(2):
                    test &= l[spec["rails"][i][bit(other, i)]]
                if not test & mask:
                    continue
                used += 1
                idx = book(other)[2]
                a,b,z,d = [l[spec["data"][2*i+bit(idx,i)]] for i in range(4)]
                g = a | b
                values = [a,b,z,d,g,g & z,g & d,g & (z | d)]
                for i, v in enumerate(values):
                    terms[i] |= test & v
            changed += used > 0
            mixed += used > 1
            for name in ("a","b"):
                for i, node in enumerate(spec[name]):
                    mid = U | (L & ((w0 & terms[i]) if name == "a" else (w1 | terms[i])))
                    lower, upper = l[node], h[node]
                    if dual:
                        lower, upper, mid = full ^ upper, full ^ lower, full ^ mid
                    assert not (lower & ~mid or mid & ~upper)
                    for j, truth in enumerate(xx):
                        assert not (((mid & ~truth) << (1 << j)) & ~mid)
                    claims += 1
    assert mixed and changed and skip
    print("good index and route pairs", n, "discarded", skip,
          "with active changes", changed, "several new indices", mixed)
    print("gate interpolants", claims, "words per interpolant", 16)


if __name__ == "__main__":
    project_tests()
