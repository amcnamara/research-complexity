"""Check the one-edge comparison at the rotating-block interface.
The tiny periods test the transport rules independently of circuit depth."""
from itertools import product
from math import gcd


def rotate(row, n):
    p = n % len(row)
    return row[-p:] + row[:-p]


def parts(k, T, pulses):
    """Unique list of routing states for each semantic node."""
    assert gcd(k, T) == 1
    start = {('start', 0): [(0, 0)], ('up', 0): [(0, 0)], ('down', 0): [(0, 0)]}
    for d in range(1, k+1):
        for phase in ('up', 'down'):
            if phase == 'up':
                a = (T-(d-1)) % k  # entered after handling d-1
                target = (-d) % k  # prepare d
                if d == k:
                    # exit the last idle move into down(k) with k-1 at zero
                    target = (1-k-T) % k
            else:
                target = (1-d) % k
                a = (T-d) % k if d < k else target
            span = []
            need = pulses if d == k and phase == 'up' else 0
            while True:
                use = min(need, T//4)
                need -= use
                span.append((a, use))
                if a == target and not need:
                    break
                a = (a+T) % k
            start[phase, d] = span
    return start


def program(k, g, r, T, pulses):
    last = (1 << g)-1
    seq = parts(k, T, pulses)
    states = {}
    for (mode, d), route in seq.items():
        for l in range(1 if mode == 'start' else 1 << r):
            for i, (a, n) in enumerate(route):
                live = rotate((1,)*d + (0,)*(k-d), a)
                # q is component zero. With positive rotation, at time j
                # the colour seen is component -j of the centre word.
                u = T//2
                marks = (0, 1, 1, 0)*n + (0,)*(T-4*n)
                pattern = tuple(marks[(-j+u) % T] for j in range(T))
                states[mode, d, l, i] = live, pattern

    def step(w, a):
        mode, d, l, i = w
        if i+1 < len(seq[mode, d]):
            return (mode, d, l, i+1), a
        if mode == 'start':
            return ('up', 0, 0, 0), 0
        if mode == 'up':
            if d == k:
                return ('down', k, l, 0), a
            assert a == 0
            return ('up', d+1, l, 0), 0
        if d == 0:
            if l+1 == (1 << r):
                return None
            return ('up', 0, l+1, 0), 0
        if a == last:
            return ('down', d-1, l, 0), 0
        return ('up', d, l, 0), a+1

    def undo(w, a):
        mode, d, l, i = w
        if i:
            return (mode, d, l, i-1), a
        def tail(s, h, c):
            return (s, h, c, len(seq[s, h])-1)
        if mode == 'start':
            return None
        if mode == 'up':
            if d == 0:
                prior = ('start', 0, 0, 0) if l == 0 else tail('down', 0, l-1)
                return prior, 0
            if a == 0:
                return tail('up', d-1, l), 0
            return tail('down', d, l), a-1
        if d == k:
            return tail('up', k, l), a
        return tail('down', d+1, l), last

    return states, step, undo


def check(k, g, r, T, pulses):
    states, step, undo = program(k, g, r, T, pulses)
    u = T//2
    routes = set()
    for w, (occ, _) in states.items():
        for data in product(*(range(1 << g) if bit else range(1) for bit in occ)):
            routes.add((w, data))
    population = len(routes)
    w = ('start', 0, 0, 0)
    data = (0,)*k
    assert undo(w, 0) is None
    colours = [0]
    tested = set()
    while True:
        routes.remove((w, data))
        move = step(w, data[0])
        if move is None:
            assert not routes and not any(data)
            break
        v, a = move
        z = rotate((a,)+data[1:], T)
        assert undo(v, z[T % k]) == (w, data[0])
        assert data[T % k] == z[(2*T) % k] and z[0] == data[-T % k]
        live, prior = states[w]
        nxt, after = states[v]
        # Replay each physical transition once per controller edge and port
        # value. Other chunks are checked as independent scalar wires below.
        key = (w, data[0])
        if key not in tested:
            tested.add(key)
            x, m, p = data, live, prior
            for j in range(T):
                mid = j == u
                dest = rotate(z, j+1-T) if j >= u else rotate(data, j+1)
                on = rotate(nxt, j+1-T) if j >= u else rotate(live, j+1)
                phases = rotate(after, j+1-T) if j >= u else rotate(prior, j+1)
                # the sender has two exposed ports throughout its full half
                shift = j if j <= u else j-T
                anchor = data if j <= u else z
                assert (x[shift % k], x[(T+shift) % k]) == (anchor[0], anchor[T % k])
                if j <= u:
                    assert x[(j-T) % k] == z[0]
                if j >= u:
                    assert dest[(T+j+1) % k] == data[T % k]
                for i in range(k):
                    h = (i+1) % k
                    if i == u % k:
                        dm = (live[0] ^ nxt[T % k]) if mid else 0
                        dx = (data[0] ^ a) if mid else 0
                        assert m[i] ^ dm == on[h] and x[i] ^ dx == dest[h]
                    else:
                        assert m[i] == on[h]
                        assert x[i]*m[i] == dest[h] and dest[h]*on[h] == x[i]
                for i in range(T):
                    h = (i+1) % T
                    change = (prior[(i-u) % T] ^ after[(i-u) % T]) if mid else 0
                    assert p[i] ^ change == phases[h]
                x, m, p = dest, on, phases
            assert (x, m, p) == (z, nxt, after)
        for j in range(1, T+1):
            colours.append((prior if j <= u else after)[-j % T])
        w, data = v, z
    assert (w[0], w[1], w[2]) == ('down', 0, (1 << r)-1)
    flips = [i for i, (a, b) in enumerate(zip(colours, colours[1:])) if a != b]
    assert colours[0] == colours[-1] == 0
    assert len(flips) == 2*pulses*(1 << (k*g+r))
    assert all(b-a >= 2 for a, b in zip(flips, flips[1:]))
    print((k, g, r, T, pulses), population, len(tested), len(flips)//2)


def scalar():
    # The two copies of a masked wire and both declarations must agree.
    for a, b, x, y in product((0, 1), repeat=4):
        assert ((a & x) == y and (b & y) == x) == (
            x == y and (not x or (a and b)))
        for active in (0, 1):
            bad = (active and a and not x) or (active and not a and x)
            assert bool(bad) == bool(active and a != x)
    print("masked wires", 16)


if __name__ == '__main__':
    scalar()
    for args in [(4, 1, 0, 9), (4, 2, 2, 11), (8, 1, 1, 13)]:
        for amount in (8, 6):
            check(*args, amount)
