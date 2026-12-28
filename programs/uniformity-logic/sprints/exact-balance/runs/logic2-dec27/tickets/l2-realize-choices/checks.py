"""Finite checks for the hand proof. Standard library only, no graph inference."""

from collections import Counter
from itertools import product
from math import comb


def ceiling_log2(t):
    return (t - 1).bit_length()


def closest(a, u):
    """u = floor(log_6(2^a)); the relative gap is minimized at u or u+1."""
    x = 1 << a
    y = 6**u
    assert y <= x < 6 * y
    for b, z in [(u, y), (u + 1, 6 * y)]:
        yield a, b, abs(x - z), max(x, z)


def gap(side, h):
    cap = 6 * h
    if cap + 2 >= side:
        return False
    y = 1
    u = 0
    for a in range(1, cap + 2):
        if y * 6 <= 1 << a:
            y *= 6
            u += 1
        if any(side * delta <= 20 * (cap + 1) * scale
               for _, _, delta, scale in closest(a, u)):
            return False
    return True


def brute(side, h):
    cap = 6 * h
    return cap + 2 < side and all(
        side * abs(2**a - 6**b) > 20 * (cap + 1) * max(2**a, 6**b)
        for a in range(1, cap + 2) for b in range(a + 1)
    )


def timing():
    checked = 0
    for j, d in product(range(1, 9), range(7, 11)):
        k = j + 2
        s = 2 * k + k**d
        for h in (1, 2*j + 4, k*k):
            assert gap(s, h) == brute(s, h)
            checked += 1
        for guess in range(1, 4*j + 1):
            z = guess + 2
            weight = 2 + sum(z**a * k**(d-1-a) for a in range(d))
            assert 2*z + z**d - s == (z - k) * weight
            assert weight > 0
            assert (2*z + z**d == s) == (guess == j)
    # Try an internal part of a long wait, using an unmeasured earlier label
    # only once, for the initial digit sum. No phase at a later row is seeded.
    j, d = 32, 7
    s = 2*(j+2) + (j+2)**d
    h = 2*j + 4 + (j+2)**2
    assert gap(s, h)
    for start in (s, (37*s)//11, 6*s - 1):
        w = start
        for t in range(h+1):
            # Compare w/start with 2^t/6^m. The integer m is determined
            # up to rounding by bringing the left ratio across the right.
            y, z = w, start << t
            while y > z:
                z *= 6
            while 6*y <= z:
                y *= 6
            assert any(abs(x - z) * s <= 3*t * max(x, z) for x in (y, 6*y))
            w = 2*w if w <= 3*s else (w + 1)//3
            assert s <= w <= 6*s
    # The same coarse multiplier can occur twice. Compare a close return
    # at a deliberately excessive horizon. This is a collision of the
    # arithmetic tolerance windows, with no inference about graph laws.
    s0 = 2*3 + 3**7
    a, b = 31, 12
    x, y = 2**a, 6**b
    assert s0 * abs(x - y) <= 3*a * max(x, y)
    assert not gap(s0, a)
    print("gap comparisons", checked, "rotations", 3*(h+1), "unsafe return", (s0,a,b))


def relay():
    ticks = 0
    for k, d in product(range(3, 9), range(1, 6)):
        direction = [1] * d
        pos = [0] * d
        for t in range(k**d):
            ticks += 1
            def aimed(i):
                return pos[i] if direction[i] == 1 else k - 1 - pos[i]
            assert t == sum(aimed(i) * k**i for i in range(d))
            incoming = 1
            for i in range(d):
                u = aimed(i)
                signal = int(incoming and u == k-1)
                if signal:
                    direction[i] *= -1
                elif incoming:
                    pos[i] += direction[i]
                assert aimed(i) - u + k*signal == incoming
                incoming = signal
            assert incoming == int(t+1 == k**d)
    # Overapproximate the ledger by allowing any length of return or test.
    # Check an absorbing guessing loop and a non-vacuous positive control.
    arcs = {"begin": {"first"}, "first": {"guess"},
            "guess": {"guess", "end"}, "end": {"return"},
            "return": {"return", "start"}, "start": {"test"},
            "test": {"test", "stop"}, "stop": set()}
    for allow_end in (True, False):
        reached = {"begin"}
        for _ in range(len(arcs)):
            reached |= set().union(*(arcs[state] for state in reached))
            if not allow_end:
                reached.discard("end")
        assert ("stop" in reached) == allow_end
    print("relay ticks", ticks, "setup without End", sorted(reached))


def counter():
    # A nondeterministically early delimiter, exact physical advance costs
    # and a finite register allowed to loop after a late delimiter.
    from collections import deque
    from math import inf
    overflows = exits = 0
    for j in range(1, 130):
        size = 1 << ceiling_log2(j+2)
        # Ready on a mark, in the increment, or ready on a delimiter.
        start = ("mark", 0)
        distance = {start: 0}
        todo = deque([start])
        edges = []
        while todo:
            src = todo.popleft()
            state, v = src
            if state == "mark":
                steps = [(("adding", v), 0)]
            elif state == "adding":
                steps = [((out, (v+1) % size), 1) for out in ("mark", "end")]
            else:
                steps = []
            for dest, cost in steps:
                edges.append((src, dest, cost))
                if distance[src]+cost < distance.get(dest, inf):
                    distance[dest] = distance[src]+cost
                    (todo.append if cost else todo.appendleft)(dest)
        assert all(distance[y] <= distance[x]+c for x, y, c in edges)
        assert distance["mark", j+1] == distance["end", j+1] == j+1
        assert distance["end", 0] == size
        overflows += 1
        safe = {x for x in distance if distance[x] <= j}
        for x, y, c in edges:
            if x in safe and y in safe:
                assert y[1]-x[1] == c
        early = [v for state, v in safe if state == "end"]
        assert len(early) == j and [v for v in early if v == j] == [j]
        exits += len(early)
    print("wrapped registers", overflows, "candidate exits before exact sum", exits)


def moments(w, v, m):
    starts = [i for i in range(len(w)) if w.startswith(v, i)]
    n = len(starts)
    return n, [(sum(comb(n-1-i, l) for i in range(n)),
                sum(x*comb(n-1-i, l) for i, x in enumerate(starts)))
               for l in range(m+1)]


def strings(n):
    for w in product("01", repeat=n):
        yield "".join(w)


def continuation(w, p):
    u = w[:p]
    freq = Counter(w[i+p] for i in range(len(w)-p) if w.startswith(u, i))
    return min(freq["0"], freq["1"])


def words():
    pushes = prefixes = 0
    for n in range(10):
        for w in strings(n):
            for p in range(1, 6):
                for v in strings(p+1):
                    k, tail = moments(w, v, 3)
                    for ch in "01":
                        long = ch+w
                        e = int(long.startswith(v))
                        N, full = moments(long, v, 3)
                        assert N == k + e
                        for l, (c, z) in enumerate(tail):
                            assert full[l] == (c + e*comb(k, l), z+c)
                        pushes += 1
    for n in range(2, 14):
        for w in strings(n):
            for p in range(1, n):
                u = w[:p]
                g = next(i for i in range(1, p+1) if u[i:] == u[:p-i])
                bad = [i for i in range(n-p) if w.startswith(u, i) and w[i+p] != u[p-g]]
                assert all(z-x > p for x, z in zip(bad, bad[2:]))
                assert continuation(w, p) <= len(bad)
                prefixes += 1
    # A long wait on a tally. An unbounded count of competing continuations
    # can instead arise when the same long runs terminate many times.
    for p in (1, 2, 5, 16, 40, 80):
        assert continuation("0"*10000+"1", p) == 1
        assert continuation(("0"*160+"1")*100, p) == 100
    print("push/pop word comparisons", pushes, "prefix comparisons", prefixes)


if __name__ == "__main__":
    timing()
    relay()
    counter()
    words()
