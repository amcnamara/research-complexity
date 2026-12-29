"""Toy completion, nonlocal raw words, and exact adaptive validation histograms."""

from collections import Counter
from itertools import product


def raw(x, z):
    # Fixed setup sees bit zero. Dependence on x0 changes all data pins.
    setup = x & 1
    first = 1 + 3 * setup
    src = (x >> first) & 7
    unknown = tuple(i+first for i in range(3) if not (z >> i & 1))
    bad = z == 15 * setup
    c = (8 | (src & ~z))
    if bad and x.bit_count() % 2:
        c = 0
    return c, (tuple(range(1,8)) if bad else unknown), bad


def verify(x):
    # Nominal word has even parity. Predecessors are always zero.
    setup = x & 1
    full = [raw(x, z) for z in range(16)]
    data = (x >> (1 + 3 * setup)) & 7
    assert sum(f[2] for f in full) == 1
    chosen = []
    total = 0
    for z in range(16):
        hist = Counter()
        clean = set()
        for r,s in product(range(16), repeat=2):
            a,b,c = (full[t] for t in (z ^ r, z ^ s, z ^ r ^ s))
            value = a[0] ^ b[0] ^ c[0]
            if a[2] or b[2] or c[2]:
                hist[None] += 1
            else:
                hist[value] += 1
                clean.add(value)
                total += 1
        assert clean == {8 | (data & ~z)}
        assert hist[None] < 128 and sum(hist.values()) == 256
        chosen.append(hist)
    assert chosen[0][8 | data] > 0
    # Disagreement with an arbitrary (uncapped) raw proposal table.
    wrong = sum(int(t[0] != (8 | (data & ~z))) for z, t in enumerate(full))
    assert wrong == (x.bit_count() % 2)
    return total, chosen


def trial(x, hists):
    # One direct bit from outside the data pins. Second requested label
    # depends on first reply. Third call validates the chosen name.
    direct = (x >> (4 if not (x & 1) else 1)) & 1
    history = Counter()

    def run(z, prev, mass):
        for v, n in hists[z].items():
            if v is None:
                history[direct, prev, "abort"] += mass * n * 256 ** (2 - len(prev))
            elif not prev:
                run((v ^ 7) & 14, (v,), mass*n)
            elif len(prev) == 1:
                run(0, (*prev, v), mass*n)
            else:
                guess = 8 | ((prev[0] | prev[1]) & 7)
                history[direct, prev, guess == v] += mass*n

    run(direct, (), 1)
    assert sum(history.values()) == 256**3
    return history


def test():
    finite = Counter()
    grouped = [[Counter(), Counter()] for _ in range(2)]
    for x in range(256):
        total, hists = verify(x)
        finite["light_recipes"] += total
        finite["bad_raw_tables"] += x.bit_count() % 2
        grouped[x & 1][x.bit_count() % 2].update(trial(x, hists))
    for even, odd in grouped:
        assert even == odd and even+odd == even+even
        finite["histogram_bins"] += len(even)
        finite["nominal_trials"] += sum(even.values())
        assert all(g is True or g == "abort" for _,_,g in even)
    print(finite)


if __name__ == "__main__":
    test()
