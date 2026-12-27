"""Exact checks of the four-letter return question. No extrapolation."""
from itertools import product

from timer import trace


def shift(w, p):
    b = (w[0] - (p == 2)) % 4
    return w[1:] + (b,), b or p


def explicit(n):
    queue = (0,)*(n-1) + (2,)
    word = queue
    seen = set()
    p = 2
    while any(queue[1:]):
        assert queue not in seen
        seen.add(queue)
        queue, p = shift(queue, p)
        word += (queue[-1],)
    assert queue == (2,) + (0,)*(n-1)
    for _ in range(2*n+1):
        queue, p = shift(queue, p)
        assert set(queue) == {0, 1}
    return "".join(f"{c:02b}" for c in word)


def number(n):
    # Count letters before the final queue, excluding the seed.
    m = 2*n-2
    mask = (1 << m) - 1
    w = p = 2
    j = 0
    while w & mask:
        b = ((w >> m) - (p == 2)) % 4
        w = ((w & mask) << 2) + b
        p = b or p
        j += 1
    assert w == 2 << m
    return j


def step(state, a, b):
    """One bit per moving head. The first name is the trailer."""
    fail = False, 0, 0
    if state == ():
        return ("initial", 0, ""), 1, 1
    phase, p, data = state
    if phase == "initial":
        if b == ">":
            return fail
        if not data:
            return (phase, p, b), 0, 1
        if data+b == "00":
            return (phase, 1, ""), 0, 1
        if p and data+b == "10":
            return ("rotate", 2, ""), 0, 1
        return fail
    if phase == "rotate":
        if b == ">":
            if data or p != 2:
                return fail
            return ("check", 0, ""), 0, 0
        if a == ">":
            return fail
        if not data:
            return (phase, p, a+b), 1, 1
        new = int(data[1]+b, 2)
        if new != (int(data[0]+a, 2) - (p == 2)) % 4:
            return fail
        return (phase, new or p, ""), 1, 1
    assert phase == "check"
    if a == ">":
        return (p == 1 and not data), 0, 0
    if not data:
        return (phase, p, a), 1, 0
    if data+a != ("00" if p else "10"):
        return fail
    return (phase, 1, ""), 1, 0


def test():
    words = set()
    for n in range(2, 8):
        w = explicit(n)
        words.add(w)
        assert len(w) == 2*(n+number(n))
        assert trace(step, w)[:2] == (True, 2*n)
        for s in ("0", "1", "10", "01", "01" + n*"00", n*"11"):
            assert not trace(step, w+s)[0]
    assert not any(len(w) < 16 for w in words)
    for i in range(17):
        for u in product("01", repeat=i):
            w = "".join(u)
            assert trace(step, w)[0] == (w in words)
    print("n steps bits digits-in-cap passes")
    for n in range(2, 13):
        j = number(n)
        m = 2*(n+j)
        ell = (m+1).bit_length()
        assert (ell >= 2*n) == (n+j >= 4**(n-1))
        print(n, j, m, ell, ell >= 2*n)


if __name__ == "__main__":
    test()
