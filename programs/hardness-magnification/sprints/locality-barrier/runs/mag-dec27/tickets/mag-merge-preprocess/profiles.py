"""Local list test, masking all raw readers on a distinguished branch."""
from itertools import product
from random import Random


def packing():
    H = 64*3
    checks = 0
    for length in range(1, 9):
        for costs in product((1, 2, 3), repeat=length):
            groups = [0]
            for a in costs:
                if groups[-1]+a > H//32:
                    groups.append(0)
                groups[-1] += a
            assert all(H//64 < c <= H//32 for c in groups[:-1])
            assert all(c <= H//32 for c in groups)
            assert H*len(groups) <= 64*sum(costs)+H
            checks += 1
    print("packing", checks)


def hidden():
    rng = Random(727)
    touched = {0, 3}
    slots = 4
    width = 3
    words = 1 << width
    inputs = list(product(range(words), repeat=slots))
    runs = 0
    largest = 0
    for trial in range(32):
        yes = {w for w in inputs if rng.randrange(7) == 0}
        yes.add((0,)*slots)
        for i in (1, 2):
            for v in range(1, 6):
                yes.add(tuple(v if j == i else 0 for j in range(slots)))
        seen = {1: set(), 2: set()}
        for word in inputs:
            pre = tuple(word[i] for i in sorted(touched))
            nz = tuple(bool(v) for v in word)
            live = tuple(nz[i] and tuple(v if i == j else 0 for j in range(slots)) in yes
                         for i, v in enumerate(word))
            special = sum(nz) <= 1 and not any(nz[i] for i in touched)
            # The old circuit simply inspected every block then made its decision.
            old = tuple(0 if special else v for v in word)
            old_bit = old in yes
            outcome = (not any(nz) or any(live)) if special else old_bit
            assert outcome == (word in yes)
            record = (pre, nz, live, special, old, old_bit, outcome)
            if outcome and special and any(nz):
                seen[nz.index(True)].add(record)
            runs += 1
        assert all(len(val) == 1 for val in seen.values())
        for i in seen:
            largest = max(largest, sum(bool(w[i]) and sum(map(bool, w)) == 1 for w in yes))
    print("decisions, fibers, largest nonzero list", runs, 2*32, largest)


if __name__ == "__main__":
    packing()
    hidden()
