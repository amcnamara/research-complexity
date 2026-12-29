"""Exact small tests for cut access, conditional repetition and serial gates."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def tournament(h):
    edges = tuple((i, j) for j in range(h) for i in range(j))
    words = tuple(range(1 << len(edges)))
    masks = tuple(sum(1 << l for l, (i, j) in enumerate(edges)
                      if ((z >> i) ^ (z >> j)) & 1) for z in range(1 << (h-1)))
    return edges, words, masks


def gates(h, word):
    """Assign each colour once. Read every comparison through its two fixed pins."""
    c = [0]
    alive = [1]
    pos = 0
    for j in range(1, h):
        colour = 0
        for i in range(j):
            colour |= c[i] & alive[i]
        c.append(1 ^ colour)
        wins = 0
        for i in range(j):
            masked = (c[i] ^ c[j]) & ((word >> pos) & 1)
            wins |= masked & alive[i]
            pos += 1
        alive = [v & (1 ^ wins) for v in alive] + [wins]
        assert sum(alive) == 1
    return alive.index(1)


def direct(h, word):
    a = 0
    for j in range(1, h):
        if (word >> (j * (j-1)//2 + a)) & 1:
            a = j
    return a


def ordered(h, rounds):
    edges, _, masks = tournament(h)
    assert 2**rounds < h
    count = 0
    # Enumerate fixed histories of cuts. Replies may be constructed online.
    for hist in product(range(1 << (h-1)), repeat=rounds):
        high = tuple(range(h))
        low = ()
        seen = []
        for z in hist:
            sides = [tuple(i for i in high if (z >> i) & 1 == j) for j in (0, 1)]
            if len(sides[0]) < len(sides[1]):
                sides.reverse()
            high, low = sides[0], low + sides[1]
            assert not any((masks[z] >> l) & 1 for l, (i, j) in enumerate(edges)
                           if i in high and j in high)
            seen.append(z)
        assert len(high) >= 2
        replies, winners = set(), set()
        for rest in permutations(high):
            order = low + rest
            b = sum(1 << l for l, (i, j) in enumerate(edges)
                    if order.index(i) < order.index(j))
            replies.add(tuple(b & masks[z] for z in seen))
            winners.add(gates(h, b))
        assert len(replies) == 1 and winners == set(high)
        count += 1
    return count


def exact(h, copies, rounds, aux=0):
    edges, words, masks = tournament(h)
    n = len(edges)
    cuts = tuple(sum(m << (i*n) for i, m in enumerate(choice))
                 for choice in product(masks, repeat=copies))
    tasks = tuple(product(words, repeat=copies))
    win = [tuple(gates(h, b) for b in t) for t in tasks]
    # Tuple order is lexicographic, so assign the last copy low bits.
    aux_masks = tuple(range(1, 1 << (n*copies))) if aux else ()

    @cache
    def opt(s, t, a):
        score = Counter(win[x] for x in s).most_common(1)[0][1]
        if score == len(s):
            return score
        for is_aux in (False, True):
            if (a if is_aux else t) == 0:
                continue
            for m in aux_masks if is_aux else cuts:
                parts = {}
                for x in s:
                    r = ((x & m).bit_count() % 2) if is_aux else x & m
                    parts.setdefault(r, []).append(x)
                if len(parts) > 1:
                    score = max(score, sum(opt(tuple(p), t-int(not is_aux), a-int(is_aux))
                                           for p in parts.values()))
                if score == len(s):
                    return score
        return score

    return opt(tuple(range(len(tasks))), rounds, aux), len(tasks)


def fibres():
    # A toy four-bit parity field, with its first three positions serving as taps.
    sets = [[x for x in range(16) if x.bit_count() % 2 == p] for p in (0, 1)]
    trials = 0
    for group in sets:
        for other in range(16):
            assert Counter((x ^ other) & 7 for x in group) == Counter(range(8))
            trials += 1
    return trials


if __name__ == "__main__":
    trials = 0
    for h in range(2, 7):
        for b in tournament(h)[1]:
            assert direct(h, b) == gates(h, b)
            trials += 1
    print("gate trials", trials, "transitive histories", ordered(3, 1) + ordered(5, 2))
    print("toy conditional laws", fibres())
    for h in (3, 4, 5):
        for t in range(3):
            v, q = exact(h, 1, t)
            assert 2**t >= h or v < q
            print(h, t, v, q)
            if h == 3:
                assert exact(h, 2, t) == (v*v, q*q)
                v1, q1 = exact(h, 2, t, 1)
                assert q1 == q*q and v1 <= 2*v*v
                print("joint with one linear answer", v1, q1)
