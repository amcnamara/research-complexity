"""Integer tests of offset averaging in the hour-four comparison."""
from itertools import product


def compare():
    # Entries are numerators over two. A layer can have a negative gap.
    symbols = ((0, 2), (1, 0), (1, 1), (2, 1))
    cases = tight = reversed_gap = 0
    for seq in product(symbols, repeat=6):
        total = sum(a - b for a, b in seq)
        for d in range(1, 7):
            for i, j in product(range(d), repeat=2):
                raw = sum(seq[t + i][0] - seq[t + j][1] for t in range(7-d))
                assert raw >= total - 2 * (d-1)
                tight += d > 1 and raw == total - 2 * (d-1)
                reversed_gap += total > 0 and raw < 0
                cases += 1
    assert tight and reversed_gap
    return cases, tight, reversed_gap


def placements():
    # Count all optional offsets, including off-interval placements.
    seq = ((1, 0), (0, 2), (1, 0), (2, 1), (1, 0), (1, 1))
    hits = shifts = 0
    for start in range(20, 25):
        for d in range(1, len(seq)+1):
            for length in range(1, 8):
                for i, j in product(range(d), repeat=2):
                    want = sum(seq[t+i][0] - seq[t+j][1] for t in range(len(seq)-d+1))
                    for base in range(8):
                        for u in range(length):
                            actual = 0
                            for optional in range(32):
                                t = base + optional + u - start
                                if 0 <= t <= len(seq)-d:
                                    actual += seq[t+i][0] - seq[t+j][1]
                            assert actual == want
                            hits += 1
                def count(w):
                    return sum(start <= w+u <= start+len(seq)-d for u in range(length))
                for w in range(38):
                    assert abs(count(w+1) - count(w)) <= 1
                    shifts += 1
    return hits, shifts


def sizes():
    # Join an inner graph to a clique, using both threshold parities.
    def test(s, v):
        k, b = (s+1)//2, (v+1)//2
        n, m = s*(s-1)//2, v*(v-1)//2
        ones = (k-b)*(k-b-1)//2 + (k-b)*v
        free = (s-(k-b)-v)*(k-2)
        assert 3*(ones+m) < n and 3*(ones+free) > 2*n
        assert k-(k-b) == b and k-2 < k-1
    for v in range(2, 1002):
        for gap in range(128):
            test(128*v+gap, v)
    return 128000


if __name__ == "__main__":
    print("pairs, sharp nontrivial debits, positive totals with negative pair", compare())
    print("translated sums, smoothing differences", placements())
    print("join parameters", sizes())
