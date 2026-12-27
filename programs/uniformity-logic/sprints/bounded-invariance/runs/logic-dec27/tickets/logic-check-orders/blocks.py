"""Adverse tests for fixed six-event traces and for simultaneous clocks.

The four events are front 0, front 1, rear 0, rear 1 in a one-state
accepting control. In particular a repeated symbol need not be unique.
Points are zero-based ranks of the fixed first order.
"""
from itertools import combinations, permutations, product

K = 13
N = 6*K
FIXED = tuple(range(N))
HEADS = tuple(range(0, N, K))


def realize(events, order):
    answer = []
    for i in order:
        a = events[i]
        indices = (0, 1, 3, 2, 5, 4, 6,
                   7+(a & 1), 8-(a & 1), 9,
                   10+(a >> 1), 11-(a >> 1), 12)
        answer.extend(K*i+j for j in indices)
    return tuple(answer)


def read(p, *, omit_six=False):
    """Read via reversed edges alone. Return the full decoded trace or None."""
    assert tuple(sorted(p)) == FIXED
    if p[0] != 0:
        return None
    rank = {x: i for i, x in enumerate(p)}
    marks = {x for x in FIXED[:-1] if rank[x+1]+1 == rank[x]}
    starts = {x for x in FIXED if x+2 in marks and x+4 in marks}
    if starts != set(HEADS) or set(p[::K]) != starts:
        return None
    if any(x % K not in (2, 4, 7, 10) for x in marks):
        return None
    letters = tuple(int(h+7 in marks) + 2*(h+10 in marks) for h in HEADS)
    side = [letters[x//K] // 2 for x in FIXED]
    if any(side[x] != (i//K)%2 for i, x in enumerate(p)):
        return None
    if any(letters[p[h]//K]+2 != letters[p[h+K]//K] for h in HEADS[::2]):
        return None
    for x, y in combinations(FIXED, 2):
        if omit_six and (x % K == 6 or y % K == 6):
            continue
        if side[x] == side[y] and ((rank[y] < rank[x]) != (x+1 == y and x in marks)):
            return None
    return letters


def check_words():
    tried = accepted = 0
    for others in combinations(range(1, 6), 2):
        f = (0, *others)
        r = tuple(i for i in range(6) if i not in f)
        indices = tuple(i for pair in zip(f, r) for i in pair)
        for bits in product((0, 1), repeat=6):
            trace = tuple(b + 2*(i in r) for i, b in enumerate(bits))
            p = realize(trace, indices)
            got = read(p)
            tried += 1
            if all(bits[x] == bits[y] for x, y in zip(f, r)):
                assert got == trace and p[:2] == (0, 1)
                assert read((1, 0) + p[2:]) is None
                accepted += 1
            else:
                assert got is None
    print("balanced six-event patterns, equal projections", tried, accepted)


def tamper():
    trace = (0, 0, 0, 2, 2, 2)
    p = realize(trace, (0, 3, 1, 4, 2, 5))
    assert read(p) == trace
    valid = thin = 0
    for perm in permutations(range(6)):
        # Move only the unmarked point just before the first payload slot.
        q = tuple(K*perm[x//K]+6 if x % K == 6 else x for x in p)
        valid += read(q) == trace
        thin += read(q, omit_six=True) == trace
    assert valid == 1 and thin == 36
    print("same trace after quiet-point permutations, full and weakened", valid, thin)
    cuts = 0
    for i, j in combinations(FIXED, 2):
        q = list(p)
        q[i], q[j] = q[j], q[i]
        assert read(q) != trace
        cuts += 1
    print("single transpositions changing or destroying that trace", cuts)


def indexed():
    # Two tapes, two indexed copies of each move, outward then back.
    # The value at each head before the first write and the outward read
    # are both blank. A tag is the only field separating duplicate effects.
    seen = set()
    for i, j in product(range(2), repeat=2):
        rows = []
        for time, (tag, heads) in enumerate(((i, (0, 0)), (2+j, (-1, 1)), (4, (0, 0)))):
            rows.append(tuple((tag, x == -2, x == 2, x == 0, x == -time, x == time,
                               x == heads[0], x == heads[1],
                               int(time > 0 and x == 0 or time == 2 and x == -1),
                               int(time > 0 and x == 0 or time == 2 and x == 1))
                              for x in range(-2, 3)))
        flat = tuple(c for row in rows for c in row)
        seen.add(flat)
    assert len(seen) == 4
    assert len({tuple(c[1:] for c in word) for word in seen}) == 1
    # Independent choices of the two copies could pass all read/write tests.
    assert sum(u == v for u, v in product(seen, repeat=2)) == 4
    print("matched indexed traces, otherwise identical pairings", len(seen), len(seen)**2)


def clocks():
    trials = 0
    for j in range(9):
        for d in range(1, 5):
            # Simulate physical tape positions, including holding on emission.
            pos, direction = [0]*d, [1]*d
            for t in range(1, (j+2)**d + 1):
                pulse = True
                for s in range(d):
                    if not pulse:
                        break
                    if pos[s]+direction[s] in range(j+2):
                        pos[s] += direction[s]
                        pulse = False
                    else:
                        direction[s] *= -1
                assert pulse == (t == (j+2)**d)
                trials += 1
    print("timer ticks checked", trials)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_words()
    tamper()
    indexed()
    clocks()
