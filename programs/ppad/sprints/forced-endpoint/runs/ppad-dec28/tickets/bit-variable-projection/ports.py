"""Closed synthetic checks for the two-edge example and the joined copies.

Enumerate all two-bit proposal pairs and all words of a small model of
the outer join. This checks the context tests and totalized port maps.
The component graph is supplied explicitly, with a known last word.
"""

from itertools import product


def necessity():
    trials = 0
    for data in product(range(2), repeat=2):
        for array in product(range(2), repeat=4):
            zero = (0,) * 8
            u = (1, 0, *data, 0, 0, 0, 0)
            v = (1, 1, *data, *(data[i] for i in array))

            def step(w):
                return (1, w[0], *data, *(w[2 + i] for i in array))

            def back(w):
                b = w[1]
                return (b, 0, *(b * x for x in data), 0, 0, 0, 0)

            assert back(zero) == zero
            assert {(x, step(x)) for x in product(range(2), repeat=8)
                    if back(step(x)) == x} == {(zero, u), (u, v)}
            trials += 1
    print("Two-step array/list pairs", trials)


# Three tags. Hub and attached copies use an old word and a claimed terminal.
# The fourth tag provides dead words and additional invalid states.
C, L, R, INVALID = range(4)
WORDS = list(product(range(4), repeat=4))
ZERO = (C, 0, 0, 0)
DEAD = ((INVALID, 0, 0, 0), (INVALID, 0, 0, 1))
# Nonzero terminal 1 or 2. Path 0->1 or 0->1->2, isolate 2 if unused,
# and loop 3. The special graph at label zero has only 0->1.


def check(s, p):
    def terminal(x):
        return 1 + int(x != 0 and (s[x] ^ p[x]) & 1)

    def certificate(x):
        return terminal(x) if x else 0

    def move(word, fwd):
        tag, x, proof, w = word
        if tag == INVALID or proof != certificate(x):
            return None
        y = s[x] if fwd else p[x]
        if tag == C:
            if w or (p[y] if fwd else s[y]) != x:
                return None
            return (L if fwd else R, x, proof, 0)
        left = tag == L
        other = s[x] if left else p[x]
        if (p[other] if left else s[other]) != x:
            return None
        if w == 3 and other:
            return word
        if w > terminal(other):
            return None
        if left == fwd:
            if w == terminal(other):
                return (R if left else L, other, certificate(other), terminal(x))
            return (tag, x, proof, w + 1)
        if not w:
            return (C, x, proof, 0)
        return (tag, x, proof, w - 1)

    def total(word, fwd):
        if word in DEAD:
            return word if fwd else DEAD[1 - word[-1]]
        if word == ZERO and not fwd:
            return ZERO
        return move(word, fwd) or DEAD[0]

    expected = set()
    for a, b in enumerate(s):
        if p[b] != a:
            continue
        chain = [(C, a, certificate(a), 0)]
        chain += [(L, a, certificate(a), i) for i in range(terminal(b) + 1)]
        chain += [(R, b, certificate(b), j) for j in reversed(range(terminal(a) + 1))]
        chain += [(C, b, certificate(b), 0)]
        assert len(chain) == 4 + terminal(a) + terminal(b)
        expected.update(zip(chain, chain[1:]))
        for tag, context, active in ((L, a, b), (R, b, a)):
            if active:
                loop = (tag, context, certificate(context), 3)
                expected.add((loop, loop))

    assert total(ZERO, True) == (L, 0, 0, 0)
    assert total(ZERO, False) == ZERO
    forward = {word: total(word, True) for word in WORDS}
    backward = {word: total(word, False) for word in WORDS}
    actual = {(u, v) for u, v in forward.items() if backward[v] == u}
    assert actual == expected
    assert {(u, v) for v, u in backward.items() if forward[u] == v} == expected
    out, inc = {u for u, _ in actual}, {v for _, v in actual}
    for x in range(4):
        hub = (C, x, certificate(x), 0)
        assert (hub in out) == (p[s[x]] == x)
        assert (hub in inc) == (s[p[x]] == x)
    assert all(u[0] == C for u in out ^ inc)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    necessity()
    pairs = 0
    for maps in product(range(4), repeat=8):
        s, p = maps[:4], maps[4:]
        if s[0] and p[0] == p[s[0]] == 0:
            check(s, p)
            pairs += 1
    print("Source-valid proposal pairs", pairs, "total joined words", pairs * len(WORDS))
