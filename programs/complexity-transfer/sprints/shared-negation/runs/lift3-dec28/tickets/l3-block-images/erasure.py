"""Two explicit entrance pairs and the exit flag. No input or mask search."""
from itertools import product


def pairs(epsilon, name, j, at_exit, size):
    # Local entries are X,F,Z1,Z2,R, the size-2 ordinary filler bits and z.
    # Observed rows are X,F,Z1+Z2, the filler bits and a terminal zero.
    width = 2+size if at_exit else 2
    target = tuple(int(i == name) for i in range(width))
    for t, z in product(range(2), repeat=2):
        x = target[0]
        f = target[1] ^ (z if j == 0 else 0)
        if not at_exit:
            if f:
                continue
            a = 0
            fillers = (0,) * (size-2)
        else:
            if target[-1] != (z if j == 2 else 0):
                continue
            a = target[2] ^ (z if j == 1 else 0) ^ (x & epsilon)
            fillers = tuple(v ^ (z if j == 2 else 0) for v in target[3:-1])
        yield (x, f, t, t ^ (x & epsilon) ^ a, a, *fillers, z)


def table(epsilon, name, j, at_exit, size, project):
    table_bits = set()
    for w in pairs(epsilon, name, j, at_exit, size):
        x, f, z1, _, a, *other = w
        label = (x, f, a, *other)
        if not project:
            label += (z1,)
        table_bits.add((label, None, None))
        table_bits.update((label, i, v) for i, v in enumerate(w))
    return table_bits


def run():
    counts = diff = exits = 0
    for b in range(3, 12):
        for name, j in product(range(-1, b+2), range(3)):
            def same(project):
                return (table(0, name, j, False, b, project)
                        == table(1, name, j, False, b, project))
            assert same(True)
            counts += 1
            diff += not same(False)
        for side in (0, 1):
            for at_exit in (False, True):
                covers = [j for j in range(3)
                          if all(table(side, name, j, at_exit, b, True)
                                 for name in range(-1, b+2))]
                assert covers == ([2] if at_exit else [0])
            vals = {w[4] for w in pairs(side, 0, 2, True, b)}
            assert vals == {side}
            exits += 1
    assert diff > 0
    print("equal projected tables", counts, "different full tables", diff,
          "forced unlabelled exit signs", exits)


if __name__ == "__main__":
    run()
