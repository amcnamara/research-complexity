"""Checks for the affine slice obstruction from a freely selected absent value."""
from collections import Counter
from random import Random

from recode import bank, bitonic, odd_even, bits, check, encode, flip, order, reference, verifier


def parameters(p):
    w = (p-1).bit_length()
    return w, p//w, (p//w).bit_length()


def blocks(x, p):
    w, m, _ = parameters(p)
    return {(x >> (w*i)) & ((1 << w)-1) for i in range(m)}


def extensions(x, p):
    _, m, _ = parameters(p)
    return set(range(m+1))-blocks(x, p)


def printed(p):
    # Inputs are public table then selector. A negative literal is -(pin+1).
    w, m, s = parameters(p)
    gates, n = [], p+s

    def gate(op, *args):
        gates.append((op, args))
        return n+len(gates)-1

    def neg(i):
        return -i-1

    def equal(i, j):
        both = gate("and", i, j)
        neither = gate("and", neg(i), neg(j))
        return gate("or", both, neither)

    allowed = []
    for u in range(m+1):
        allowed.append(gate("and", *[p+j if bit else neg(p+j)
                                      for j, bit in enumerate(bits(u, s))]))
    valid = gate("or", *allowed)
    avoid = []
    for i in range(m):
        same = [equal(w*i+j, p+j) if j < s else neg(w*i+j) for j in range(w)]
        avoid.append(neg(gate("and", *same)))
    out = gate("and", valid, *avoid)
    levels, uses = [0]*n, Counter([out])
    for _, args in gates:
        pins = [j if j >= 0 else neg(j) for j in args]
        uses.update(pins)
        levels.append(1+max(levels[j] for j in pins))

    def apply(planes, mask):
        vals = planes[:]
        for op, args in gates:
            v = mask if op == "and" else 0
            for j in args:
                a = vals[j] if j >= 0 else vals[neg(j)] ^ mask
                v = v & a if op == "and" else v | a
            vals.append(v)
        return vals[out]

    return apply, (levels[out], sum(uses.values()), max(uses.values()))


def exhaustive(p):
    test, cost = printed(p)
    w, m, s = parameters(p)
    size = 1 << p
    mask = (1 << size)-1
    planes = []
    for j in range(p):
        pattern = "1"*(1 << j)+"0"*(1 << j)
        planes.append(int(pattern*(size//len(pattern)), 2))
    seen, total, rejected = 0, 0, 0
    for u in range(1 << s):
        actual = test(planes+[mask*b for b in bits(u, s)], mask)
        expected = int("".join(str(int(u in extensions(x, p)))
                               for x in reversed(range(size))), 2)
        assert actual == expected
        if u > m:
            assert actual == 0
            rejected += size
        else:
            assert actual.bit_count() == ((1 << w)-1)**m << (p-w*m)
            total += actual.bit_count()
            seen |= actual
            # The lower bound on the codimension is attained for a fixed u.
            opposite = 1-(u & 1)
            requires = mask
            for i in range(m):
                requires &= planes[w*i] if opposite else mask ^ planes[w*i]
            assert requires.bit_count() == 1 << (p-m) and requires & actual == requires
    assert seen == mask
    print(p, "width/blocks/selector", (w, m, s), "depth/ports/fanout", cost,
          "accepted", total, "invalid selectors rejected", rejected,
          "multiplicity", sorted(Counter(len(extensions(x, p)) for x in range(size)).items()))


def affine():
    # Every proper hyperplane at p=4 and sampled high-dimensional flats at p=16.
    for p in (4, 16):
        w, m, _ = parameters(p)
        rng = Random(2812)
        trials = [(a,) for a in range(1, 16)] if p == 4 else [
            tuple(rng.randrange(1 << p) for _ in range(m-1)) for _ in range(32)]
        count = 0
        for normals in trials:
            fixed = {}
            for x in range(1 << p):
                output = tuple((a & x).bit_count() & 1 for a in normals)
                fixed.setdefault(output, [set() for _ in range(m)])
                for j in range(m):
                    fixed[output][j].add((x >> (j*w)) & ((1 << w)-1))
            assert all(any(len(s) == 1 << w for s in proj) for proj in fixed.values())
            count += len(fixed)
        print(p, "flats with at least one full block", count)


def compose(schedule):
    p = 16
    t = bank(p, schedule)
    perm = order(t)
    circuit, _ = verifier(t, perm)
    z = [0, 4, 8, 12, 1, 5, 9, 13]*2
    rows, accept = [], []
    totals = Counter()
    for x in (0, 0x3210, 0xAAAA, 0xFFFF):
        for j in range(p):
            names = z.copy()
            names[j] ^= 1
            e = encode(t, perm, reference(t, names, bits(x, p)))
            rows += [e, flip(e, len(e)-p+j)]
            accept += [True, False]
            totals[len(extensions(x, p))] += 1
    check(*circuit, rows, accept)
    assert min(totals) == 1 and max(totals) == 5
    print(schedule.__name__, "valid/false", sum(accept), accept.count(False),
          "copies of valid history", dict(totals))


if __name__ == "__main__":
    for size in (4, 16):
        exhaustive(size)
    affine()
    for route in (bitonic, odd_even):
        compose(route)
