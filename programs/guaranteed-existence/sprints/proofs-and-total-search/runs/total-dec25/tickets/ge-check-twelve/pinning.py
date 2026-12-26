"""A second completion of the split clauses, using no direction bits.

Each Boolean function is a truth table packed into an integer. The test
enumerates all lifted target words, including both polarities of every bit.
"""

from collections import Counter
from itertools import product


def bits(n):
    return product((0, 1), repeat=n)


def table_inputs(r):
    return [sum(1 << j for j in range(1 << r) if j >> i & 1) for i in range(r)]


def image(target, coins, inputs):
    """Return all tables after substitution and the lifted failures."""
    r = len(inputs)
    full = (1 << (1 << r)) - 1
    coords, agree, wrong = [], [], []
    for i, (pin, value) in enumerate(coins):
        constant = full if value else 0
        pair = [constant, inputs[i] ^ constant]
        if pin:
            pair.reverse()
        coords.extend(pair)
        agree.extend(pair[h] ^ (0 if target[2*i+h] else full) for h in (0, 1))
        wrong.append(value != target[2*i+pin])
    if r == 1:
        pad = full if coins[0][1] else 0
        both = agree[0] & agree[1]
        return coords + [pad], [both & pad, both & (full ^ pad)]
    matched = [agree[0] & agree[1], *agree[2:-2], agree[-2] & agree[-1]]
    # Prefer mismatched pins at the first, then last block.
    # Otherwise put the fall at the first mismatch, defaulting to last.
    switches = [full]
    for block in matched[:-1]:
        if wrong[0]:
            switches.append(0)
        elif wrong[-1]:
            switches.append(full)
        else:
            switches.append(switches[-1] & block)
    switches.append(0)
    failures = [u & (full ^ v) & m
                for u, v, m in zip(switches[:-1], switches[1:], matched, strict=True)]
    return coords + switches[1:-1], failures


def check(r):
    full = (1 << (1 << r)) - 1
    inputs = table_inputs(r)
    samples = list(product(tuple(bits(2)), repeat=r))
    forced_min = len(samples)
    tested = 0
    for target in bits(2*r):
        raw = full
        for i, value in enumerate(inputs):
            raw &= value if target[2*i] != target[2*i+1] else full ^ value
        constant = Counter()
        for coins in samples:
            tables, clauses = image(target, coins, inputs)
            # A violated split clause forces the original raw violation.
            assert all((c & ~raw) == 0 for c in clauses)
            union = 0
            for c in clauses:
                assert not c & union
                union |= c
            assert union == (0 if any(target[2*i+h] != v for i, (h, v) in enumerate(coins))
                             else raw)
            for i, x in enumerate(tables):
                if x == 0 or x == full:
                    constant[i, x == full] += 1
                if i < 2*r:
                    j, h = divmod(i, 2)
                    if coins[j][0] == h:
                        assert x == full * coins[j][1]
                elif r == 1:
                    assert x == full * coins[0][1]
                else:
                    if target[coins[0][0]] != coins[0][1]:
                        assert x == 0
                    elif target[2*r-2+coins[-1][0]] != coins[-1][1]:
                        assert x == full
                    # The fall defaults to last, so no switch function
                    # depends on the last unpinned raw bit.
                    half = 1 << (r-1)
                    assert x >> half == x & ((1 << half) - 1)
            tested += 1
        worst = min(constant[i, b] for i in range(len(tables)) for b in (0, 1))
        assert 4*worst >= len(samples)
        forced_min = min(forced_min, worst)
    print("arity", r, "word/seeds", tested, "raw rows", tested*(1 << r),
          "least constant frequency", forced_min, "/", len(samples))


def overlaps():
    # A genuine term after copy projection. The padded pyramid singleton
    # supplies the source. Five further literals read one internal mismatch
    # word of the count chain. Its left step descends and its right does not.
    source = (0, 0)
    mismatch = (1, 0, 0, 0, 0, 0, 0, 0)
    surviving = Counter()
    for coins in product(tuple(bits(2)), repeat=5):
        _, failures = image(source, coins[:1], table_inputs(1))
        aux = image(mismatch, coins[1:], table_inputs(4))[0][8:]
        assert len(aux) == 5
        joint = (1 << 16)-1
        for x in aux:
            joint &= x
        surviving["source"] += bool(failures[1])
        surviving["five"] += bool(joint)
        surviving["both"] += bool(failures[1] and joint)
    total = 4**5
    assert surviving == {"source": total//2, "five": total*5//16, "both": total*5//32}
    assert surviving["both"] * 4**8 > total * 3**8
    assert surviving["both"] * total == surviving["source"] * surviving["five"]
    print("overlap", dict(surviving), "out of", total)


if __name__ == "__main__":
    for arity in (1, 2, 3, 4):
        check(arity)
    overlaps()
