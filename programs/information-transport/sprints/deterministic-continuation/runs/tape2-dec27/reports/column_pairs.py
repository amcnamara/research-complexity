"""Finite tests for two guarded intervals and a shared pairing of payloads."""

from collections import defaultdict
from itertools import product
from math import comb


def price(length, changed, alphabet):
    return (length*(length+1))**2 * comb(length, changed) * (alphabet-1)**changed


def side(word, budget, alphabet):
    changed = 0
    for length, symbol in enumerate(word, 1):
        changed += symbol != 0
        if price(length, changed, alphabet) >= budget:
            return word[:length], True
    return word, False


def summaries():
    count = 0
    for alphabet in (2, 3):
        words = [w for n in range(1, 9) for w in product(range(alphabet), repeat=n)]
        for budget in (16, 64, 256, 1024, 4096):
            records = {side(w, budget, alphabet) for w in words}
            assert len(records) <= (1+alphabet)*budget
            for w, hit in records:
                old = w[:-1] if hit else w
                assert price(len(old), sum(x != 0 for x in old), alphabet) < budget
                assert hit == (price(len(w), sum(x != 0 for x in w), alphabet) >= budget)
            count += len(words)
    return count


def read(tape, x):
    i, word = tape
    return word[i+x] if 0 <= i+x < len(word) else 0


def describe(tape, budget):
    i, word = tape
    return side(word[i::-1], budget, 2), side(word[i:], budget, 2)


def replay(tape, bounds, steps):
    """Stop on the first boundary scan, allowing rewrites, holds and reversals."""
    head, writes, history = 0, {}, []
    for step in steps:
        old = writes.get(head, read(tape, head))
        history.append(old)
        if head in bounds:
            return (head, tuple(history))
        writes[head] = 1-old
        head += step
    return (None, tuple(history))


def compare():
    totals = [0, 0, 0]
    paths = list(product((-1, 0, 1), repeat=6))
    paths.extend(((1,)*8 + (-1,)*15, (-1,)*8 + (1,)*15))
    for budget in (16, 64, 256):
        classes = defaultdict(list)
        for size in range(1, 7):
            for cells in product((0, 1), repeat=size):
                for i in range(size):
                    tape = i, cells
                    classes[describe(tape, budget)].append(tape)
        for (left, right), tapes in classes.items():
            if len(tapes) == 1:
                continue
            bounds = set()
            if left[1]:
                bounds.add(1-len(left[0]))
            if right[1]:
                bounds.add(len(right[0])-1)
            for steps in paths:
                reference = replay(tapes[0], bounds, steps)
                for t in tapes[1:]:
                    assert replay(t, bounds, steps) == reference
                    p = reference[0]
                    totals[0 if p is None else 1 if p < 0 else 2] += 1
    assert min(totals) > 0
    return totals


def pair(h, joint, block):
    """Sort first by all records, then by the payload. Swap the block halves."""
    ordered = sorted(range(1 << h), key=lambda u: (joint[u], u))
    perm = [None] * len(ordered)
    bad = set()
    for start in range(0, len(ordered), block):
        group = ordered[start:start+block]
        mixed = joint[group[0]] != joint[group[-1]]
        if mixed:
            bad.update(group)
        for j, u in enumerate(group):
            v = group[j ^ (block//2)]
            perm[u] = v
            if not mixed:
                assert joint[u] == joint[v]
                assert abs(u-v) >= block//2
                assert u >> (h//8) != v >> (h//8)
    assert len(bad) <= (len(set(joint))-1)*block
    assert all(v != u and perm[v] == u for u,v in enumerate(perm))
    assert sorted(perm) == list(range(1 << h))
    return len(perm), len(bad)


def partitions():
    total = missed = 0
    for bits in product(range(3), repeat=8):
        n, loss = pair(3, bits, 2)
        total += n
        missed += loss
    for h in range(8, 16):
        for shift in range(5):
            joint = [((u//3+shift) % 3, (u >> shift) % 2) for u in range(1 << h)]
            n, loss = pair(h, joint, 1 << (h//2))
            total += n
            missed += loss
    return total, missed


if __name__ == "__main__":
    print("directional words", summaries())
    print("stays, left exits, right exits", compare())
    print("payloads, discarded on mixed blocks", partitions())
