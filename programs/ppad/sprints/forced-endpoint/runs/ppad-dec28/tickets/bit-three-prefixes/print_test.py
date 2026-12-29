"""Synthetic local tables only. Run python3 -B print_test.py with assertions."""
from itertools import combinations, product


def vertex_set(m):
    return product((0, 1), repeat=m)


def encode(row, m):
    width = m.bit_length()
    # One argument when active, otherwise one table bit and zero padding.
    return "1" * m + "0" + "".join(
        f"{int(k != 0)}{k:0{width}b}{a}{b}" for f in row for k, a, b in f
    )


def constant(bit):
    return 0, bit, 0


def wire(k):
    return k, 0, 1


def value(tables, word):
    return tuple(b if k and word[k - 1] else a for k, a, b in tables)


def edges(row):
    succ, pred = row
    m = len(succ)
    zero = (0,) * m
    assert value(pred, zero) == zero and value(succ, zero) != zero
    found = set()
    for x in vertex_set(m):
        y = value(succ, x)
        if value(pred, y) == x:
            found.add((x, y))
    assert any(x == zero for x, _ in found)
    return found


def print_triples():
    count = 0
    for m in range(3, 6):
        words = [(1,) + t for t in vertex_set(m - 1)]
        for left, right, extra in combinations(words, 3):
            j = next(i for i in range(m) if left[i] != right[i])
            assert (left[j], right[j]) == (0, 1)
            S = [(1, a, b) for a, b in zip(left, right)]
            P = [(j + 1, 0, c) for c in extra]
            assert edges((S, P)) == {((0,) * m, left), (extra, right)}
            count += 1
    print("red triples realized", count)


def name_test():
    count = 0
    for m in range(5, 12):
        for a, b in vertex_set(2):
            changed = set()
            for i in range(5, m + 1):
                for t in range(2, m.bit_length()):
                    if 1 + (1 << t) > m:
                        continue
                    prints = []
                    answers = []
                    for name in (1, 1 + (1 << t)):
                        S = [constant(1), constant(0), constant(1 - b), wire(1)]
                        S += [constant(0)] * (m - 4)
                        S[i - 1] = wire(name)
                        P = [wire(4), wire(i), (4, 0, b)] + [constant(0)] * (m - 3)
                        row = S, P
                        prints.append(encode(row, m))
                        graph = edges(row)
                        sources = {x for x, _ in graph}
                        sinks = {y for _, y in graph}
                        assert sources.isdisjoint(sinks) and len(graph) == 2
                        ans = (sources | sinks) - {(0,) * m}
                        assert all(x[0] for x in ans) and len(ans) == 3
                        answers.append(any(x[1:3] == (a, b) for x in ans))
                    assert answers == [bool(a), not a]
                    (pos,) = [p for p, (x, y) in enumerate(zip(*prints)) if x != y]
                    assert pos not in changed
                    changed.add(pos)
                    count += 1
            assert len(changed) == (m - 4) * ((m - 1).bit_length() - 2)
    print("one-bit changes over four physical prefixes", count)


if __name__ == "__main__":
    assert __debug__
    print_triples()
    name_test()
