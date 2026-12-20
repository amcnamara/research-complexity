"""Exact projection tests for arbitrary lotteries over grid trajectories."""
from itertools import product


def arcs():
    tests = served = 0
    for k in range(1, 11):
        n = 2*k
        # Steps flip one bit at a time in cyclic order.
        paths = [(1 << i)-1 for i in range(k)]
        paths += [((1 << k)-1) ^ p for p in paths]
        assert len(set(paths)) == n
        assert all(((p ^ (p >> 1)) & ((1 << (k-1))-1)).bit_count() <= 1
                   for p in paths)
        # Each nonempty projection permits only 0, only 1 or either.
        for box in product(range(3), repeat=k):
            care = sum(1 << i for i, b in enumerate(box) if b < 2)
            ones = sum(1 << i for i, b in enumerate(box) if b == 1)
            if not care:
                continue
            count = sum(p & care == ones for p in paths)
            assert count <= k-care.bit_count()+1
            tests += 1
        for length in range(1, k+1):
            totals = [0]*n
            for start in range(n):
                varying = 0
                for j in range(length):
                    t = (start+j) % n
                    totals[t] += 1
                    varying |= paths[start] ^ paths[t]
                assert varying.bit_count() == length-1
                served += 1
            assert totals == [length]*n
    print("restricted boxes, rotated arcs", tests, served)


def cuts():
    # Three independent labels with the uniform dual. Any cheap
    # projection has at most two permitted labels. Use maximal ones.
    tests = 0
    for k in range(2, 9):
        for omitted in product(range(4), repeat=k):
            # 3 denotes full, 0 through 2 indicate the excluded label.
            cheap = [i for i, x in enumerate(omitted) if x < 3]
            if not cheap:
                continue
            # Count successful ordered pairs of labels for every cut.
            hits = 0
            for t in range(1, k):
                left = sum(j not in omitted[:t] for j in range(3))
                right = sum(j not in omitted[t:] for j in range(3))
                hits += left * right
            split = cheap[-1]-cheap[0]
            assert hits <= 6*(k-1-split)+4*split
            assert split >= len(cheap)-1
            tests += 1
    print("three-label cut comparisons", tests)


if __name__ == "__main__":
    arcs()
    cuts()
