"""Check the proposed two-input identities as truth tables on whole tiny cubes."""
from itertools import product
from functools import lru_cache


@lru_cache(maxsize=10)
def columns(m):
    vertices = 1 << m
    ones = (1 << vertices) - 1
    # Column i, alternating equal runs of zero and one.
    return ones, tuple(ones // ((1 << (1 << i)) + 1) << (1 << i) for i in range(m))


def mask_values(x):
    return sum(v << i for i, v in enumerate(x))


def identity(g, width, active, source, bank):
    """One column per literal argument. The input constants are fixed per print."""
    d = g.bit_length() - 1
    assert g == 1 << d
    m = (g + 1) * width + d + 3 * g + 1
    ones, old = columns(m)
    S, P = "successor", "predecessor"

    def proposal(x, which):
        forward = which == S
        tag = x[1]
        out = [ones, tag, ones] if forward else [tag, tag, 0]
        out += [ones ^ tag if forward and v else 0 for v in source]
        pos = 3 + width
        address = x[pos:pos + d]
        pos += d
        out += list(address) if forward else [tag & w for w in address]
        tree = [0, tag] + list(x[pos:pos + 2 * g - 2])
        pos += 2 * g - 2
        for i in range(2, 2 * g):
            literal = address[i.bit_length() - 2] ^ (0 if i & 1 else ones)
            out.append((tree[i // 2] & literal) if forward else tag & tree[i])
        for j in range(g):
            q = x[pos + j]
            invalid = 0 if j in active else tree[g + j] & (ones ^ q)
            out.append(invalid if forward else tag & q)
        for j in range(g):
            out += [tree[g + j] if bit else 0 for bit in bank[j][int(forward)]]
        assert len(out) == m
        return out

    def group_word(j, phase):
        leaf = g + j
        addr = tuple(map(int, f"{j:0{d}b}")) if d else ()
        branch = {leaf >> k for k in range(d)}
        tree = tuple(int(i in branch) for i in range(2, 2 * g))
        data = tuple(b for i in range(g)
                     for b in (bank[i][phase] if i == j else (0,) * width))
        return ((1, 1, phase) + (0,) * width + addr + tree + (0,) * g + data)

    head = mask_values((1, 0, 1) + source)
    tails = {0, *(mask_values(group_word(i, 0)) for i in active)}
    heads = {head, *(mask_values(group_word(i, 1)) for i in active)}
    assert len(tails) == len(heads) == len(active) + 1 and tails.isdisjoint(heads)
    assert all(v & 1 for v in (tails | heads) - {0})
    outputs = proposal(old, S)
    inputs = proposal(old, P)
    assert all(not (c & 1) for c in inputs)
    assert mask_values([c & 1 for c in outputs]) == head
    for values, expected in ((proposal(outputs, P), tails), (proposal(inputs, S), heads)):
        equal = ones
        for a, b in zip(old, values):
            equal &= ones ^ a ^ b
        assert equal == sum(1 << v for v in expected)
    return (tails | heads) - {0}


def independent_data():
    cases = 0
    for g, width in [(1, 2), (2, 1), (2, 2)]:
        strings = tuple(product((0, 1), repeat=width))
        for row in product(strings, repeat=2 * g + 1):
            bank = list(zip(row[1::2], row[2::2]))
            for enabled in range(1 << g):
                active = {j for j in range(g) if enabled >> j & 1}
                assert len(identity(g, width, active, row[0], bank)) == 2 * len(active) + 1
                cases += 1
    print("full two-input table checks", cases)


def common_rule():
    def row(source, first_pair, enabled):
        bank = [(tuple([v]), tuple([w])) for v, w in [first_pair] + [(0, 0)] * 3]
        return identity(4, 1, enabled, (source,), bank)

    A = row(0, (0, 0), {0})
    B = row(0, (1, 1), {0, 1})
    C = row(1, (0, 1), {0, 2, 3})
    assert [len(A), len(B), len(C)] == [3, 5, 7]
    assert not A & B & C
    joints = []
    for meet in (A & B, A & C, B & C):
        (x,) = meet
        joints.append(x)
    universe = sorted(A | B | C)
    for labels in product((0, 1), repeat=len(universe)):
        f = dict(zip(universe, labels))
        majority = int(sum(f[x] for x in joints) >= 2)
        assert all(majority in {f[x] for x in E} for E in (A, B, C))
    print("Boolean labels on 3, 5, 7 answers", 1 << len(universe))


if __name__ == "__main__":
    assert __debug__
    independent_data()
    common_rule()
