"""Finite tests for the paired-block lower bound. Only toy gate networks."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from random import Random


def submasks(mask):
    val = mask
    while True:
        yield val
        if val == 0:
            return
        val = (val - 1) & mask


def trials():
    rng = Random(8439)
    width = 6
    # Each side appears four times, with two internal gates. Every gate
    # can read the previous two answers, including those not recorded.
    sides = (0, 1, None, 1, 0, 1, None, 0, 1, 0)
    raw = [i for i, side in enumerate(sides) if side is not None]
    counts = Counter()
    for _ in range(24):
        masks = []
        slots = []
        scopes = [set() for _ in range(width)]
        for i, side in enumerate(sides):
            if side is None:
                positions = []
            else:
                positions = rng.sample(range(width), rng.choice([1, 2, 3]))
                for pos in positions:
                    scopes[pos].add(i)
            masks.append(sum(1 << pos for pos in positions))
            slots.append(rng.getrandbits(1 << (width + 2)))

        def run(x, y):
            state = 0
            for i, side in enumerate(sides):
                data = 0 if side is None else (x, y)[side] & masks[i]
                prev = (state >> max(i - 2, 0)) & 3
                addr = (data << 2) | prev
                state |= ((slots[i] >> addr) & 1) << i
            return state

        diagonals = [run(x, x) for x in range(1 << width)]
        totals = []
        for k in range(len(raw) + 1):
            num = observed = 0
            for subset in combinations(raw, k):
                keep = set(subset)
                alive = sum(1 << bit for bit, star in enumerate(scopes) if star <= keep)
                observed += alive.bit_count()
                hit = sum(1 << i for i in keep)
                diagonal_cells = defaultdict(list)
                for x in submasks(alive):
                    diagonal_cells[diagonals[x] & hit].append(x)
                sizes = [len(group) for group in diagonal_cells.values()]
                assert sum(sizes)**2 <= (1 << k) * sum(a*a for a in sizes)
                for group in diagonal_cells.values():
                    for x in group:
                        for y in group:
                            # An output accepting all diagonals must also
                            # accept these crosses, by equality of all gates.
                            assert run(x, y) == diagonals[x] == diagonals[y]
                            counts["ordered crosses"] += 1
                            counts["off diagonal"] += int(x != y)
                num += 1
            assert num == comb(len(raw), k)
            predicted = 0
            for star in scopes:
                d = len(star)
                if k >= d:
                    wins = comb(len(raw) - d, k - d)
                    predicted += wins
                    if 2*d <= k:
                        assert wins * (2*len(raw))**d >= num * k**d
            assert observed == predicted
            totals.append(observed)
            counts["sampled sets"] += num
            counts["expectation checks"] += 1

        # Exact Bernoulli expectation for each sampling rate p=num/den.
        # The left side enumerates all sampled subsets, the right side
        # only needs the size of each individual neighborhood.
        for num, den in ((1, 8), (1, 3), (2, 5), (3, 4)):
            m = len(raw)
            direct = sum(count * num**k * (den - num)**(m-k)
                         for k, count in enumerate(totals))
            predicted = sum(num**len(d) * den**(m-len(d)) for d in scopes)
            assert direct == predicted
            # AM-GM for the set of all suffixes, clearing denominators.
            incidence = sum(map(len, scopes))
            assert direct**width >= (width**width * num**incidence
                                      * den**(m*width-incidence))
            counts["Bernoulli checks"] += 1

    # If the sole query reads both raw inputs, every diagonal produces
    # the same answer and every off-diagonal cross changes it.
    eq = lambda x, y: int(x == y)
    assert eq(0, 0) == eq(1, 1) != eq(0, 1)
    print("paired networks", dict(counts))


def affine():
    # Balanced random linear forms on four suffix bits. Each nonzero
    # row and each shift gives one of the two-bin partitions.
    partitions = [sum(1 << x for x in range(16) if (x & a).bit_count() % 2 == b)
                  for a in range(1, 16) for b in range(2)]
    seen = 0
    for mask in range(1 << 16):
        size = mask.bit_count()
        loads = [(part & mask).bit_count() for part in partitions]
        assert 2 * sum(loads) == size * len(loads)
        # Check the exact hypergeometric variance.
        assert 15*sum((2*h - size)**2 for h in loads) == len(loads)*size*(16-size)
        if size:
            bad = [h for h in loads if 4*h < size]
            assert len(bad)*size <= 8*len(loads)
            assert any(4*min(h, size - h) >= size for h in loads) or size == 1
        seen += 1
    print("affine supports, partitions per support", seen, len(partitions))


def slack():
    for ell in (1024, 2048, 4096, 8192):
        # s=2^ell, B=s^2 ell. Use integer upper bounds for a shared
        # lookup plus prefix mask, permutation, and comparison.
        log_ell = ell.bit_length() - 1
        s = 1 << ell
        n = 1 << (ell // 2)
        m = 2*ell + log_ell
        g = m - ell + 1
        u = ell - 6*log_ell
        R = ell**3
        M = (s * (ell - 20*log_ell) // (R * ell)) * R
        parts = (R + u - 1) // u
        bill = (M//R + R)*m + m + parts*(1 << u) + 1
        bill += g*(M//R)*(parts + 1) + 20*m*m + 5*n
        assert bill < s
        mean_bound = 1 << (3*ell//4 - 1)
        good = M - (4*M + mean_bound - 1)//mean_bound
        bits = good*(3*ell//4 - 2)
        # The deliberately conservative lookup does not yet deliver H/4
        # at the first value. Test both sides of that finite shortfall.
        assert (2*bits - (s*ell + 10*s) > s*ell//4) == (ell >= 2048)
        print("log s, bill and forced answers per mille",
              ell, (1000*bill)//s, 1000*(2*bits - (s*ell + 10*s))//(s*ell))


if __name__ == "__main__":
    trials()
    affine()
    slack()
