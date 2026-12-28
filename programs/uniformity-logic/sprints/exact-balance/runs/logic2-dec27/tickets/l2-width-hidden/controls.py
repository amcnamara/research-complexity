"""Exact sparse probes of the hidden-slot maps and a finite head-trace check."""

from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def phases(g, period, length, half_time):
    # The formula in examples.md also works at period one.
    for den in range(11, 20):
        delta = Fraction(1, den * (g + 1))
        mid = Fraction(3, 2) + (Fraction(1 - period % 2, 2) + delta) / period
        alpha = {0: mid}
        for i in range(half_time + 2):
            a, b = alpha[i], alpha[-i]
            alpha[i+1] = 2*a if a < 3 else a/3
            alpha[-i-1] = b/2 if b >= 2 else b*3
        margin = Fraction(period, length)
        if min(alpha.values()) >= 1 + margin and max(alpha.values()) <= 6*(1-margin):
            return alpha
    raise AssertionError("no sampled phase")


def amplitudes(g, period, half_time, alpha):
    unit = 32 * period
    a = [0] * g
    values, sample = {}, {-1, 0, 1}
    for t in range(-half_time - 1, half_time + 2):
        values[t] = tuple(a)
        if -half_time <= t < half_time:
            i = (t % half_time) // (96 * period)
            twice = alpha[t+1] == 2*alpha[t]
            assert twice or 3*alpha[t+1] == alpha[t]
            change = int(t < 0 and twice and a[i] < unit)
            change -= int(t >= 0 and not twice and a[i] > 0)
            if change:
                a[i] += change
                if a[i] in (0, 1, unit//2, unit-1, unit):
                    sample.update((t, t+1))
    assert values[0] == (unit,) * g and not any(a)
    return values, sorted(sample)


def marker(g, period):
    length = 10**7 * period**3 * (g+1)**2
    half_time = 96 * period * g
    alpha = phases(g, period, length, half_time)
    amplitude, samples = amplitudes(g, period, half_time, alpha)
    start, mid = 4*length, (4+g)*length
    end = start + (2*g+1)*length
    # Keep one offset of the repeated slot.
    base = mid + 3*period*(g+1) + period//2
    target = next(x for x in range(base, base+42*(g+1)*period, 2*period)
                  if Fraction(1, 4) <= (alpha[0]*x) % 1 <= Fraction(3, 8))
    names = {target - i*period for i in range(g+1)}
    for block in range(2*g+2):
        names.update(start + block*length + i for i in
                     (-period-1, -period, -1, 0, 1, period))
    observations = defaultdict(dict)
    targets = [set(), set()]
    digits = [set(), set()]
    seen_carries = set()
    words = list(product((0, 1), repeat=g))
    for bits in words:
        parity = sum(bits) % 2
        cache = {}

        def row(t):
            if t not in cache:
                # The G boundaries are in units of 1/32. The packet list
                # boundaries J are integers and jump at the full amplitude.
                active = tuple(b*a for b, a in zip(bits, amplitude[t]))
                moved = tuple(int(a == 32*period) * period for a in active)
                physical = [32*start]
                packets = [start]
                for i in range(2*g+1):
                    sign = int(i < g) - int(i > g)
                    j = i if i < g else max(0, i-g-1)
                    physical.append(physical[-1] + 32*length + sign*active[j])
                    packets.append(packets[-1] + length + sign*moved[j])
                assert physical[-1] == 32*end and packets[-1] == end
                cache[t] = physical, packets, moved
            return cache[t]

        def column(y, t):
            if not start <= y < end:
                return y
            _, packets, moved = row(t)
            i, off = divmod(y-start, length)
            if i > g and off >= length - moved[i-g-1]:
                return packets[i-g-1] + off + period
            return packets[i] + off

        def original(x, t):
            if not start <= x < end:
                return x
            _, packets, _ = row(t)
            i = bisect_right(packets, x) - 1
            off = x - packets[i]
            if off >= length:
                assert i < g
                i, off = i+g+1, off-period
            return start + i*length + off

        def height(x, t):
            # Evaluate floor(alpha_t F_t(x)) by integer interpolation.
            bounds, _, _ = row(t)
            n, d = alpha[t].as_integer_ratio()
            if not start <= x < end:
                return x*n//d
            i = bisect_right(bounds, 32*x) - 1
            width = bounds[i+1]-bounds[i]
            u = start + i*length
            return (n * (width*u + length*(32*x-bounds[i]))) // (d*width)

        for t in samples:
            p, q = (2, 1) if alpha[t+1] == 2*alpha[t] else (1, 3)
            for y in names:
                x = column(y, t)
                assert (x-y) % period == 0 and original(x, t) == y
                neighbours = []
                for dx, dt in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    neighbour = original(x+dx, t+dt)
                    assert column(neighbour, t+dt) == x+dx
                    neighbours.append(neighbour)
                a, b = height(x, t), height(x+1, t)
                c, d = height(x, t+1), height(x+1, t+1)
                left, right = p*a-q*c, p*b-q*d
                assert 1 <= b-a <= 6 and 1 <= d-c <= 6
                assert -1 <= left <= 2 and -1 <= right <= 2
                assert right-left == p*(b-a)-q*(d-c)
                seen_carries.update((left, right))
                obs = (b-a, left, right, *neighbours)
                observations[t, y][bits] = obs
                if t == 0 and x == target:
                    assert y == target - sum(bits)*period
                    targets[parity].add(y)
                    digits[parity].add(b-a)
    assert targets[0].isdisjoint(targets[1])
    assert digits == [{1}, {2}]
    by_deps = Counter()
    for (t, y), observed in observations.items():
        # Compute exact dependency on this finite cube, with no sampling of bits.
        used = {i for i in range(g) for z in words if z[i] == 0 and
                observed[z] != observed[z[:i] + (1,) + z[i+1:]]}
        by_deps[len(used)] += 1
        if len(used) < g:
            a, b = (Counter(observed[z] for z in words if sum(z) % 2 == parity)
                    for parity in (0, 1))
            assert a == b
        if t == 0 and y == target:
            assert not used
    # At the central time, even g-1 outside switch readings together with
    # this fixed observation do not reveal parity. One bit changes mean rank.
    for i in range(g):
        def exposed(z):
            return observations[0, target][z], z[:i] + z[i+1:]

        assert (Counter(exposed(z) for z in words if sum(z) % 2) ==
                Counter(exposed(z) for z in words if sum(z) % 2 == 0))
        mean = [Fraction(sum(target + period*sum(z) for z in words if z[i] == u),
                         2**(g-1)) for u in (0, 1)]
        assert mean[1]-mean[0] == period
    print("switches, period, sample times, probes, dependency histogram, carries",
          g, period, len(samples), len(words)*len(observations),
          sorted(by_deps.items()), sorted(seen_carries))



def doubling_trace(r):
    # Tuples give the input, A and B positions before the step.
    pos = [0, 0, 0]
    trace = []

    def tick(moves, index=None):
        trace.append((tuple(pos), index))
        for tape, move in moves.items():
            assert -1 <= move <= 1
            pos[tape] += move
            assert pos[tape] >= 0

    old, new = 1, 2
    tick({0: 1, old: 1})
    tick({old: -1})  # first mark
    for stage in range(r):
        count = 2**stage
        assert pos == [stage+1, 0, 0]
        tick({old: 1, new: 1})
        for i in range(count):
            assert pos[old] == i+1 and pos[new] == 2*i+1
            tick({new: 1}, i)
            tick({old: 1, new: 1}, i)
        assert pos[old] == count+1 and pos[new] == 2*count+1
        tick({old: -1, new: -1})
        for i in reversed(range(count)):
            assert pos[old] == i+1 and pos[new] == 2*i+2
            tick({new: -1}, i)
            tick({old: -1, new: -1}, i)
        tick({0: 1})
        old, new = new, old
    while pos[0]:
        tick({0: -1})
    tick({old: 1})
    for i in range(2**r):
        tick({}, i)
        tick({old: 1}, i)
    tick({})
    # Cut at the stationary last step. Completing by stays just adds a path.
    edges = set()
    last = {}
    delta = Counter()
    scale = 2**r
    intervals = []
    for t, (heads, i) in enumerate(trace):
        if t:
            edges.add((t-1, t))
        for tape, position in enumerate(heads):
            key = tape, position
            if key in last:
                edges.add((last[key], t))
            last[key] = t
        if i is None or i == 0 or not (i & (i-1)) or not (i & (i+1)):
            lo, hi = 0, 3*scale
        else:
            unit = scale >> (i.bit_length()-1)
            lo, hi = (i-1)*unit, (i+1)*unit
        intervals.append((lo, hi))
        delta[lo] += 1
        delta[hi+1] -= 1
    for a, b in edges:
        i, j = trace[a][1], trace[b][1]
        if i is not None and j is not None:
            assert abs(i-j) <= 1 or i//2 == j or j//2 == i
        x, y = intervals[a], intervals[b]
        assert max(x[0], y[0]) <= min(x[1], y[1])
    current = largest = 0
    for place in sorted(delta):
        current += delta[place]
        largest = max(largest, current)
    assert current == 0 and largest <= 30*(r+1)**2
    return len(trace), len(edges), largest


if __name__ == "__main__":
    for parameters in ((4, 1), (3, 8), (3, 9)):
        marker(*parameters)
    counts = [doubling_trace(r) for r in range(1, 15)]
    print("doubling traces, ticks, distinct edges by trace, largest bag",
          len(counts), sum(row[0] for row in counts),
          sum(row[1] for row in counts), max(row[2] for row in counts))
