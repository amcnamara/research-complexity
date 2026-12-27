"""First arrivals on a single word. Only the test harness sees positions."""
from itertools import product


def run(machine, w):
    q, advance = machine
    tape = "<" + w + ">"
    x = y = peak = frontier = 0
    cuts = {}
    while True:
        peak = max(peak, abs(x - y))
        if max(x, y) > frontier:
            frontier += 1
            cuts[frontier - 1] = q, x >= y, tape[min(x, y):frontier]
        if q in ("yes", "no"):
            return q == "yes", peak, cuts
        q, i, j = advance(q, tape[x], tape[y])
        x = min(x + i, len(w) + 1)
        y = min(y + j, len(w) + 1)


def slide(gap, period):
    """At each period's last step require a zero under the rear head."""
    def step(q, x, y):
        if x == "<":
            return -gap, 1, 1
        if y == ">":
            return ("yes" if q == 0 else "no"), 1, 1
        if q < 0:
            return q + 1, 0, 1
        if q == period - 1 and x != "0":
            return "no", 0, 0
        return (q + 1) % period, 1, 1
    return "start", step


def cross(gap):
    """Exchange the leader twice by taking turns to move."""
    def step(q, x, y):
        if x == "<":
            return -gap, 1, 1
        if ">" in (x, y):
            return ("yes" if q == 0 else "no"), 0, 0
        if q < 0:
            return q + 1, 0, 1
        left = q < 2 * gap
        return (q + 1) % (4 * gap), int(left), int(not left)
    return "start", step


def erasures():
    lost = overlaps = 0
    for g in range(1, 17):
        for j in range(g):
            p = j + 1
            bits = [0] * p
            for i in range(g):
                bits.append(bits[i] ^ (i == j))
            w = "".join(map(str, bits))
            machine = slide(g, p)
            ok, peak, cuts = run(machine, w)
            assert ok and peak == g
            q, side, a = cuts[g]
            q2, side2, b = cuts[g + p]
            assert (q, side) == (q2, side2)
            assert [i for i in range(g) if a[i] != b[i]] == [j]
            assert not run(machine, w + w[g:])[0]
            lost += 1
            overlaps += p < g
    print("false replays with one bit omitted", lost, "overlapping", overlaps)


def complete():
    good = overlap = 0
    for g in range(1, 9):
        for p in range(1, g + 1):
            for prefix in product("01", repeat=p):
                w = "".join(prefix) * (g // p + 2)
                w = w[:g + p]
                machine = slide(g, p)
                ok, peak, cuts = run(machine, w)
                assert ok == (prefix[-1] == "0")
                assert peak == g
                if not ok:
                    assert len(w) not in cuts
                    continue
                assert cuts[g] == cuts[len(w)]
                for copies in (1, 2, 7):
                    assert run(machine, w + w[g:] * copies)[:2] == (True, g)
                good += 1
                overlap += p < g
        v = ("01010101"[:g]) * 3
        machine = cross(g)
        ok, peak, cuts = run(machine, v)
        assert ok and peak == g and cuts[g] == cuts[len(v)]
        assert cuts[2*g][1] != cuts[g][1]
        assert run(machine, v + v[g:] * 4)[:2] == (True, g)
    print("complete slide replays", good, "overlapping", overlap, "crossing cases", 8)


def edges():
    # Empty seam, with the last arrival at the right marker.
    sync = ("go", lambda q, x, y: ("yes" if x == ">" else "go", 1, 1))
    ok, peak, cuts = run(sync, "010")
    assert ok and peak == 0 and cuts[0] == cuts[3]
    assert run(sync, "010" * 11)[:2] == (True, 0)
    # The leader halts on a move landing on a binary cell, before seeing EOF.
    early = ("go", lambda q, x, y: ("yes", 1, 0))
    for w in ("1", "11", "101111", "1" * 100):
        assert run(early, w)[:2] == (True, 1)
    # A raw repeat need not pass the external test at its original length.
    # At multiplier 1/2 first pass for gap 4 occurs at length 127.
    for n in (5, 126, 127, 128):
        ok, d, _ = run(slide(4, 1), "0"*n)
        assert ok and (2*d <= (n+1).bit_length()) == (n >= 127)


if __name__ == "__main__":
    erasures()
    complete()
    edges()
