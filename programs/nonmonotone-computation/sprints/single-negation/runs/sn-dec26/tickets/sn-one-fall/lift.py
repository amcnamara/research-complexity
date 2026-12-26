"""Finite truth-table checks for Lift.lean. No circuit minimization."""
from itertools import product

# Wires are binary input 0, binary input 1, constants 0 and 1, then the gates.
# A None second parent denotes NOT. The tag inputs are supplied separately.
def traces(gates, x, tags=()):
    w = [x & 1, x >> 1, 0, 1]
    guards = []
    for a, b, c in gates:
        if b is None:
            i = len(guards)
            guards.append(w[a])
            w.append(tags[i] if i < len(tags) else 1 - w[a])
        else:
            w.append((w[a] & w[b]) if c else (w[a] | w[b]))
    return w[-1], guards


def circuits(d, gates=()):
    if not d:
        yield gates
        return
    for i in range(4 + len(gates)):
        yield from circuits(d-1, gates + ((i, None, 0),))
        for j, c in product(range(i+1), range(2)):
            yield from circuits(d-1, gates + ((i, j, c),))


def increasing(f):
    return all(f[x] <= f[x | (1 << j)] for x in range(len(f))
               for j in range(len(f).bit_length()-1))


def run():
    count = monotone = subcases = nongrowing = ordered = bad = 0
    for gates in circuits(3):
        actual = [traces(gates, x) for x in range(4)]
        q = len(actual[0][1])
        if q == 0:
            continue
        count += 1
        f = [a for a, _ in actual]
        mon = increasing(f)
        monotone += mon
        for k in range(1, q+1):
            table = []
            for tags in product(range(2), repeat=k):
                for x, (answer, guards) in enumerate(actual):
                    v, masked = traces(gates, x, tags)
                    for g, y in reversed(list(zip(masked, tags))):
                        v = (g & y) | ((g | y) & v)
                    compare = list(1-i for i in tags)
                    assert v == (guards[:k] > compare or
                                 (guards[:k] == compare and answer))
                    if guards[:k] == compare:
                        assert v == answer
                    table.append(v)
            subcases += 1
            # For nonmonotone outputs only, the first k guards must
            # already distinguish every fall. Compare all, not just edges.
            separates = all(
                not (x & y == x and f[x] > f[y]) or actual[x][1][:k] < actual[y][1][:k]
                for x, y in product(range(4), repeat=2))
            assert increasing(table) == separates
            if mon:
                assert separates
            else:
                nongrowing += 1
                ordered += separates
                bad += not separates
    assert ordered and bad
    print("DAGs with NOT, increasing outputs, prefixes:", count, monotone, subcases)
    print("nonmonotone prefixes, successful, failed:", nongrowing, ordered, bad)


if __name__ == "__main__":
    run()
