"""Independent finite checks for CubicMatching v2, Lemmas 4.1-4.2 and Prop. 5.4.

Run with python3 -B metrics/cubic_matching_audit.py (standard library only).
A polynomial is an XOR of sorted strings of variable letters. Repetitions
are retained. No imports from the proof producer or its checker.
"""

from itertools import combinations, product
from string import ascii_letters


def times(poly, letter):
    return frozenset("".join(sorted(m + letter)) for m in poly)


def span(variables, axioms, bound):
    """Close a formal degree-bounded PC space using degree-first elimination.

    Once pivots are distinct, only rows with leading degree below the cap
    can contribute to a parent of degree below the cap. Multiply each such
    pivot row by each variable when it first enters the basis.
    """
    pending = [frozenset(a) for a in axioms]
    pending.extend(frozenset([x, x+x]) for x in variables)
    basis = {}

    def leader(row):
        return max(row, key=lambda m: (len(m), m))

    def reduce_row(row):
        while row and (pivot := leader(row)) in basis:
            row = row ^ basis[pivot]
        return row

    while pending:
        row = reduce_row(pending.pop())
        if row:
            pivot = leader(row)
            assert len(pivot) <= bound
            basis[pivot] = row
            if len(pivot) < bound:
                pending.extend(times(row, x) for x in variables)
    return lambda goal: not reduce_row(frozenset(goal))


def carry():
    # Equation (9) after removing linear helpers. d, e, f name pair products.
    variables = "abcpquvdefsthkSTHK"
    equations = [
        "d ab", "e ac", "f bc", "p q u v", "pq uv",
        "s a b p", "h d ap bp", "t s c q", "k cs qs cq",
        "S a c u", "H e au cu", "T S b v", "K Sb Sv bv",
    ]
    goals = ["t T", "h k H K", "hk HK"]
    for cap, omit_product in [(3, False), (2, False), (3, True)]:
        axioms = [s.split() for s in equations if not (omit_product and s == "pq uv")]
        contains = span(variables, axioms, cap)
        results = [contains(s.split()) for s in goals]
        print("carry", cap, "parity only" if omit_product else "both", results)
        if cap == 3 and not omit_product:
            assert all(results)
            for identity in ("hs dp", "ch cd ep fp", "hk cdp cdq dpq epq fpq"):
                assert contains(identity.split())
        elif omit_product:
            assert not results[1]


def indicators():
    # For b <= 4, name every nonempty subset by its nonzero binary mask.
    for b in range(1, 5):
        var = " " + ascii_letters[:(1 << b)-1]
        bits = [var[1 << i] for i in range(b)]
        axioms = [[""] + ["".join(c) for k in range(1, b+1, 2)
                           for c in combinations(bits, k)]]
        for mask in range(1, 1 << b):
            high = 1 << (mask.bit_length()-1)
            if mask != high:
                axioms.append([var[mask], var[mask-high] + var[high]])
        contains = span(var[1:], axioms, max(3, b))
        assert contains([""] + bits)
        assert all(contains([x+y]) for x, y in combinations(bits, 2))
        print("indicator", b, "parity and all conflicts verified")


def sharpness(c):
    # Check each coordinate face of codimension c, including all intermediate
    # wires. The face is affine iff its value differences are linear.
    n = 2*c

    def evaluate(x):
        output, state = 0, 1
        for i in range(c):
            g = state & (x >> (2*i))
            state = 1 ^ (g & (x >> (2*i+1)))
            output = (output << 2) | (g << 1) | state
        return output

    table = [evaluate(i) for i in range(1 << n)]
    assert sum(y & 1 for y in table) % 2 == 1  # top coefficient
    covered = set()
    for fixed in combinations(range(n), c):
        directions = [1 << i for i in range(n) if i not in fixed]
        for answers in product(range(2), repeat=c):
            origin = sum(a << i for i, a in zip(fixed, answers))
            face = {origin: table[origin]}
            for bit in directions:
                delta = table[origin ^ bit] ^ table[origin]
                face.update({x ^ bit: y ^ delta for x, y in face.items()})
            if all(table[x] == y for x, y in face.items()):
                covered.update(face)
    assert len(covered) == 1 << n
    print("cover", c, "points", len(covered), "final degree", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Checks require Python assertions")
    carry()
    indicators()
    for c in range(1, 6):
        sharpness(c)
