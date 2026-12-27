"""Exact finite checks of the program, path counts and common-layer cut."""

from collections import Counter
from itertools import product
from math import comb
from random import Random

from scan import Scan, interval_cap


def run(p, x, i, v):
    s = p.initial
    a = cells = runs = 0
    last_table = False
    target = None
    for t in range(p.length):
        kind, index, low, high = p.gate(t, s)
        if kind == "V":
            assert index == cells
            cells += 1
            runs += not last_table
            if s[0] == "W" and low[0] == "S":
                assert target is None
                target = index
            bit = (v >> index) & 1
        else:
            assert (kind, index) == ("ix"[a % 2], a//2)
            a += 1
            bit = ((x if kind == "x" else i) >> (p.n-index-1)) & 1
        last_table = kind == "V"
        s = (low, high)[bit]
    assert a == 2*p.n and cells == p.h and target == i
    assert 1 <= runs <= p.k
    assert p.output(s) == (int(x == i) & (v >> i))
    return runs


def explore(p):
    # Keep the largest count reaching each label for each last wire kind.
    # Also track exact prefix consumption independently of the program.
    live = {(p.initial, False): (0, 0, 0)}
    peak = edges = 0
    starts = set()
    for t in range(p.length):
        states = {s for s, _ in live}
        peak = max(peak, len(states))
        assert peak <= p.width
        if p.n == 16 and t == 32:
            assert Counter((s[0], s[1]) for s in states) == {
                ("W", 0): 30, ("W", 1): 30, ("W", 2): 30, ("W", 3): 32}
        nxt = {}
        for (s, last), (a, cells, runs) in live.items():
            assert a + cells == t
            kind, index, low, high = p.gate(t, s)
            table = kind == "V"
            if table:
                assert index == cells < p.h
                cells += 1
                if not last:
                    starts.add(t)
                    runs += 1
            else:
                assert a < 2*p.n
                assert (kind, index) == ("ix"[a % 2], a//2)
                a += 1
            assert runs <= p.k
            for y in (low, high):
                key = y, table
                aa, cc, rr = nxt.get(key, (a, cells, 0))
                assert (aa, cc) == (a, cells)
                nxt[key] = a, cells, max(rr, runs)
                edges += 1
        live = nxt
    assert max(r for _, _, r in live.values()) == p.k
    for (s, _), (a, cells, _) in live.items():
        assert p.output(s) in (0, 1)
        assert (a, cells) == (2*p.n, p.h)
    return peak, edges, len(starts)


def diagonal(p, i):
    # Large examples only. Test the two ends of each skip, advancing
    # the clock and table cursor by its entire length in the harness.
    t = cells = 0
    state = p.initial
    while True:
        tag, index, low, high = p.gate(t, state)
        if tag == "V":
            assert index == cells
            if low[0] == "S":
                assert t == 2*p.n+i and cells == i
                assert (p.output(low), p.output(high)) == (0, 1)
                return
            assert low == high == state and state[0] == "W"
            group = p.groups[state[1]]
            digit = (i // group.block) % group.radix
            advance = digit * group.block
            assert advance > 0 and digit == state[3]
            assert p.gate(t+advance-1, state) == ("V", cells+advance-1, state, state)
            t += advance
            cells += advance
        else:
            assert tag in ("x", "i")
            state = (low, high)[(i >> (p.n-index-1)) & 1]
            t += 1
        assert t <= 2*p.n + i


def finite_scans():
    cases = full = large = edges = 0
    rng = Random(1794)
    for n in (2, 3):
        p = Scan(n)
        for x, i, v in product(range(p.h), range(p.h), range(1 << p.h)):
            run(p, x, i, v)
            cases += 1
    print("exhaustive inputs", cases)
    for n in range(2, 17):
        p = Scan(n)
        peak, steps, starts = explore(p)
        print(f"n={n} K={p.k} peak={peak} cap={p.width} starts={starts}")
        edges += steps
        for i in (0, p.h-1, rng.randrange(p.h), rng.randrange(p.h)):
            v = rng.getrandbits(p.h)
            for x in (i, i ^ (1 << rng.randrange(n))):
                runs = run(p, x, i, v)
                full += 1
                if i == 0:
                    assert runs == 1
                if i == p.h-1:
                    assert runs == p.k
        if n <= 13:
            for i in range(p.h):
                diagonal(p, i)
                large += 1
    for n in (14, 15, 16, 23, 31, 32, 33, 63, 64, 65, 101, 127, 128, 129, 255, 256, 512, 1024):
        p = Scan(n)
        for i in [0, 1, p.h-2, p.h-1, p.h//2] + [rng.randrange(p.h) for _ in range(12)]:
            diagonal(p, i)
            large += 1
    print(f"full samples={full}, reply edges={edges}, accelerated diagonal cases={large}")


def graphs():
    # All four-layer descriptions of width two with one source. Order
    # of test successors is irrelevant to the count. An unmarked gate
    # has one successor. A marked gate can have one or both successors.
    gates = [(0, (0,)), (0, (1,)), (1, (0,)), (1, (1,)), (1, (0, 1))]
    totals = variable = crossed = varied_length = 0
    for code in product(gates, repeat=7):
        layers = [code[:1], code[1:3], code[3:5], code[5:]]
        paths = [(0, "")]
        cost = 0
        w = 1
        for layer in layers:
            live = {s for s, _ in paths}
            cost += sum(layer[s][0] for s in live)
            paths = [(y, word + ("A" if layer[s][0] else "T"))
                     for s, word in paths for y in layer[s][1]]
            w = max(w, len({s for s, _ in paths}))
        words = {word for _, word in paths}
        d = max(word.count("A") for word in words)
        b = max(("T"+word).count("TA") for word in words)
        assert cost <= d*(comb(w+b, b)-1)
        # The first test starts at a common time because table gates
        # are unary. The second block can vary in both start and length.
        assert len({word.find("A") for word in words}) == 1
        second = set()
        for word in words:
            begin = [t for t, ch in enumerate(word)
                     if ch == "A" and (t == 0 or word[t-1] == "T")]
            if len(begin) > 1:
                t = begin[1]
                second.add((t, (word+"T").index("T", t)-t))
        variable += len({t for t, _ in second}) > 1
        varied_length += len({t for t, _ in second}) > 1 and len({l for _, l in second}) > 1
        # A global grid of d-step windows may split a single A block.
        if d and any(sum("A" in word[t:t+d] for t in range(0, 4, d)) > b
                     for word in words):
            crossed += 1
        totals += 1
    assert variable and varied_length and crossed
    print(f"graph descriptions={totals}, variable second starts={variable}, both={varied_length}, grid failures={crossed}")


def arithmetic():
    for w, b in product(range(1, 80), repeat=2):
        assert w + sum(comb(v+b-1, b-1)-1 for v in range(1, w+1)) == comb(w+b, b)-1
    for n in range(2, 4097):
        k = interval_cap(n)
        assert n**(k-1) < 1 << n <= n**k
        assert (1 << ((n+k-1)//k)) <= 2*n
    print("Pascal recurrence through 79 and exact cap and radix through 4096 passed")


if __name__ == "__main__":
    arithmetic()
    graphs()
    finite_scans()
