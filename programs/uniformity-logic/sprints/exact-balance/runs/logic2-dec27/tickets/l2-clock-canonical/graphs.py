"""Read the changed rule back from shuffled unmarked graphs at each singleton."""

from dataclasses import replace
from hashlib import sha256
from inspect import getsource
from pathlib import Path
import sys

from grid import fill, local

# count.py pins replay.py and pointed.py, and replay.py pins the fixture rule.
mass = Path(__file__).resolve().parent.parent / "l2-clock-mass"
digest = "647a6b0df6eddb49f0591ac92e5eab92d86571fdfb4f78706d0ea524d8f1801d"
assert sha256((mass / "count.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(mass))
from count import fixture, graph, labels, positions, refine, size
import integration
import pointed


def adapt(fn, old, new, **extra):
    # Only edit the two exact fragments of the pinned Python in memory.
    source = getsource(fn)
    assert source.count(old) == 1
    namespace = dict(fn.__globals__, **extra)
    exec(compile(source.replace(old, new), fn.__name__, "exec"), namespace)
    return namespace[fn.__name__]


rule = adapt(integration.rule, "        need(p*d-q*up.digit[0] == b-a)\n", "")
voters = adapt(pointed.voters, "            return cell(root)[1]", """
            def read(path):
                at = root
                for step in path:
                    at = neighbors(at)[step]
                    neighbors(at)
                return cell(at)[0]
            extra_rule(read)
            return cell(root)[1]""", extra_rule=local)


def tag(x, index):
    return replace(x, data=(index, *x.data[1:]))


def square(w):
    return [replace(x, digit=d) for x, d in zip(labels(w), fill(w), strict=True)]


def change(xs, index, **fields):
    ys = xs.copy()
    ys[index] = replace(ys[index], **fields)
    return ys


def small():
    table = fixture(1)[1]
    table[2] = table[0]  # same effects, distinct index
    table[3] = (0, None, None)
    check = rule(table)
    one = [tag(square(1)[0], 3)]
    two = square(2)
    twin = [tag(x, 2) if x.y else x for x in two]
    good = [one, two, twin]
    bad = [
        change(one, 0, digit=(5, 2, 1, -1, 0)),  # corner diagonal seed
        change(one, 0, digit=(6, 1, 3, -1, 0)),  # terminal pair
        change(one, 0, digit=(6, 2, 1, 0, 0)),   # anti-diagonal null
        change(one, 0, digit=(6, 2, 1, -1, 1)),  # terminal right carry
        [twin[0], *two[1:]],                       # split row instruction
        change(two, 2, digit=(2, 2, 1, -1, 0)),   # horizontal carry
        change(two, 3, digit=(5, 2, 1, -1, 0)),   # last digit
        change(two, 3, data=two[1].data),          # missing stop
        change(two, 3, sign=1),                    # sign at diagonal
    ]
    alphabet = list(dict.fromkeys(x for xs in good+bad for x in xs))
    c = size(10+len(alphabet))

    def sample(xs, yes, seed, *, broken=False, j=1):
        w = 1 if len(xs) == 1 else 2
        h, v = positions(w)
        if broken:
            v[0], v[1] = v[1], v[0]
        g, expected = graph(xs, h, v, alphabet, 1, j, seed)
        assert len(g) == 2*c*w*w-1+j
        hits = voters(g, alphabet, check, 1)
        assert (2*len(hits) == len(g)) == yes
        if yes:
            assert hits == expected
        return g

    hist = refine([sample(xs, True, i) for i, xs in enumerate(good + [two])])
    assert hist[1] != hist[2] and hist[1] == hist[3]
    for xs in bad:
        sample(xs, False, 22)
    sample(two, False, 23, broken=True)
    for j in (0, 2, 3):
        sample(one, False, 24, j=j)
    assert not voters([set(), set()], alphabet, check, 1)
    assert not voters([{1}, {0}, set()], alphabet, check, 1)
    print("fixture c, valid rigid graphs, rejected shuffled graphs", c, 4, len(bad)+4)


def longer():
    # Both length-three directions have genuinely uncut edges.
    w = 3
    xs = square(w)
    alphabet = list(dict.fromkeys(xs))
    g, expected = graph(xs, *positions(w), alphabet, 1, 1, 157)
    hits = voters(g, alphabet, rule(fixture(w-1)[1]), 1)
    assert hits == expected and 2*len(hits) == len(g)
    print("side three vertices and votes", len(g), len(hits))


if __name__ == "__main__":
    small()
    longer()
