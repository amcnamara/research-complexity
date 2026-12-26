"""Check the nested comparison on arbitrary sets of attainable score rows."""

from itertools import product


def digits(x, n):
    return [(x >> j) & 1 for j in reversed(range(n))]


def gate(a, b, c):
    return int(a + b + c >= 2)


def compressed(keys, q, h, f):
    # One block. A query is a suffix of the attained keys.
    rank = 0
    rows = []
    for a in keys:
        if rows and (rows[-1][0] & 1) > (a & 1):
            rank += 1
        rows.append((a, rank))
    p = rank.bit_length()
    cuts = [next((a for a, r in rows if 2 * r + (a & 1) >= t), None)
            for t in range(2 << p)]
    raw = digits(h, q)
    flags = [1]

    def ask(indices):
        live = [cuts[i] for i, flag in zip(indices, flags) if flag and cuts[i] is not None]
        # Gates off the true search path can have zero or several enabled nodes.
        z = [int(any(not bit for bit in col))
             for col in zip(*(digits(a // 2, q) for a in live))]
        ans = int(f or any(a % 2 == 0 for a in live))
        for a, b in reversed(list(zip(raw, z))):
            ans = gate(a, b, ans)
        return int(bool(live) and ans)

    for j in reversed(range(p)):
        y = ask([2 * ((2 * i + 1) << j) for i in range(len(flags))])
        z = yield y
        flags = [flag & side for flag in flags for side in (z, y)]
    yield ask([2 * i + 1 for i in range(len(flags))])


def compare(keys, q, h, f, p, r, ell, even, a, b):
    sim = compressed(keys, q, h, f)
    y = next(sim)
    hist = []
    word = 0
    for j in reversed(range(p)):
        z = int(r + word + (1 << j) > ell)
        hist.append((y, z))
        word += y << j
        y = sim.send(z)
    # Only at equality does the slot pair matter.
    ans = int(r + word > ell or (r + word == ell and (even or gate(a, b, y))))
    for x, z in reversed(hist):
        ans = gate(x, z, ans)
    return ans


def replay():
    cases = rows = tight = 0
    for q in range(3):
        for mask in range(1, 1 << (2 << q)):
            keys = [x for x in range(2 << q) if mask >> x & 1]
            ranks = [sum((x & 1) > (y & 1) for x, y in zip(keys[:i], keys[1:i+1]))
                     for i in range(len(keys))]
            p = ranks[-1].bit_length()
            for K in range(1, 6):
                d = (ranks[-1] + K - 1).bit_length()
                assert p <= d
                cases += 1
                tight += d < ((1 << p) + K - 2).bit_length()
                for (key, rank), r, a, b in product(zip(keys, ranks), range(K), range(2), range(2)):
                    h, f = divmod(key, 2)
                    total = 0
                    for j in reversed(range(d)):
                        ell = total + (1 << j)
                        total += compare(keys, q, h, f, p, r, ell, 1, a, b) << j
                    assert total == rank + r
                    assert compare(keys, q, h, f, p, r, total, 0, a, b) == gate(a, b, f)
                    rows += 1
    print("capacities, saved rounding bits, readouts", cases, tight, rows)


if __name__ == "__main__":
    replay()
