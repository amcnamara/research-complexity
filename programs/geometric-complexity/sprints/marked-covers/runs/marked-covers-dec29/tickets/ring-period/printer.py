"""Literal test of the positive even parameter of the reflected printer."""
from io import StringIO
import json

from filling import emit, orientations
from transport import ONE, propagate, times
from cycles import dependencies, generator, inverse, power, product, unit
from witness import BLOCK, COLORS, TREE, defect_at, digits, dot, rank

INPUT = list(BLOCK) + [2, 3, 3, 2, 6]
TOP = tuple(tuple(map(int, s)) for s in (*COLORS, COLORS[2]))
FIBER = tuple((s,) for s in range(1, 6))


def print_word(parameter):
    stream = StringIO()
    emit({"strands": 8, "crossings": INPUT, "start_down": 1}, parameter, stream)
    obj = json.loads(stream.getvalue())
    assert obj["strands"] == 8 and obj["slope"] == [1, 15] and obj["start_down"] == 1
    word = obj["crossings"]
    assert len(word) == 4*parameter*7*74 + (1-2*parameter)*15
    return word


def matrix(word):
    """Walk each printed letter. Record two binary masks per chain modulo four."""
    signs, _ = orientations(8, word, 1)
    gens = [generator(g, 5*i, FIBER) for i, g in enumerate(TOP)]
    values = [x for g in gens for x in (g, inverse(g))]
    names = list(range(8))
    raw, writhe = [unit(5)] * 8, 0
    for e in word:
        j = abs(e) - 1
        u, v = (j, j+1) if e > 0 else (j+1, j)
        over = values[v] if e > 0 else inverse(values[v])
        raw[names[u]] = product(raw[names[u]], over)
        writhe += signs[names[u]] * signs[names[v]] * (1 if e > 0 else -1)
        values[u] = product(inverse(over), product(values[u], over))
        values[u], values[v] = values[v], values[u]
        names[u], names[v] = names[v], names[u]

    m, s = gens[0], 0
    longitude = power(m, -writhe)
    for _ in range(4):
        back = names[names.index(s) ^ 1]
        assert signs[s] == 1 and signs[back] == -1
        longitude = product(product(longitude, raw[s]), inverse(raw[back]))
        s = back ^ 1
    assert s == 0
    assert [i for i, _, _ in longitude] == [i for i, _, _ in m]
    rels = [product(a, b) for a, b in zip(values[::2], values[1::2])]
    rels.append(product(m, power(longitude, 15)))
    assert all([i for i, _, _ in r] == list(range(5)) for r in rels)
    return [tuple((x >> j & 1) + 2*(y >> j & 1) for j in range(20) if j not in TREE)
            for r in rels for _, x, y in r]


def check(word):
    a = matrix(word)
    assert len(a) == 25 and rank(a, 2) == 14
    columns = [sum((x % 2) << j for j, x in enumerate(col)) for col in zip(*a)]
    basis = list(dependencies(columns))
    assert len(basis) == 2
    missing = 0
    print("crossings", len(word), "squares", defect_at(a, 2))
    for x in basis:
        z = tuple((x >> i) & 1 for i in range(16))
        assert all(dot(row, z) % 2 == 0 for row in a)
        residual = sum((dot(row, z) // 2 % 2) << i for i, row in enumerate(a))
        pair = next((v for v in dependencies(columns + [residual]) if v >> 16), None)
        if pair is None:
            missing += 1
            masks = [sum((v % 2) << i for i, v in enumerate(row)) for row in a]
            test = next(k for k in dependencies(masks) if (residual & k).bit_count() % 2)
            total = [sum(row[j] for i, row in enumerate(a) if test >> i & 1) % 4
                     for j in range(16)]
            assert all(v % 2 == 0 for v in total) and dot(total, z) % 4 == 2
            print(" ", digits(z), "obstructed by rows", [i+1 for i in range(25) if test >> i & 1],
                  "sum", digits(total))
        else:
            lift = tuple(t + 2*(pair >> i & 1) for i, t in enumerate(z))
            assert all(dot(row, lift) % 4 == 0 for row in a)
            print(" ", digits(z), "lift", digits(lift))
    assert bool(missing) == bool(defect_at(a, 2))
    return defect_at(a, 2)


def main():
    assert len(INPUT) == 35 and sum(1 if i > 0 else -1 for i in INPUT) == 15
    assert check(INPUT) == 0
    for t in range(2, 61, 2):
        word = print_word(t)
        bottom = propagate(TOP, word)
        failures = [i+1 for i, (a, b) in enumerate(zip(bottom[::2], bottom[1::2]))
                    if times(a, b) != ONE]
        assert bool(failures) == (t % 30 != 0)
        if failures:
            assert failures[0] == 1
            print("parameter", t, "first failed cap", failures[0])
        else:
            print("parameter", t, "caps close")
            assert check(word) == int(t == 30)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()
