"""An explicit deterministic tape table for the full-storage bound.
The encoder is offline. Neither of the two step functions sees an index,
length, trie or nonlocal symbol. All physical steps cost one.
"""
from itertools import combinations, product
from math import isqrt
from random import Random

ZERO, ONE, START, FORCED0, FORCED1, LIGHT0, LIGHT1, TALLY, BEGIN, SEP, END, LEAF = range(12)
WIDTH, NEAR, FAR, EOF = 4, 1, 2, 2


def encode(rows, size):
    """Equal-length binary rows. Emit tokens for the bitwise trie."""
    assert rows and len({len(x) for x in rows}) == 1
    depth = len(rows[0])
    data = list(map(int, bin(size)[2:])) + [START]
    stack = [(rows, 0, 0)]
    while stack:
        words, i, rank = stack.pop()
        if words is None:
            data.extend([SEP] + [TALLY]*(rank+1) + [END])
            continue
        while i < depth:
            parts = [[w for w in words if w[i] == bit] for bit in range(2)]
            i += 1
            if not parts[0] or not parts[1]:
                data.append(FORCED0 + bool(parts[1]))
                continue
            light = int(len(parts[1]) < len(parts[0]))
            data.extend([LIGHT0 + light] + [TALLY]*(rank+1) + [BEGIN])
            stack.append((parts[1-light], i, rank))
            stack.append((None, None, rank))
            stack.append((parts[light], i, rank+1))
            break
        else:
            data.append(LEAF)
    return [tok >> j & 1 for tok in data for j in range(WIDTH)]


# Results of the logical transition are next state, new mark, move, advance.
def logical(q, token, flag, e):
    if q == "header":
        return ("parse" if token == START else q), 0, 1, 0
    if q == "drain":
        return ("reject" if e == EOF else q), 0, 0, int(e != EOF)
    if q == "parse":
        if token == LEAF:
            return ("accept" if e == EOF else "drain"), 0, 0, 0
        if e == EOF:
            return "reject", 0, 0, 0
        if token in (FORCED0, FORCED1):
            return (q if e == token - FORCED0 else "drain"), 0, 1, 1
        assert token in (LIGHT0, LIGHT1)
        if e == token - LIGHT0:
            return "light", 0, 1, 1
        return "place", NEAR, 1, 1
    if q == "light":
        return ("parse" if token == BEGIN else q), 0, 1, 0
    if q == "place":
        if token == BEGIN:
            return "extend", 0, 1, 0
        return q, 0, 1, 0
    if q == "return":
        if flag == NEAR:
            return "next", 0, 1, 0
        return q, 0, -1, 0
    if q == "next":
        return ("probe" if token == SEP else "shift"), NEAR, 1, 0
    if q in ("probe", "shift"):
        if flag != FAR:
            return q, 0, 1, 0
        if q == "probe" and token == END:
            return "erase", 0, -1, 0
        return "extend", 0, 1, 0
    if q == "extend":
        return "return", FAR, -1, 0
    if q == "erase":
        if flag == NEAR:
            assert token == SEP
            return "enter", 0, 1, 0
        return q, 0, -1, 0
    assert q == "enter"
    return ("parse" if token == END else q), 0, 1, 0


# A fresh tape digit is 0 or 1. Overlay a mark only on a token's
# first cell. Read and move in bounded phases with finite buffers.
def entry(q):
    return ("read", q, 0, 0, 0)


def step(state, cell, e):
    phase, q, j, z, flag = state
    if phase == "read":
        if j == 0:
            flag = cell >> 1
        z |= (cell & 1) << j
        if j+1 < WIDTH:
            return ("read", q, j+1, z, flag), cell, 1, 0
        return ("rewind", q, j-1, z, flag), cell, -1, 0
    if phase == "rewind":
        if j:
            return ("rewind", q, j-1, z, flag), cell, -1, 0
        next_q, mark, move, advance = logical(q, z, flag, e)
        if next_q in ("accept", "reject"):
            return next_q, cell, 0, 0
        return ("move", next_q, WIDTH, move, advance), (cell & 1) | (mark << 1), 0, 0
    assert phase == "move"
    if j == 1:
        return entry(q), cell, z, flag
    return ("move", q, j-1, z, flag), cell, z, 0


def run(data, word):
    tape = data.copy()
    head = cur = t = skips = 0
    state = entry("header")
    while state not in ("accept", "reject"):
        assert 0 <= head < len(tape) and cur <= len(word)
        e = word[cur] if cur < len(word) else EOF
        state, tape[head], move, adv = step(state, tape[head], e)
        if state == ("move", "place", WIDTH, 1, 1):
            skips += 1
        head += move
        cur += adv
        t += 1
        assert t <= 200 * (len(data) + len(word))
    assert cur == len(word) and tape == data
    return state == "accept", t, skips


# Test input generation. Only the offline encoder knows the permutation.
def permute(word):
    k = isqrt(len(word)//5)
    dst = list(word)
    for z in range(k*k):
        a, b = divmod(z, k)
        for j in range(1, 5):
            u, v = (a + 2*b + j-1, b) if j < 3 else (a, b + 2*a + j-3)
            dst[5*(u % k*k + v % k) + j] = word[5*z + j]
    return tuple(dst)


def family(N, size, kind, rng):
    if kind == "comb":
        return [tuple(int(i == j) for i in range(N)) for j in range(size-1)] + [(0,)*N]
    if kind == "even":
        return [tuple(j >> i & 1 for i in range(N)) for j in range(size)]
    rows = set()
    while len(rows) < size:
        rows.add(tuple(rng.randrange(2) for _ in range(N)))
    return sorted(rows)


def main():
    small = list(product(range(2), repeat=3))
    tests = 0
    for k in range(1, 9):
        for S in combinations(small, k):
            data = encode(S, 3)
            for word in small:
                assert run(data, word)[0] == (word in S)
                tests += 1
    print("arbitrary dictionary checks", tests)
    rng = Random(4831)
    tests = 0
    for M in (1, 2, 3, 4, 5, 8):
        m = M**3
        worst, most = 0, 0
        for kind in ("comb", "even", "random"):
            A = family(m, M, kind, rng)
            rows = [x + permute(x) for x in A]
            data = encode(rows, m)
            # Probe all continuations at the two smallest lengths.
            if M <= 2:
                candidates = [x+y for x in A for y in product(range(2), repeat=m)]
            else:
                candidates = rows + [row[:-1] + (1-row[-1],) for row in rows]
                candidates += [r[:m]+rows[(j+1) % M][m:] for j, r in enumerate(rows)]
            outsider = next((x for x in family(m, M+1, "random", rng) if x not in A))
            candidates.extend([outsider+permute(outsider), outsider+rows[0][m:],
                               rows[0][:-1], rows[0]+(0,)])
            for word in candidates:
                answer, t, skips = run(data, word)
                assert answer == (word in rows)
                worst, most = max(worst, t), max(most, skips)
                tests += 1
        print("m, M", m, M, "maximum observed steps", worst, "max skips", most)
    print("permutation trials", tests)


if __name__ == "__main__":
    main()
