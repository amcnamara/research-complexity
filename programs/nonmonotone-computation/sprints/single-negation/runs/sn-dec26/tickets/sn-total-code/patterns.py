"""Truth tables for (7)-(8), and the systematic decoder off its image."""
from itertools import product
from checks import table, tables, value, words


def signals():
    total = positive = negative = false_masks = 0
    for wires in product(tables(2), repeat=3):
        code = [sum(value(w, x) << i for i, w in enumerate(wires)) for x in words(2)]
        for f in tables(3):
            goal = table(2, lambda x: value(f, code[x]))
            for held in words(3):
                for p in words(3):
                    if p & ~held:
                        continue
                    trial = table(2, lambda x: value(f, (code[x] & ~held) | p))
                    floor = trial & table(2, lambda x: not (p & ~code[x]))
                    ceiling = trial | table(2, lambda x: code[x] & held & ~p)
                    assert floor in tables(2) and ceiling in tables(2)
                    assert floor & ~goal == goal & ~ceiling == 0
                    total += 1
                    positive += floor.bit_count()
                    negative += 4-ceiling.bit_count()
                    false_masks += int(bool(trial & ~goal) or bool(goal & ~trial))
    print("fixed patterns", total, "lower hits", positive, "upper misses", negative,
          "unmasked mismatches", false_masks)


def bitonic(v):
    if len(v) < 2:
        return v
    h = len(v)//2
    pairs = list(zip(v[:h], v[h:]))
    return (bitonic([a & b for a, b in pairs]) +
            bitonic([a | b for a, b in pairs]))


def network(v):
    if len(v) < 2:
        return v
    h = len(v)//2
    return bitonic(network(v[:h])+network(v[h:])[::-1])


def sorting():
    count = 0
    for n in range(1, 14):
        padded = 1 << (n-1).bit_length()
        for v in product((0, 1), repeat=n):
            out = network(list(v)+[0]*(padded-n))
            assert out == sorted(list(v)+[0]*(padded-n))
            assert out[padded-(n+1)//2] == (2*sum(v) >= n)
            count += 1
    print("sorting inputs", count)


def small_example():
    # Two raw bits are retained and one additional OR port is repeated.
    # h is the identity, whose comparison is a one-bit majority.
    # The second part checks a nontrivial switched answer with three
    # original copied coordinates and one original raw input.
    raw = [0, 1, 1, 1]
    n, m, q, t = 1, 3, 2, 2
    r = n + q*m
    ones = ((1 << (r-q*t))-1) << r
    zeros = ((1 << (q*t))-1) << (2*r-q*t)
    groups = [((1 << q)-1) << (n+i*q) for i in range(m)]
    branches = [(a, b, a | (b & table(3, lambda x: x.bit_count() < 2)))
                for a, b in product(tables(3), repeat=2) if not a & ~b]
    keep = [(a, b, f) for a, b, f in branches if f in tables(3) and a != f != b]
    assert keep
    # Each pair of comparable words maps to a comparable pair, with
    # the majority equal even on inconsistent and forbidden positions.
    images = []
    count = 0
    for word in words(2*r):
        high = word.bit_count() >= r
        image = sum(1 << i for i, g in enumerate(groups)
                    if not (g | ones) & ~word or (high and (g | zeros) & word))
        images.append(image)
        for i in range(2*r):
            if word & (1 << i):
                assert images[word ^ (1 << i)] & ~image == 0
        for a, b, f in keep:
            assert value(a if high else b, image) == value(f, image)
            count += 1
    # Separate pilot with one extra OR of the two raw inputs.
    for x, h in enumerate(raw):
        # n=2, q=3, t=m=1, R=5. Two one-ports, three zero-ports.
        code = x | ((7*h) << 2) | (3 << 5)
        assert int(code.bit_count() >= 5) == h
    print("two-branch functions", len(keep), "independent output checks", count)


if __name__ == "__main__":
    signals()
    sorting()
    small_example()
