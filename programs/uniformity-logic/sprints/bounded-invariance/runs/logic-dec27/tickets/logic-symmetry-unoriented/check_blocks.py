"""Finite regression fixtures for the orientation guards. Run with python3 -B."""

from itertools import permutations

from lift import ALL, E, I, S, Lift, NextSentence, undirected


def expand(k, traversal, word, mask=0):
    return [k*i+j for i in traversal for j in
            (word[::-1] if mask >> i & 1 else word)]


def swap(k, order):
    out = list(order)
    i = 1 if k == 3 else 0
    out[i], out[i+1] = out[i+1], out[i]
    return out


def runs(perm):
    return any(a+1 == b and b+1 == c for a, b, c in zip(perm, perm[1:], perm[2:]))


def check(k):
    guard = Lift(k)
    word = guard.word
    assert guard.check_printing() == guard.characters()
    assert guard.violations(0, set(), [])
    assert guard.violations(2, {(0, 1), (1, 0)}, [0, 1])
    assert undirected([0, 1]) == undirected([1, 0])
    print(k, "guard characters", guard.characters())

    # With one source vertex the two E readings yield exactly two S relations.
    pairs = undirected(range(k))
    good = [p for p in permutations(range(k)) if not guard.violations(k, pairs, p)]
    mirror = tuple(k-1-i for i in word)
    assert set(good) == {word, word[::-1], mirror, mirror[::-1]}
    assert len({frozenset(undirected(p)) for p in good}) == 2
    if k == 3:
        assert (2, 0, 1) in good  # A swap at the wrong ranks may still accept.
    print("singleton readings", good)

    # Positive and negative guard predictions on the canonical expansions.
    # The same E is used for both S choices, including after whole reversal.
    ok = bad = 0
    for n in range(1, 7):
        pairs = undirected(range(k*n))
        for perm in permutations(range(n)):
            order = expand(k, perm, word)
            failed = guard.violations(k*n, pairs, order)
            assert bool(failed) == (k == 3 and runs(perm)), (perm, failed)
            if failed:
                bad += 1
                continue
            assert not guard.violations(k*n, pairs, order[::-1])
            assert guard.violations(k*n, pairs, swap(k, order))
            ok += 1
    print("canonical through six", ok, "accepted,", bad, "rejected")

    # Independently flip local readings before joining, holding the block
    # sequences fixed. Here even reversing one projected path creates no
    # shared step. Only the two constant masks per path should survive.
    n, perm = 4, (1, 3, 0, 2)
    survivors = set()
    for a in range(1 << n):
        graph = expand(k, range(n), tuple(range(k)), a)
        pairs = undirected(graph)
        assert pairs == undirected(graph[::-1])
        for b in range(1 << n):
            order = expand(k, perm, word, b)
            if not guard.violations(k*n, pairs, order):
                survivors.add((a, b))
    assert survivors == {(0, 0), (15, 0), (0, 15), (15, 15)}
    print("local reversal masks", sorted(survivors))

    # Check relativization with repeated endpoints, composition and complement.
    # In this test E and S in the source stand for directed D and T.
    probe = NextSentence()
    probe.same("same", E, S)
    probe.same("full", I @ ALL @ I, ALL)
    probe.subset("diagonal", (E @ ~E) & I, I)
    probe.require("missing", (ALL - I) - E)
    lifted = Lift(k, probe)
    assert lifted.characters() == lifted.check_printing()
    for n in range(1, 5):
        for perm in permutations(range(n)):
            if k == 3 and runs(perm):
                continue
            failed = probe.violations(n, zip(range(n-1), range(1, n)), perm)
            target = lifted.violations(k*n, undirected(range(k*n)), expand(k, perm, word))
            assert target == {"source " + name for name in failed}


if __name__ == "__main__":
    check(3)
    check(4)
