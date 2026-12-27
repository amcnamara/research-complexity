"""Finite replay on an even cycle. Truth vectors cover all 2^16 port words."""

from functools import cache
from itertools import product

V = 4
P = 4 * V
COUNT = 1 << P
ALL = (1 << COUNT) - 1


@cache
def inputs():
    # Bit w is the value at the port word encoded by the integer w.
    return [ALL // ((1 << (1 << i)) + 1) << (1 << i) for i in range(P)]


def union(words):
    ans = 0
    for word in words:
        ans |= word
    return ans


def meet(words):
    ans = ALL
    for word in words:
        ans &= word
    return ans


def port(w, a):
    # Edges w and w+1 mod 4 meet at w. The charge is at w=0.
    return 4*w + a[w] + 2*a[(w+1) % V]


def row(a):
    return [port(w, a) for w in range(V)]


def column(table):
    return sum(1 << (4*w+i+2*j)
               for w in range(V) for i, j in product(range(2), repeat=2)
               if table[w][i] ^ table[(w+1) % V][j] == (w == 0))


ROWS = [row(a) for a in product(range(2), repeat=V)]
CANON = [sum(1 << i for i in r) for r in ROWS]
TABLES = list(product(list(product(range(2), repeat=2)), repeat=V))
COLUMNS = {column(b) for b in TABLES}
U = union(meet(inputs()[i] for i in r) for r in ROWS)
VNEG = union(meet(ALL ^ inputs()[i] for i in range(P) if not (word >> i & 1))
             for word in COLUMNS)
RAW_U = union(1 << w for w in CANON)
RAW_V = union(1 << w for w in COLUMNS)


def evaluate(x, cut=None):
    wires = list(x)

    def gate(y):
        wires.append(y)
        return y

    def fold(items, conjunction):
        it = iter(items)
        val = next(it)
        for entry in it:
            val = gate(val & entry if conjunction else val | entry)
        return val

    h = fold((gate(x[w] & x[w+j]) for w in range(0, P, 4) for j in [1, 2, 3]), False)
    lo = fold((gate(h & x[i]) for i in range(4)), False)
    hi = fold((gate(h | x[i]) for i in range(0, P, 4)), True)
    z = gate(ALL ^ h if cut is None else cut[0])
    first, second = (z, z) if cut is None else cut
    a = gate(first | lo)
    b = gate(second & hi)
    # The gate for z in a uniform replay stores only its prescribed value.
    transformed = [gate(gate(a & bit) | b) for bit in x]
    out = fold((fold((transformed[i] for i in r), True) for r in ROWS), False)
    assert out == wires[-1]
    return wires, transformed


def valid(out):
    return out & U == U and not out & VNEG


def projection(word, choice):
    # Normalize the first two addresses to 0,1. Delete every tuple
    # incompatible with those values, except the forced pair at w=0.
    flipped = (choice[0], choice[1] ^ 1, 0, 0)
    out = [0] * P
    for w in range(V):
        for i, j in product(range(2), repeat=2):
            if any(e < 2 and bit != e for e, bit in [(w, i), ((w+1) % V, j)]):
                continue
            src = 4*w + (i ^ flipped[w]) + 2*(j ^ flipped[(w+1) % V])
            out[4*w+i+2*j] = word[src]
    out[0] = out[1] = ALL
    return out


def main():
    x = inputs()
    assert not U & VNEG and RAW_U & U == RAW_U and RAW_V & VNEG == RAW_V
    live, changed = evaluate(x)
    low = evaluate(x, (0, 0))[0]
    high = evaluate(x, (ALL, ALL))[0]
    assert valid(live[-1]) and valid(evaluate(x, (ALL, 0))[0][-1])
    assert low[-1] & RAW_U == 0 and high[-1] & RAW_V == RAW_V
    assert all(w & (U | VNEG) and (ALL ^ w) & (U | VNEG) for w in live)
    assert all((v & U) == (u & v & U) and (u & VNEG) == (u & v & VNEG)
               for u, v in zip(changed, x))
    # For every pair there is an unmasked true row conjunction and within
    # it a forward port. Both survive the two tested inequalities.
    assert union(meet(x[i] for i in r) for r in ROWS) == U
    assert all(not meet(x[i] for i in r) & VNEG for r in ROWS)
    assert len(live) - P == V*len(ROWS)-1 + 2*P + 8*V + 8

    counts = [0, 0, 0]
    for w in low + high:
        if not w & RAW_U:
            counts[0] += 1
        elif w & RAW_V == RAW_V:
            counts[1] += 1
        else:
            assert w in x
            counts[2] += 1
        # A common wire feeding the two connections evaluates its own
        # pointwise choice of the low and high outputs.
        assert not valid((w & high[-1]) | ((ALL ^ w) & low[-1]))
    revealed = U  # unmasked increasing DNF in the earlier example
    assert valid(evaluate(x, (revealed, revealed))[0][-1])
    pulled = []
    for choice in product(range(2), repeat=2):
        mapped = projection(x, choice)
        assert not evaluate(mapped, (0, 0))[0][-1] & VNEG
        pulled.append(evaluate(mapped, (0, 0))[0][-1])
        for b in TABLES:
            arr = [list(pair) for pair in b]
            for e, target in enumerate((0, 1)):
                if choice[e] != target:
                    arr[e].reverse()
            arr[0][1] = arr[0][0]
            arr[1][0] = 1 ^ arr[0][0]
            raw = sum(((v >> column(b)) & 1) << i for i, v in enumerate(mapped))
            assert not raw & ~column(arr)
    assert valid(union(pulled))
    print("closure sizes", U.bit_count(), VNEG.bit_count(), "pairs",
          U.bit_count()*VNEG.bit_count())
    print("raw words", RAW_U.bit_count(), RAW_V.bit_count(), "old gates", len(live)-P)
    print("uniform wire slots: row zero, column one, literal", counts)
    print("four projections passed on all words and", 4*len(TABLES), "column cases")


if __name__ == "__main__":
    main()
