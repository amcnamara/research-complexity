"""Read a small exact-halt rule back from shuffled uncoloured graphs.

The finite alphabet is restricted to these fixtures and their mutations.
Only point, adjacency and alphabet are supplied to the local checks.
"""
from dataclasses import dataclass, replace

from ports import reader, make, need, size
from histories import fixture
from squares import digits


@dataclass(frozen=True)
class Letter:
    x: bool
    y: bool
    sign: int
    digit: tuple
    data: tuple


def labels(n):
    rows = fixture(n-1)[0]
    ds = digits(n, n)
    return [Letter(i == 0, j == 0, (i > j)-(i < j), ds[j][i], rows[j][i])
            for j in range(n) for i in range(n)]


def rule(table):
    def check(here, left, right, down, up):
        # The predecessor in time is available but not needed.
        need(here.x == up.x and here.y == right.y)
        for cut, stop, s, t in ((here.x, right.x, here.sign, right.sign),
                                (here.y, up.y, -here.sign, -up.sign)):
            need(not cut or s <= 0)
            if stop:
                need(s >= 0)
            else:
                need((s, t) in ((-1, -1), (-1, 0), (0, 1), (1, 1)))
        d, p, q, a, b = here.digit
        if not right.x:
            need((p, q, b) == right.digit[1:4])
            need(here.data[0] == right.data[0])
        state, nxt, instr = table[here.data[0]]
        if here.y:
            need(state == 0 and here.data[1:] == (0, 0, int(here.x), int(here.x)))
        if up.y:
            need(instr is None)
            return
        need(p*d-q*up.digit[0] == b-a)
        need(instr is not None and table[up.data[0]][0] == nxt)
        for i, (old, new, step) in enumerate(instr):
            head = here.data[3+i]
            if head:
                need(old == here.data[1+i])
                need(not (step == -1 and here.x or step == 1 and right.x))
            need(up.data[1+i] == (new if head else here.data[1+i]))
            arrive = head
            if step > 0:
                arrive = not here.x and left.data[3+i]
            elif step < 0:
                arrive = not right.x and right.data[3+i]
            need(up.data[3+i] == arrive)
    return check


def positions(n):
    h = [j*n + (i+1) % n for j in range(n) for i in range(n)]
    v = [((j+1) % n)*n+i for j in range(n) for i in range(n)]
    return h, v


def test(n):
    original = labels(n)
    h, v = positions(n)
    choices = [(original, h, v, True)]
    both = [i+n*n for i in range(n*n)]
    # Two disconnected squares and two squares linked across cuts.
    for join in (False, True):
        right, up = h+[x+n*n for x in h], v+[x+n*n for x in v]
        if join:
            for i in both:
                if original[i-n*n].x:
                    # Swap horizontal joins entering the first columns.
                    a, b = i-1+n-n*n, i-1+n
                    right[a], right[b] = right[b], right[a]
        choices.append((original*2, right, up, True))
    for field in ("x", "y"):
        choices.append(([replace(u, **{field: False}) for u in original], h, v, False))
    choices.append(([replace(u, x=False, y=False, sign=1) for u in original], h, v, False))
    # A wrong initial symbol on the first tape.
    broken = list(original)
    broken[0] = replace(broken[0], data=(0, 1, 0, 1, 1))
    choices.append((broken, h, v, False))
    if n > 1:
        broken = list(original)
        d, p, q, a, b = broken[0].digit
        broken[0] = replace(broken[0], digit=(d, p, q, a, (b+2) % 4-1))
        choices.append((broken, h, v, False))
        up = list(v)
        up[0], up[1] = up[1], up[0]
        choices.append((original, h, up, False))
    alphabet = list(dict.fromkeys(x for a, _, _, _ in choices for x in a))
    k = 10+len(alphabet)
    verify = rule(fixture(n-1)[1])
    total = 0
    for z, (xs, right, up, valid) in enumerate(choices):
        g, blocks = make([alphabet.index(x) for x in xs], right, up, k, 64+z)
        get, _ = reader(g, k, lambda *colors: verify(*(alphabet[i] for i in colors)))
        hits = {f: r for f in range(len(g)) if (r := get(f)) is not None}
        assert (2*len(hits) == len(g)) == valid
        if valid:
            assert len(hits) == size(k)*len(xs)
            assert hits == {f: root for root, tail, _ in blocks for f in tail}
        total += len(g)
    print("side", n, "alphabet", len(alphabet), "graphs", len(choices), "starts", total)


if __name__ == "__main__":
    for side in (1, 2, 3):
        test(side)
