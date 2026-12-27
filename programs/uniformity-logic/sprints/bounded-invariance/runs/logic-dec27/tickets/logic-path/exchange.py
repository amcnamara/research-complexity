"""Two orientations of a designated exchange. Run python3 -B exchange.py."""
from collections import defaultdict
from itertools import permutations
from math import factorial

from groups import compiled_slot, different, size, slots
from encoding import control, relabel, write_word


def queries(word, q):
    """Return gate and complete fixed list of (size, graph) queries before any answers."""
    if word[:2] not in ((1, 2), (2, 1)):
        return None, ()
    side = int(word[0] == 2)
    w = (1, 2) + word[2:]
    test = compiled_slot(len(w), control["path"](w), q, True)
    if test is None:
        return None, ()
    u, (head, no, yes) = test
    tail = yes if side else no
    return side, tuple((u, g) for g in (head,) + tail)


def evaluate(plan, bit):
    side, reads = plan
    answers = [bit(g) for _, g in reads]
    return bool(answers) and answers[0] == side and any(x != side for x in answers[1:])


def orbit_keys(u):
    perms = list(permutations(range(u)))
    return {g: min(relabel(u, g, p) for p in perms) for g in range(1 << (u*u))}


def one_query(u, keys):
    # Every depth-one Boolean query on this size is constant or a signed coordinate.
    # Record its value on zero and on the single-class indicators, all invariant.
    reps = sorted(set(keys.values()))
    images = [{relabel(u, g, p) for p in permutations(range(u))} for g in reps]
    signatures = defaultdict(set)
    for b in (0, 1):
        signatures[(b,) * (1+len(images))].add(("constant", b))
        for g in keys:
            trace = (b,) + tuple(b ^ int(g in orbit) for orbit in images)
            signatures[trace].add(("coordinate", keys[g], b))
    assert all(len(opts) == 1 for opts in signatures.values())
    assert len(signatures) == 2 + 2*len(set(keys.values()))
    active = sum(len(orbit) > 1 for orbit in images)
    assert active == len(reps) - 4
    assert active * factorial(u) >= (1 << (u*u)) - 4
    return active


def main():
    total = 0
    for u in (2, 3):
        keys = orbit_keys(u)
        print(f"u={u}, {one_query(u, keys)} nontrivial orbits")
        for q in (2, 3, 4):
            v = size(u, q, True)
            for rank in range(slots(u, q, True)):
                w = write_word(v, rank)
                a, b = queries(w, q), queries((2, 1) + w[2:], q)
                if not a[1]:
                    assert not b[1]
                    continue
                assert all(len(y) <= q for _, y in (a, b))
                assert all(k == u for k, _ in a[1] + b[1])
                graphs = sorted({g for _, g in a[1] + b[1]})
                assert len({keys[g] for g in graphs}) == 1
                index = {g: i for i, g in enumerate(graphs)}
                _, test = compiled_slot(v, control["path"](w), q, True)
                for table in range(1 << len(graphs)):
                    def bit(g):
                        return (table >> index[g]) & 1
                    x, y = evaluate(a, bit), evaluate(b, bit)
                    assert not (x and y)
                    assert (x != y) == different(test, bit)
                    total += 1
            assert not queries(tuple(range(v, 0, -1)), q)[1]
    # A one-call pair comparator gives no difference on each related pair,
    # yet creates a spurious difference between distinct pairs at one length.
    def source(g):
        return bool(g & 9)  # a diagonal one on two vertices
    assert all(source(g) == source(relabel(2, g, p))
               for g in range(16) for p in permutations(range(2)))
    assert source(0) != source(9)
    for u, k in [(12, 37), (31, 162), (37, 216), (45, 298)]:
        n = 1 << (u*u)
        r = (u+1) << (u*(u-1))
        assert 2*sum(factorial(i) for i in range(k)) < n-r
        assert slots(u, 2, True) <= factorial(k)
    print(f"{total} assignments on distinct inputs to exchanged pairs, strict lower bounds OK")


if __name__ == "__main__":
    main()
