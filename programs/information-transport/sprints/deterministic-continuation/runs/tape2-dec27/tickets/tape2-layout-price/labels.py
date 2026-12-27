"""Unlabelled gate prefixes, fan-out after merging, and sparse exceptions."""
from itertools import permutations, product
from math import factorial


# Input pins -1,-2. Dummy pin -3 always accompanies NOT.
def rows(i):
    pins = tuple(range(-2, i))
    for x in pins:
        yield ("N", x, -3)
        for y in pins:
            yield ("A", x, y)
            yield ("O", x, y)


def dags(k, dag=()):
    if len(dag) == k:
        yield dag
        return
    for row in rows(len(dag)):
        if row not in dag:
            yield from dags(k, dag+(row,))


def pin(v, rename):
    return rename[v] if v >= 0 else v


def printed(dag, rename):
    out = [None]*len(dag)
    for i, (op, x, y) in enumerate(dag):
        out[rename[i]] = op, pin(x, rename), pin(y, rename)
    return tuple(out)


def bits(dag, x, y):
    wires = {-1: x, -2: y}
    for i, (op, a, b) in enumerate(dag):
        if op == "N":
            wires[i] = 1-wires[a]
        elif op == "A":
            wires[i] = wires[a] & wires[b]
        else:
            wires[i] = wires[a] | wires[b]
    return wires


def quotient():
    k = 3
    perms = list(permutations(range(k)))
    classes = {}
    emitted = set()
    total = joins = 0
    for dag in dags(k):
        encodings = {printed(dag, pi): pi for pi in perms}
        assert len(encodings) == factorial(k)
        total += 1
        key = min(encodings)
        this = encodings[key]
        if key not in classes:
            classes[key] = dag, this
            assert emitted.isdisjoint(encodings)
            emitted.update(encodings)
            continue
        first, earlier = classes[key]
        # This order of the same unnamed prefix can reference any
        # previous gate. Translate the two pins for its private last gate.
        mapping = tuple(earlier.index(label) for label in this)
        assert printed(dag, mapping) == first
        left = ("O", 0, 2)
        right = ("A", 1, 2)
        shared = first + (left, ("A", mapping[1], mapping[2]))
        assert len(shared) == (k+1)*2-k
        for x, y in product(range(2), repeat=2):
            wires = bits(shared, x, y)
            assert wires[k] == bits(first+(left,), x, y)[k]
            assert wires[k+1] == bits(dag+(right,), x, y)[k]
        joins += 1
    assert len(emitted) == len(classes)*factorial(k)
    assert joins > 0
    # Repeated identical gate rows can invalidate the factorial quotient.
    duplicate = (("A", -1, -2),)*2
    assert printed(duplicate, (0, 1)) == printed(duplicate, (1, 0))
    print("topological arrays, unnamed classes, merged pairs", total, len(classes), joins)


def witnesses():
    tested = 0
    for p in range(2, 8):
        for l in range(1, p):
            for h in range(l, p+1):
                dirty = set()
                for name in range(1 << l):
                    x = name << (p-l)
                    y = x | 1
                    for a, b in product(range(4), repeat=2):
                        # Two arbitrary checks for each pair of messages.
                        word = (name << 4) | (a << 2) | b
                        u, v = word >> 4, word & 15
                        assert ((u << (p-l)) << 2 | (v >> 2)) == (x << 2 | a)
                        assert (((u << (p-l)) | 1) << 2 | (v & 3)) == (y << 2 | b)
                    dirty.update((x >> (p-h), y >> (p-h)))
                    tested += 1
                assert len(dirty) >= 1 << l
    print("forced dirty-bucket pairs across depths", tested)


if __name__ == "__main__":
    quotient()
    witnesses()
