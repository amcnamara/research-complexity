"""Finite checks for the exact inlining and raw-contact counts."""
from itertools import combinations, product


def profiles():
    cases = 0
    for n in range(1, 6):
        for u in product(range(1, 7), repeat=n):
            savings = sorted((t-1 for t in u), reverse=True)
            left = sum(u)
            for count in range(n+1):
                best = min(sum(u[j] if j not in bank else 1 for j in range(n))
                           for bank in combinations(range(n), count))
                assert left == best
                if count < n:
                    left -= savings[count]
            cases += 1
    print(cases, "multiplicity profiles with all bank sizes")


def paths():
    # Signals are (kind, index, sign), oldest gate first.
    # Test even the cost of an unused raw input at the other port.
    raw = [("raw", i, sign) for i, sign in product(range(3), range(2))]
    constants = [("zero", 0, i) for i in (0, 1)]
    data = list(product(range(2), repeat=3))
    cases = 0
    for a, b, side, other, t in product(raw+constants, raw+constants,
                                        (0, 1), raw+constants, (0, 1)):
        cells = [((a, b), side), ((other, ("tap", 0, t)), 1)]
        slots = [("tap", 1, 1), ("tap", 0, t), ("tap", 1, 0), a, b]
        contacts = sum(k == "raw" for ins, _ in cells for k, _, _ in ins)
        assert contacts == sum(k == "raw" for k, _, _ in (a, b, other))

        def flat(pin):
            kind, index, sign = pin
            if kind == "tap":
                ins, select = cells[index]
                kind, index, s = flat(ins[select])
                sign ^= s
            return kind, index, sign

        direct = list(map(flat, slots))
        for x in data:
            values = []

            def get(pin):
                kind, index, sign = pin
                if kind == "zero":
                    return sign
                return (x if kind == "raw" else values)[index] ^ sign

            for ins, bit in cells:
                values.append(get(ins[bit]))
            assert list(map(get, direct)) == list(map(get, slots))
            cases += 1
    print(cases, "assignments to signed and chained taps")


def layouts():
    # m = 4s, so the leading two bits of any copied name may
    # be filled with constants or repeats. Every name is legal.
    s = 2048
    k = s.bit_length()-1
    m, w = 4*s, k+2
    L, N = (s-3)*(2*k+4), 2*m*(2*w+4)
    names = {}
    for g, bank, arg in product(range(3, s), range(3), (0, 1)):
        side, row = bank % 2, (bank//2)*s+g
        names[side, row, arg] = [(g, arg, j, bank == 1) for j in range(k)]
    # One extra, opposite-signed appearance in its first record
    # for every column zero. A different digit is
    # repeated across both lists.
    for g in range(3, s):
        for arg in range(2):
            names[0, g, arg].append((g, arg, 0, True))
    pos = (3, 0, 1)
    for side, row, arg in product((0, 1), range(2*s, 4*s), (0, 1)):
        names[side, row, arg] = [(*pos, j % 2) for j in range(w)]
    assert max(map(len, names.values())) <= w
    counts, records = {}, {}
    for (side, row, _), name in names.items():
        for g, a, j, _ in name:
            p = (g, a, j)
            counts[p] = counts.get(p, 0)+1
            records.setdefault(p, set()).add((side, row))
    assert all(counts[g, a, 0] == 4 and len(records[g, a, 0]) == 3
               for g in range(3, s) for a in range(2))
    assert len(records[pos]) == 3+4*s and counts[pos] == 3+8*s*w
    U = sum(counts.values())
    assert U > 3*L and U-counts[pos]+1 <= 3*L
    assert U <= 4*m*w < N
    print("L, N, inlined, cap, one-cell raw cost, taps",
          L, N, U, 3*L, U-counts[pos]+1, counts[pos])
    print("four-in-three", 2*(s-3), "heavy records", len(records[pos]))
    # Four appearances in three records for every position.
    for n in (128, 256, 512, 1024):
        L = (n-3)*(2*(n.bit_length()-1)+4)
        K = (n-3)*(n.bit_length()-1)
        for variant in (((0, 0), (1, 1), (0, 1), (0, 1)), ((0, 1),)*4):
            for i in range(2):
                assert sum(r.count(i) for r in variant) == 4
                assert sum(i in r for r in variant) == (3 if variant[0][1] == 0 else 4)
        assert 2*K <= L and 8*K > 3*L
    print("four appearances in three or four records at four sizes")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    profiles()
    paths()
    layouts()
