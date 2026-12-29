"""Test the fixed phase caller from menus.md. No graph search is performed."""
from itertools import product


def check(k, colour):
    g = 2**k
    # inner is the strict instance on k+2 bits from rows.md
    red = 2*g
    replies = tuple(range(red, red+g+1))
    ext = 1-colour

    def row(x, i, w):
        # name = (colour, active block, phase, payload); padding suppressed
        c, a, phase, u = x
        selected = (i-red) % g
        log = [(("index", phase), i)]
        for slot in range(g):
            if phase < 2 and slot == selected:
                log.append((("common",), w))
            else:
                log.append((("private", phase, slot), red))
        zero = (0, 0, 0, 0)
        sink = (colour, 0, 0, 1)
        if (c, a) != (ext, 1):
            return (sink if x == zero else x, zero if x == sink else x, log)
        shift = log[1+selected][1] % 2
        y = (c, 1, (phase+1) % 4, u ^ (shift if phase == 0 else 0))
        z = (c, 1, (phase-1) % 4, u ^ (shift if phase == 1 else 0))
        return y, z, log

    for x in product(range(2), range(2), range(4), range(2)):
        if x[:2] == (ext, 1):
            continue
        # All these proposals ignore both the controls and the data replies.
        y, z, _ = row(x, red, red)
        assert all(row(x, i, w)[:2] == (y, z) for i, w in product(replies, repeat=2))
        forward = row(y, red, red)[1] == x
        reverse = row(z, red, red)[0] == x
        if x == (0, 0, 0, 0):
            assert z == x != y and forward and not reverse
        else:
            assert (forward != reverse) == (x == (colour, 0, 0, 1))

    def conflicts(logs):
        seen, bad = {}, set()
        for visit, log in enumerate(logs):
            for pos, (q, w) in enumerate(log):
                if q in seen:
                    prev, answer = seen[q]
                    if w != answer:
                        bad.add((prev, (visit, pos)))
                else:
                    seen[q] = ((visit, pos), w)
        return bad

    def chosen(direction, i, j, bits):
        index = direction*g*g + i*g + j
        size = 1 << max(0, 2*k+1-bits)
        start = (index//size)*size
        return {((0, (e//g) % g+1), (1+e//(g*g), e % g+1))
                for e in range(start, start+size)}

    forced = set()
    # Coordinates of unused slots have distinct keys and no effect.
    # Vary both relevant controls and both full shared replies, including
    # different full replies with equal low bit. Third row has no common key.
    for phase, u in product((0, 1), range(2)):
        x = (ext, 1, phase, u)
        for i, j, w, v in product(replies, repeat=4):
            y, z, a = row(x, i, w)
            _, py, b = row(y, j, v)
            sz, _, c = row(z, j, v)
            assert len({x, y, z}) == 3
            bad = conflicts([a, b, c])
            wrong = (py == x) != (sz == x)
            assert wrong == (w % 2 != v % 2)
            if wrong:
                assert len(bad) == 1
                forced.update(bad)
                for bits in range(2*k+3):
                    menu = chosen(phase, i % g, j % g, bits)
                    assert len(menu) == 1 << max(0, 2*k+1-bits)
                    assert bad <= menu
    for phase, u, i, w, j, v in product((2, 3), range(2), replies, replies, replies, replies):
        x = (ext, 1, phase, u)
        y, z, _ = row(x, i, w)
        assert row(y, j, v)[1] == row(z, j, v)[0] == x
    assert forced == chosen(0, 0, 0, 0)
    print("colour", colour, "slots", g, "required static pairs", len(forced))


if __name__ == "__main__":
    for width in (1, 2, 3):
        for bit in (0, 1):
            check(width, bit)
