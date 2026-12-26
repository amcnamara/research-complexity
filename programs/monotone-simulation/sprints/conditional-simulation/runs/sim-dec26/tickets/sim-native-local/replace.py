"""Boolean controls for the two tests in the replacement construction."""
from itertools import product


def low_and_unused(bits):
    # Balanced AND tree on the star, with all ORs retained as outputs.
    layer = list(bits)
    unused = []
    while len(layer) > 1:
        parents = []
        for j in range(1, len(layer), 2):
            a, b = layer[j-1:j+1]
            parents.append(a & b)
            unused.append(a | b)
        if len(layer) % 2:
            parents.append(layer[-1])
        layer = parents
    return layer[0], unused


def values(bits):
    # Selected coordinates only: e, ti, and the star excluding ti.
    # Every other old bit just passes through twice.
    e, ti, *others = bits
    star, rest = low_and_unused(others)
    y, z = e | star, e & ti
    unused = [*rest, e & star, e | ti]
    return [ti, *others, y, z, *unused]


def verify():
    cases = 0
    for v in range(4, 15):
        certifies = set(range(2*v))
        sometimes_high = set()
        for x in product((0, 1), repeat=v):
            out = values(x)
            assert len(out) == 2*v and sum(out) == 2*sum(x)
            e, ti, *star = x
            y, z = out[v-1:v+1]
            assert y == (e or all(star))
            assert z == (e and ti)
            assert z <= e
            if y and not e:
                assert all(star)
            high = {i for i, bit in enumerate(out) if bit}
            if not e:
                certifies -= high
            sometimes_high.update(high)
            cases += 1
        assert len(sometimes_high) == 2*v
        assert certifies == {v, 2*v-2}
        singleton = values([1]+[0]*(v-1))
        assert all(not singleton[i] for i in certifies)
    return cases


if __name__ == "__main__":
    print("replacement input words", verify())
