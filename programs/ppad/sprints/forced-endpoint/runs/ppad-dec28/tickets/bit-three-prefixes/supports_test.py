"""Finite checks on synthetic triples, supports and name permutations only."""
from itertools import combinations, product


def cube(n):
    return tuple(product((0, 1), repeat=n))


def pair_table(T):
    n = len(T[0])
    return {(i, j): {(x[i], x[j]) for x in T}
            for i in range(n) for j in range(n) if i != j}


def vary(col):
    return len(col) == 2


def conditional(Q, i, j, a):
    return {t for b, t in Q[i, j] if b == a}


def reconstruct_block(Q, n):
    # A block of length >=2. Use only pair supports, including for unary bits.
    D = [{a for a, _ in Q[i, (i + 1) % n]} for i in range(n)]
    split = next(((i, j) for i, j in Q if len(Q[i, j]) == 3), None)
    if split is None:
        p = next((i for i in range(n) if vary(D[i])), None)
        if p is None:
            return {tuple(next(iter(s)) for s in D)}
        return {tuple(a if i == p else next(iter(conditional(Q, p, i, a)))
                      for i in range(n)) for a in (0, 1)}
    p, t = split
    slots = [p, t]
    known = {}
    for pattern in Q[p, t]:
        for idx in range(2):
            if sum(y[idx] == pattern[idx] for y in Q[p, t]) == 1:
                j = slots[idx]
                a = pattern[idx]
                known[pattern] = tuple(a if i == j else
                                       next(iter(conditional(Q, j, i, a)))
                                       for i in range(n))
    assert len(known) == 2
    (missing,) = Q[p, t] - known.keys()
    (x,) = [word for bits, word in known.items() if bits[0] == missing[0]]
    z = tuple(x[i] if i == p or len(conditional(Q, p, i, x[p])) == 1
              else 1 - x[i] for i in range(n))
    return set(known.values()) | {z}


def mixed_only(T, Q, n):
    reps = [0]
    labels = [0]
    for i in range(1, n):
        hits = [j for j, p in enumerate(reps)
                if (0, 1) not in Q[p, i] and (0, 1) not in Q[i, p]]
        label = hits[0] if hits else len(reps)
        if not hits and len(reps) < 7:
            reps.append(i)
        labels.append(label)
    for i in range(n):
        for j in range(n):
            assert (labels[i] == labels[j]) == all(x[i] == x[j] for x in T)
    return len(set(labels))


def batched(Q, n, h, stats):
    # Position zero is the default, without its marginal in advance.
    p, active, retry = 0, False, None
    D = [None] * n
    pairs = {}
    probes = 0
    for start in range(1, n, h):
        group = range(start, min(start + h, n))
        probes += len(group)
        for i in group:
            pairs[i] = Q[p, i]
            D[i] = {b for _, b in pairs[i]}
        if start == 1:
            D[0] = {a for a, _ in pairs[1]}
            active = vary(D[0])
        if not active:
            changed = [i for i in group if vary(D[i])]
            if changed:
                p, active, retry = changed[0], True, start
                stats.add(("retry", p - start, len(group) < h))
    assert probes == n - 1
    if retry is not None:
        for k in range(h):
            # Rotation of the partner slots after the swap of 0 and p.
            j = 1 + (retry - 1 + k) % (n - 1)
            partner = j if j != p else 0
            reply = Q[p, partner]
            if j == retry + k and j != p:
                pairs[j] = reply
    if not active:
        stats.add(("constant",))
        return tuple(next(iter(d)) for d in D)
    if p == 0:
        stats.add(("first",))
    for side in (0, 1):
        choices = []
        for i in range(n):
            if i == p:
                choices.append({side})
            elif not vary(D[i]):
                choices.append(D[i])
            else:
                choices.append({b for a, b in pairs[i] if a == side})
        if all(len(c) == 1 for c in choices):
            return tuple(next(iter(c)) for c in choices)
    raise AssertionError("No side pinned")


def check_supports():
    blocks, schedules, stats = 0, 0, set()
    for n in range(2, 6):
        for k in range(1, 4):
            for T in combinations(cube(n), k):
                Q = pair_table(T)
                assert reconstruct_block(Q, n) == set(T)
                mixed_only(T, Q, n)
                blocks += 1
                for h in range(1, n):
                    assert batched(Q, n, h, stats) in T
                    schedules += 1
    # Force every column class, including later repetitions of the eighth.
    T = tuple(tuple(v) * 2 for v in zip(*cube(3)))
    assert mixed_only(T, pair_table(T), 16) == 8
    assert {("constant",), ("first",), ("retry", 0, True),
            ("retry", 3, False)} <= stats
    print("projection sets", blocks, "batch cases", schedules)


def check_misses():
    tried = 0
    for c in range(2, 5):
        space = set(cube(c))
        for guesses in combinations(space, (1 << (c - 1)) - 1):
            unused = space.difference(guesses)
            x, y = next((x, tuple(1 - v for v in x)) for x in unused
                        if tuple(1 - v for v in x) in unused)
            z = next(iter(unused - {x, y}))
            assert all(len(set(bits)) == 2 for bits in zip(x, y, z))
            tried += 1
    print("sets of missed proposals", tried)


def to_third(m, i, y):
    # All codes real or zero. Move the class containing i to class 0,3.
    P = 1 << ((m + 1).bit_length() - 3)
    t, j, r = i // (4 * P), (i // 4) % P, i % 4
    k = (y // 4) % P
    src, dst = 4 * (t * P + k) + r, 4 * k + 3
    if 3 <= src <= m:
        y = dst if y == src else src if y == dst else y
    if y < 4 * P and y % 4 == 3:
        y ^= 4 * j
    return y


def classes():
    count = 0
    for m in list(range(3, 74)) + [126, 127, 128, 129, 254, 255, 256, 257]:
        codes = list(range(m + 1))
        for i in range(3, m + 1):
            image = [to_third(m, i, x) for x in codes]
            assert sorted(image) == codes and image[:3] == [0, 1, 2]
            assert image[i] == 3
            count += 1
    print("slot-three permutations", count)


if __name__ == "__main__":
    assert __debug__
    check_supports()
    check_misses()
    classes()
