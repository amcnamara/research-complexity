"""Finite Euler and inclusion checks on one interval and its two split endpoint rows."""
from itertools import product


def subsets(s):
    seq = tuple(s)
    for pick in product((False, True), repeat=len(s)):
        yield frozenset(x for x, keep in zip(seq, pick) if keep)


def weight(s):
    return (-1) ** len(s)


def check(length):
    # C=Q=[0,1], R=[0,2]. For 1/2,-1/2,3/2,3 these are the old endpoint hits.
    tests = ((True, True, True), (True, False, True),
             (True, True, False), (False, False, False))
    blocks = {i: frozenset((i, j) for j in range(length)) for i in range(2)}
    labels = blocks[0] | blocks[1]
    forced = {s: frozenset(i for i in blocks if blocks[i] <= s) for s in subsets(labels)}
    matches = 0
    for closed, left, right in tests:
        def old(hit):
            return int(closed and len(hit) < 2 and (0 not in hit or left)
                       and (1 not in hit or right))

        # An unsaturated block can support a positive total slack in its remaining entries.
        for i in forced:
            for s in subsets(labels - i):
                hits = {t for t in subsets(s) if old(forced[i | t])}
                euler = sum(map(weight, hits))
                partial = [j for j in s if not blocks[j[0]] <= (i | s)]
                if partial:
                    v = partial[0]
                    assert all((t | {v}) in hits for t in hits)
                    assert euler == 0
                else:
                    selected = frozenset(j for j in blocks if blocks[j] & s)
                    old_euler = sum(weight(t) * old(forced[i] | t) for t in subsets(selected))
                    shift = len(s) - len(selected)
                    assert euler == (-1) ** shift * old_euler
                matches += 1
    # A single inequality removal from a nonempty whole-block mask gives
    # a partial mask, so a strict inclusion into the whole mask factors there.
    if length > 1:
        for s in (blocks[0], blocks[1], labels):
            for j in s:
                partial = s - {j}
                assert any(blocks[i] & partial and not blocks[i] <= partial for i in blocks)
    print("parts", length, "disjoint face and mask checks", matches)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without optimization.")
    for length in range(1, 5):
        check(length)
