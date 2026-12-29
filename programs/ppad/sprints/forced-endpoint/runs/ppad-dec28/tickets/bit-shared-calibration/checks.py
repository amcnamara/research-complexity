"""Finite examples for Failure.lean and the tagged printing, and the extensional examples."""
from functools import lru_cache
from itertools import product

BITS = (0, 1)
WORDS = range(4)
TABLES = range(16)
TAGS = tuple(product(BITS, repeat=3))


def bit(table, index):
    return (table >> index) & 1


def answers(succ, pred):
    assert pred[0] == 0 and succ[0] != 0
    return {x for x in WORDS if pred[succ[x]] != x or (x and succ[pred[x]] != x)}


def local():
    valid = answers([x | 1 for x in WORDS], [x & ~1 for x in WORDS])
    aux = answers([3, 1, 2, 3], [0, 1, 2, 0])
    assert valid == {1, 2, 3} and aux == {3}

    # Every possible truth table on the joint four raw bits, no factorization.
    full = (1 << 16) - 1
    v_mask = sum(1 << (4 * x + y) for x in valid for y in aux)
    joint_count = 0
    for c, b in product(TABLES, BITS):
        d_mask = sum(1 << (4 * x + 3) for x in WORDS if bit(c, x) == b)
        missed = all(bit(c, x) != b for x in valid)

        def works(h):
            return (v_mask & h) == 0 and (d_mask & h) == d_mask

        assert works(full ^ v_mask) == works(d_mask) == missed
        number = sum(works(h) for h in range(1 << 16))
        expected = 1 << (16 - (d_mask | v_mask).bit_count()) if missed else 0
        assert number == expected
        joint_count += 1 << 16

    # A variable predicate on a fixed graph, then a variable separator
    # on the same known forced miss. Mixed complementary queries can
    # require different witnesses on the two requests.
    for f in WORDS:
        c = 1 | (f << 2)
        assert bit(c, 1) == 0 and bit(c, 0) == 1
        attained = any(bit(c, x) for x in valid)
        assert attained == (f != 0)
        assert (bit(c, 0) and all(not bit(c, x) for x in valid)) == (f == 0)
        # On two copies of C and its complement both source predictions
        # need C(x)=1. Also test the mixed, incoherent predictions (1,1).
        for b in BITS:
            meeting = any(bit(c, x) and bit(c ^ 15, y) == b
                          for x, y in product(valid, repeat=2))
            assert meeting == attained
            if b:
                assert not any(bit(c, x) and bit(c ^ 15, x) for x in valid)
    print("joint truth tables checked", joint_count, "local matrices", len(WORDS))


# One unary length m=1. The graph header gives (a,1) and (a,0)
# in a fixed layout (copy a, append the indicated bit).
GRAPH = "10"
WIDTH = 13  # opcode, left, right
LENGTH = 801
OPCODES = ("0", "1", "A", "O", "N", "X")


def gate(op, left=0, right=0):
    return f"{OPCODES.index(op):03b}{left:05b}{right:05b}"


def frame(payload, length=LENGTH):
    size = len(payload)
    assert 2 * size + 1 <= length
    return "1" * size + "0" + payload + "0" * (length - 2 * size - 1)


def data(u):
    size = u.index("0")
    return u[size + 1:2 * size + 1]


@lru_cache(None)
def template(matrix, i, y, s):
    # Program constants hold the whole four-bit table of A_i.
    # The first three gates encode the tag. The y gate drives the row mux.
    gates = [gate(str(v)) for v in (i, y, s)]
    gates += [gate(str(bit(matrix, j))) for j in WORDS]

    def add(op, x, z=0):
        gates.append(gate(op, x, z))
        return len(gates) + 1  # inputs 0=a, 1=z

    def mux(selector, low, high):
        return add("O", add("A", add("N", selector), low), add("A", selector, high))

    value = mux(3, mux(1, 5, 6), mux(1, 7, 8))
    ghost = add("N", add("O", 0, 1))
    raw = add("O", ghost, add("A", 0, add("N", value)))
    masked = add("A", 2, add("N", 2))
    out = add("X", 4, add("O", raw, masked))
    assert out < 32
    return frame(GRAPH + "".join(gates))


def recognize(u, matrices):
    if len(u) != LENGTH or "0" not in u:
        return None
    payload = data(u)
    fields = [payload[2 + j * WIDTH:5 + j * WIDTH] for j in range(3)]
    if not all(x in ("000", "001") for x in fields):
        return None
    i, y, s = (int(x, 2) for x in fields)
    if u == template(matrices[i], i, y, s):
        return (i, y, s)
    return None


@lru_cache(None)
def evaluate(u, x):
    payload = data(u)
    assert payload.startswith(GRAPH) and (len(payload) - 2) % WIDTH == 0
    values = [x >> 1, x & 1]
    for start in range(2, len(payload), WIDTH):
        code = payload[start:start + WIDTH]
        op = OPCODES[int(code[:3], 2)]
        v = values[int(code[3:8], 2)]
        w = values[int(code[8:], 2)]
        values.append({"0": 0, "1": 1, "A": v & w, "O": v | w,
                       "N": 1 - v, "X": v ^ w}[op])
    return values[-1]


def votes(u, matrices):
    tag = recognize(u, matrices)
    if tag is None:
        return (evaluate(u, 1),) * 2
    i, _, s = tag
    return tuple(s ^ (i == j) for j in BITS)


def good_row(matrix, y):
    return all(bit(matrix, 2 * y + z) for z in BITS)


def tags():
    distinct = set()
    changes = 0
    retags = 0
    disjoint = 0
    lists = 0
    for matrices in product(TABLES, repeat=2):
        positive = [any(good_row(m, y) for y in BITS) for m in matrices]
        missed = [0, 0]
        attained = [0, 0]
        expected = {template(matrices[i], i, y, s): (i, y, s) for i, y, s in TAGS}
        assert len(expected) == len(TAGS)
        for index, (i, y, s) in enumerate(TAGS):
            u = template(matrices[i], i, y, s)
            assert recognize(u, matrices) == (i, y, s)
            actual = [evaluate(u, x) for x in WORDS]
            assert actual[0] == 1 - s and actual[1] == s
            assert actual[2:] == [s ^ (1 - bit(matrices[i], 2 * y + z)) for z in BITS]
            b = votes(u, matrices)
            assert set(b) == set(BITS)
            for j in BITS:
                if b[j] in actual[1:]:
                    attained[j] |= 1 << index
                if i == j and good_row(matrices[i], y):
                    missed[j] |= 1 << index
            # Test every bit. Changing a selector can itself produce a
            # different canonical tag. Only exact new templates may pass.
            for pos, old in enumerate(u):
                alt = u[:pos] + str(1 - int(old)) + u[pos + 1:]
                assert recognize(alt, matrices) == expected.get(alt)
                changes += 1
                retags += alt in expected
            if u in distinct:
                continue
            distinct.add(u)
            # Same raw predicate at another length, and a fresh identity
            # output gate at this length, use the true witness fallback.
            p = data(u)
            out = (len(p) - 2) // WIDTH + 1
            rewritten = frame(p + gate("A", out, out))
            for alt in (rewritten, u + "0", u[:-1]):
                assert recognize(alt, matrices) is None
                assert [evaluate(alt, x) for x in WORDS] == actual
                assert votes(alt, matrices) == (s, s)
        assert [bool(x) for x in missed] == positive
        disjoint += not all(positive)
        for j, subset in product(BITS, range(1 << len(TAGS))):
            # Actual independent witnesses vs. predicted explicit row obstruction.
            assert (subset & attained[j] == subset) == (subset & missed[j] == 0)
            lists += 1
        for c in BITS:
            assert votes(frame(GRAPH + gate(str(c))), matrices) == (c, c)
    assert disjoint == 207 and len(distinct) == 128
    print("printed tags", len(distinct), "bits each", LENGTH, "mutations", changes, "retags", retags)
    print("disjoint pairs", disjoint, "overlapping", 256 - disjoint, "subset checks", lists)


def invariant_tests():
    # One-bit NP rows, m=1, n=6. Enumerate every forced function
    # through its invalid-name table, and all pairs of row predicates.
    n = 6
    d = 2 * n + 1
    words = range(1 << n)
    succ = list(words)
    pred = list(words)
    succ[0], pred[d] = d, 0
    for a in range(d+1, 1 << n, 2):
        succ[a], pred[a+1] = a+1, a
    valid = {x for x in words if pred[succ[x]] != x or (x and succ[pred[x]] != x)}
    assert valid == set(range(d, 1 << n))
    hits = {games: set() for games in product(WORDS, repeat=2)}
    all_ones = (1 << (1 << n)) - 1
    total = 0
    for b, mask in product(BITS, range(1 << d)):
        c = (all_ones if b else 0) ^ mask
        assert all(bit(c, x) == b for x in valid)
        i, y = bit(c, 1), bit(c, 2)
        for games, bad in hits.items():
            predictions = [bit(c, d)] * 2
            if bit(games[i], y):
                predictions[i] = bit(c, 0)
            bad.update(j for j in BITS if predictions[j] != b)
            total += 1
    for games, bad in hits.items():
        assert bad == {i for i in BITS if games[i]}
    print("extensional forced function and matrix pairs", total,
          "disjoint menus", sum(len(bad) < 2 for bad in hits.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable Python assertions")
    local()
    tags()
    invariant_tests()
