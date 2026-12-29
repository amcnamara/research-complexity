"""Different table and pool scales, with a concentrated-use control trap."""
from collections import Counter
from itertools import product
from pathlib import Path
import runpy


def control_positions(b, t, w):
    columns = b.bit_length()-1
    pool = list(product(range(2*b, 130*b), range(columns)))
    # A high-use group on the first 6t gates. A second group
    # hits forbidden names. Elsewhere allow neighbouring
    # positions to share fields and a repeated occurrence.
    fields = {}
    for i, p in enumerate(pool):
        if p[0] < 2*b+6*t:
            fields[p] = [12*r + i//w for r in range(10)]
        else:
            j = i-6*t*columns
            fields[p] = [128+j//4, 128+(j+1)//4, 128+(j+1)//4]
    assert max(Counter(x for group in fields.values() for x in group).values()) <= w
    used = set(range(128, 128+t))
    chosen = []
    for p in pool:
        if len(fields[p]) > 3 or used.intersection(fields[p]):
            continue
        if any(g == p[0] for g, _ in chosen):
            continue
        used.update(fields[p])
        chosen.append(p)
        if len(chosen) == 6*t:
            break
    assert len(chosen) == 6*t
    assert max(Counter(x for p in chosen for x in set(fields[p])).values()) == 1
    assert min(g for g, _ in chosen) >= 2*b+6*t
    return chosen


def enlarge(old, b, t, s, positions, six):
    # Retain the exact decoder, table logic and comparisons from
    # the earlier ordered source. Renumber every wire dependency.
    offset = 192*(b-t)
    zero = (0, 0, (0,)*4)
    fresh = [None]*3 + [zero]*(s-3)
    for j in range(b.bit_length()-1):
        fresh[b+(1 << j)] = (0, 0, (1,)*4)
    new = {0: 0, 1: 1, 2: 2, t: b, t+1: b+1, t+2: b+2}
    for i, (g, j) in enumerate(positions):
        bit = int(old[2*t+i][0] != t)
        new[2*t+i] = g
        fresh[g] = (b+(bit << j), b, six["PASS"])
    for i in range(8*t, len(old)):
        new[i] = i+offset if i < 256*t else s-len(old)+i
        x, y, tab = old[i]
        fresh[new[i]] = (new[x], new[y], tab)
    assert new[192*t] == 192*b and new[256*t] >= 256*b
    assert all(x < i and y < i for i, (x, y, _) in enumerate(fresh[3:], 3))
    return fresh


def main():
    six = runpy.run_path(str(Path(__file__).resolve().parent.parent /
                             "bit-leading-length/six_check.py"))
    build = six["fixture"]()
    t, b, s = 4, 16, 8192
    positions = control_positions(b, t, 16)
    checks = red = blue = 0
    for v in range(4):
        table = [six["bits"]((i*3+v) % 8, 3) for i in range(t)]
        addr, other = [(i+v) % t for i in range(t)], [v]*t
        roles = [0, 1, 2, v % 3]
        for wanted in product(range(2), repeat=t):
            old = build(table, addr, other, roles, wanted)
            fresh = enlarge(old, b, t, s, positions, six)
            fg = [six["proposals"](fresh, x) for x in range(8)]
            assert fg == [six["proposals"](old, x) for x in range(8)]
            flags = tuple(all(table[addr[i]][r] == wanted[i]
                              for i in range(t) if roles[i] == r) for r in range(3))
            checks += 1
            if flags in six["PATH"]:
                edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
                path = six["PATH"][flags]
                assert edges == set(zip(path, path[1:]))
                assert fg[0][0] and fg[0][1] == fg[fg[0][0]][1] == 0
                assert (path[-1] >= 4) == all(flags)
                red += all(flags)
                blue += not all(flags)
    print(len(positions), "separated controls,", checks,
          "ordered arrays,", red, "red and", blue, "blue test paths")


if __name__ == "__main__":
    main()
