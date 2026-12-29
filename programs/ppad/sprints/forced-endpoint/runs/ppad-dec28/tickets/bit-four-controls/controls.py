"""Signed controls on the fixed template. No search for endpoints."""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
from random import Random
from subprocess import check_output
from types import ModuleType

base = Path(__file__).resolve().parent
path = base.parent / "bit-simultaneous-cuts" / "lists.py"
root = base.parents[7]
revision = "ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214"
raw = check_output(["git", "show", revision+":"+str(path.relative_to(root))], cwd=root)
assert raw == path.read_bytes()
lists = ModuleType("lists")
lists.__file__ = str(path)
exec(compile(raw, str(path), "exec"), vars(lists))
rng = Random(37647)


def run(m, r, sets):
    counts = Counter()
    vecs = list(product(range(2), repeat=4))
    for positions in sets:
        words = set()
        for target in vecs:
            template = lists.Print(m, r, list(zip(positions, target)),
                                   [0, 0, 0, 0, 1], joint=True)
            ref = template.word([0]*(2*template.n))
            assert ref not in words
            words.add(ref)
            for vector in vecs:
                # The first example retains the same background through all
                # target settings. The others also vary the unqueried digits.
                bits = [rng.randrange(2) if r > 1 else 0 for _ in range(2*template.n)]
                for j, value in zip(positions, vector, strict=True):
                    bits[j] = value
                stop, colour = template.check(bits, ref)
                assert colour == (vector == target)
                counts[stop] += 1
    return sorted(counts.items())


def summaries():
    # Two OR rows, then three XOR columns. Positions in one low word.
    def lines(x):
        a, b, c, d = x
        return a | c, b | d, a ^ b, c, d

    def changed(x, y):
        return sum(a != b for a, b in zip(x, y))

    vectors = list(product(range(2), repeat=4))
    collisions = [(x, y) for x, y in combinations(vectors, 2) if lines(x) == lines(y)]
    assert len(collisions) == 2
    assert all(changed(x, y) == 2 for x, y in collisions)
    assert sum(changed(x, y) == 4 for x, y in combinations(vectors, 2)) == 8
    print("OR/XOR", collisions, flush=True)


if __name__ == "__main__":
    summaries()
    print("Two maps, two slots", run(104, 1, [(0, 1, 4, 5)]), flush=True)
    print("Four digits per field",
          run(271, 4, [(0, 1, 2, 3), (120, 121, 122, 123),
                       (0, 4, 120, 124), (2, 21, 79, 187)]))
