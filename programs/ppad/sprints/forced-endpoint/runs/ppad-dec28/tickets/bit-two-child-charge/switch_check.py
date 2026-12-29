"""Local selector and mixed-child tests, using only the synthetic controls."""
from itertools import product
from pathlib import Path
import runpy


def trades():
    # A and B have distinct paid children. U is unpaid.
    children = ({0, 1}, {2, 3})
    u = 4
    branches = correct = swaps = 0
    for a, b in product(range(6), repeat=2):  # 5 is an outside option
        branches += 1
        touched = [c for c in children if c & {a, b}]
        if b == u:
            assert len(touched) <= 1 and all(a in c for c in touched)
            correct += 1
        elif a == u and touched:
            assert all(a not in c and b in c for c in touched)
            swaps += 1
    assert swaps > 0
    print(branches, "read pairs,", correct, "direct hits,", swaps, "swaps")

    # Six possible active gates, at most two maxima per index.
    # For a fixed first gate vary the second gate over all other
    # choices. Count row capacity even when the choices trade jobs.
    targets = (0, 0, 1, 1, 2, 2)
    tests = 0
    for guessed in product(range(4), repeat=len(targets)):
        missed = {h for h, x in enumerate(targets) if guessed[h] != x}
        for g, offered in product(range(len(targets)), range(4)):
            small = {h for h in missed if h != g and targets[h] != offered}
            assert len(missed) <= len(small)+2+1
            tests += 1
    print(tests, "conditional choices with repeated maxima")


def bit(tab, x, y):
    return (tab >> (2*x + y)) & 1


def leaf():
    # The full child supplies f and the mixed child sees r and
    # a full opposite record. Both dependent tables are arbitrary.
    tests = failures = 0
    for parent, mixed in product(range(16), repeat=2):
        def composed(f, r, l):
            return bit(parent, f, bit(mixed, r, l))

        for f, r, l, g, s, t in product(range(2), repeat=6):
            old = composed(f, r, l)
            if old == composed(g, s, t):
                if t == l:
                    assert composed(g, s, l) == old
                    tests += 1
                elif composed(g, s, l) != old:
                    failures += 1
    assert failures
    print(tests, "agreements with leaf retained,", failures, "failures if dropped")


def roles():
    six = runpy.run_path(str(Path(__file__).resolve().parent.parent /
                             "bit-leading-length/six_check.py"))
    source = six["fixture"]()
    table = [six["bits"](x, 3) for x in (1, 3, 6, 4)]
    addr, other = [0, 2, 0, 2], [1, 3, 1, 3]
    tests = hits = 0
    shape = None
    for side in range(2):
        for r in range(3):
            role = [r if i//2 == side else 3 for i in range(4)]
            for mask in product(range(2), repeat=4):
                # Use legal codes in the inherited fixture, and
                # write both disabled role codes into the array.
                actual = [table[addr[i]][r] ^ mask[i] for i in range(4)]
                gates = list(source(table, addr, other, [r]*4, actual))
                for i in range(4):
                    # Both families name wires 1024 and 1025 in both tests.
                    j = 2048-17*4+i
                    a, b, tab = gates[j]
                    dest = 1024+i%2
                    gates[j] = (dest, b, tab) if i%2 else (a, dest, tab)
                    if role[i] == 3:
                        for p in (12+3*i, 13+3*i):
                            _, b, tab = gates[8+p]
                            gates[8+p] = (4+(1 << (p%2)), b, tab)
                if shape is None:
                    shape = gates[:20] + gates[32:]
                assert gates[:20] + gates[32:] == shape
                assert all(a < j and b < j for j, (a, b, _) in enumerate(gates[3:], 3))
                fg = [six["proposals"](gates, x) for x in range(8)]
                edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
                hit = not any(mask[2*side:2*side+2])
                flags = tuple(int(hit or j != r) for j in range(3))
                path = six["PATH"][flags]
                assert fg[0][0] and fg[0][1] == fg[fg[0][0]][1] == 0
                assert edges == set(zip(path, path[1:]))
                assert (path[-1] >= 4) == hit
                tests += 1
                hits += hit
    print(tests, "ordered paths with overlapping selectors,", hits, "red")


if __name__ == "__main__":
    trades()
    leaf()
    roles()
