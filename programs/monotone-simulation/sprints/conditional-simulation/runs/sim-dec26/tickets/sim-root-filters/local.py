"""Finite truth tables for the projection-conditioned tests in local.md."""
from itertools import combinations, product


def slices():
    # Two positive groups and three negative groups, with arbitrary
    # overlap on the negative input. True means the chosen size suffices.
    live = cases = 0
    for small in product((0, 1), repeat=6):
        for present in product((0, 1), repeat=3):
            if not any(present):
                continue
            # On this negative, all nonseparable pairs return one.
            # Other separator outputs on unrelated negatives are arbitrary.
            flexible = [k for k in range(6) if small[k] and not present[k % 3]]
            for free in product((0, 1), repeat=len(flexible)):
                hits = [1-x for x in small]
                for k, bit in zip(flexible, free):
                    hits[k] = bit
                accept = all(hits[:3]) or all(hits[3:])
                if accept:
                    assert any(all(not small[3*i+j] for j in range(3) if present[j])
                               for i in range(2))
                live += accept
                cases += 1
    print("class pair tables and surviving cases", cases, live)


def complement():
    # A true low word lies in each of four identified blocks.
    # A losing high may contain chosen subwords of the specified
    # blocks. Pin just those subwords and check truth and the new gap.
    blocks = tuple(7 << (3*i) for i in range(4))
    lows = [sum(1 << (3*i+d) for i, d in enumerate(a))
            for a in product(range(3), repeat=4)]
    # One win per even sum of indices. No sets of larger minimal size.
    wins = [w for w in lows if (w & 0o2222).bit_count() % 2 == 0]

    def h(word):
        return any(w & word == w for w in wins)

    highs = [u for u in range(1 << 12) if 5 <= u.bit_count() <= 7 and not h(u)]
    checked = 0
    for length in (1, 2, 3):
        for chosen in combinations(blocks, length):
            mask = sum(chosen)
            fixed = {w & mask for w in wins}
            for u in highs:
                for z in fixed:
                    if z & ~u:
                        continue
                    mixed = (u & ~mask) | z
                    assert not h(mixed) and mixed & ~u == 0
                    assert mixed.bit_count()-4 == (u.bit_count()-4) - ((u & mask).bit_count()-length)
                    checked += 1
    print("terminal restrictions", len(wins), len(highs), checked)


def all_zero_offers():
    # Each row wins with one physical bit. Labels absent. Both offered
    # zero bits in any pair extend to the third singleton. On each
    # individual zero the other two inputs form a local OR of size one.
    low = (1, 2, 4)
    high = (8 | 16, 8 | 32, 16 | 32)
    for i, j in combinations(low, 2):
        assert any(not x & (i | j) for x in low)
    for i in low:
        assert all(x & (7 ^ i) for x in low if not x & i)
        assert all(not y & (7 ^ i) for y in high)


if __name__ == "__main__":
    slices()
    complement()
    all_zero_offers()
