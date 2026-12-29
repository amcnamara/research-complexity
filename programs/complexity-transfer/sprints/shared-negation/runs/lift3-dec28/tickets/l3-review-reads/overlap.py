"""Exercise proof splicing at n=32, with shared subcircuits and overlap."""
from collections import Counter
from itertools import product
from math import comb


def wires():
    # The 32 marked inputs are raw coordinates. There are four unmarked inputs.
    n = 32
    true, p, q, r, s = range(n, n+5)
    gates = {}

    def gate(op, a, b):
        key = n + 5 + len(gates)
        gates[key] = (op, a, b)
        return key

    def both(a, b):
        return gate('&', a, b)

    def either(a, b):
        return gate('|', a, b)

    first = either(both(p, 0), both(q, 1))
    second = either(both(r, 1), both(s, 0))
    # One shared OR is unfolded twice with opposite choices.
    dup = either(6, both(6, true))
    common = both(dup, 7)
    top = both(both(first, first), both(second, second))
    main = both(top, both(common, common))
    for i in [*range(2, 6), *range(8, n)]:
        main = both(main, i)
    bypass = either(both(p, s), both(q, r))
    out = either(main, bypass)

    def evaluate(mask):
        high = set(mask) | {true}
        for key, (op, a, b) in gates.items():
            if (op == '&' and a in high and b in high) or (op == '|' and (a in high or b in high)):
                high.add(key)
        return high

    # Minimal sets are {p,s}, {q,r}, or all 32 bits and {p,r} or {q,s}.
    # For the latter two, the proof may choose either branch of dup.
    def parts(side):
        choices = iter([side, 1-side])
        done = []

        def visit(key):
            if key not in gates:
                return [key]
            op, a, b = gates[key]
            if op == '&':
                leaves = visit(a) + visit(b)
            elif key == out:
                leaves = visit(main)
            else:
                select = next(choices) if key == dup else side
                leaves = visit((a, b)[select])
            if sum(z < n for z in leaves) < n//16:
                return leaves
            done.append((key, leaves))
            return []

        rest = visit(out)
        assert next(choices, None) is None
        done.append((out, rest))
        return done

    for m in [{p, s}, {q, r}, set(range(n)) | {p, r}, set(range(n)) | {q, s}]:
        assert out in evaluate(m)
        assert all(out not in evaluate(m - {u}) for u in m)
    left, right = parts(0), parts(1)
    assert [u for u, _ in left] == [u for u, _ in right]
    assert len(left) <= 33 and sum(u == common for u, _ in left) == 2
    for proof in [left, right]:
        reads = Counter(z for _, raw in proof for z in raw if z != true)
        assert max(reads.values()) == 2 and set(range(n)) <= set(reads)
        assert all(2 <= sum(z < n for z in raw) < 4 for _, raw in proof[:-1])
    varying = [j for j, pair in enumerate(zip(left, right)) if pair[0] != pair[1]]
    largest = cases = over = 0
    for bits in product((0, 1), repeat=len(varying)):
        source = dict(zip(varying, bits))
        chosen = [(left, right)[source.get(i, 0)][i] for i in range(len(left))]
        counts = Counter(z for _, leaves in chosen for z in leaves if z != true)
        high = evaluate(counts)
        assert all(u in high for u, _ in chosen)
        assert main in high  # The bypass alone would not show this.
        largest = max(largest, max(counts.values()))
        over += max(counts.values()) > 2
        cases += 1
    assert largest == 4 and 0 < over < cases
    print("physical gates, cut names, mixes, over two, maximum",
          len(gates), len(left)-1, cases, over, largest)


def accounting():
    # Exact integer checks for n divisible by 32. The probabilities for
    # the last three choices are bounded below by 5/7, 3/7, 1/7.
    for blocks in (1, 2, 343, 343*8, 343*8*1025):
        n = 32 * blocks
        t = n // 16
        assert 2*n // t == 32 and 2*(t-1) < n//8
        for j in range(1, 4):
            remaining = n-4*blocks+4-j
            assert 7*(remaining-2*j*(n//8)) >= (7-2*j)*remaining
        assert blocks // (8*343) == n // 87808
    T = 64*4*33*343
    assert T == 2897664 and T == 2*33*4*343*32
    # At the threshold the exponent comparison is strict for the first time.
    assert 10250 // 10 == 1025 and 1024 == 4*32*8 < 1025
    # Illustrate binomial rounding on both sides of m = k.
    assert comb(1024, 1025) == 0 and comb(1025, 1025) == 1
    print("partitions, exponent margin in quarters", T, 1025-4*32*8)


if __name__ == '__main__':
    wires()
    accounting()
