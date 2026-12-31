"""Finite exact identity checks for the two small grid instances in grid.md."""
from fractions import Fraction as Q
from itertools import combinations, product


def check(bits):
    assert bits in (1, 2)
    n = 4 * bits
    m = n + 1
    N = 2 ** bits
    coords = [(i,) for i in range(m)] + list(combinations(range(m), 2))
    core = [c for c in coords if m - 1 not in c]
    weights = [sign * 2 ** j for sign in (1, -1, -1, 1) for j in range(bits)]
    base = {(i,): -N * (int(i < 2 * bits) + weights[i] ** 2)
            - (2 ** (i % bits) if i >= 2 * bits else 0) for i in range(n)}
    base.update({(i, j): -2 * N * weights[i] * weights[j]
                 for i, j in combinations(range(n), 2)})
    R = 8 * N ** 3
    C = (len(coords) + 2) * R
    # Each term is the list of nonzero score coordinates of one fixed word.
    table = [[c for c in coords if all(word[t] for t in c)]
             for word in product((0, 1), repeat=m)]

    def grid(i, j, extra):
        w = {c: base.get(c, extra) for c in coords}
        for l in range(2 * bits):
            w[l,] += 2 * N * (((i, j)[l // bits] >> (l % bits)) & 1)
        return w

    def difference(w):
        return sum(weights[l] * w[l,] for l in range(2 * bits)) / Q(2 * N)

    def trace(w, drift=0):
        dinput = difference(w) + drift
        trace_values = list(w.values()) + [dinput]

        def mx(a, b):
            trace_values.append(max(a, b))
            return trace_values[-1]

        def mn(a, b):
            return -mx(-a, -b)

        def absolute(x):
            return mx(x, -x)

        def cap(x, r):
            return mn(r, mx(-r, x))

        t = mx(0, w[0, bits] / Q(2 * N))
        row = [(w[l,] - base[l,] * t) / Q(2 * N) for l in range(2 * bits)]
        rounded = [mn(t, mx(0, 2 * x - t / Q(2))) for x in row]
        delta = {c: w[c] - t * base[c] for c in core}
        for l in range(2 * bits):
            delta[l,] -= 2 * N * rounded[l]
        d = dinput - sum(weights[l] * rounded[l] for l in range(2 * bits))
        D = sum(absolute(delta[c]) for c in core) + absolute(d)
        D += sum(mn(absolute(x), absolute(x - t)) for x in row)
        D += mx(0, w[n,] + t)
        D += sum(mx(0, w[l, n]) for l in range(n))
        g = mx(0, t - 8 * D)
        marks = [mn(D, x) for x in rounded]
        z = sum(weights[l] * marks[l] for l in range(2 * bits))
        signs = []
        for value in (z, -z):
            rem = mx(value, 0)
            signs.append(mn(D, rem))
            reg = []
            for l in reversed(range(bits)):
                mark = mn(D, mx(0, rem - (2 ** l - 1) * D))
                reg.append(mark)
                rem -= 2 ** l * mark
            marks.extend(reversed(reg))
        local = N * sum(rounded)
        for c in core:
            marker = marks[c[0]] if len(c) == 1 else mn(marks[c[0]], marks[c[1]])
            local += cap(delta[c], marker)
        local += cap(d, signs[0]) - cap(d, signs[1]) + cap(absolute(d), D - sum(signs))
        clipped = {c: mx(0, w[c] - R * g) - mx(0, -w[c] - R * g) for c in coords}
        # A literal comparison tree on the finite test table plays the
        # role of the arbitrary inner circuit. Include every internal gate.
        value = 0
        for term in table[1:]:
            value = mx(value, sum(clipped[c] for c in term))
        value += absolute(mx(0, dinput - R * g) - mx(0, -dinput - R * g))
        F = mx(value - C * g, mn(local, value + C * g))
        target = max(sum(w[c] for c in term) for term in table)
        assert F - abs(dinput) == target
        if g > 0:
            assert local == F
        return trace_values, target, g

    size = 0
    for extra in (-2, -10 * R):
        traces = {}
        for i, j in product(range(N), repeat=2):
            t, h, g = trace(grid(i, j, extra))
            assert h == N * (i.bit_count() + j.bit_count()) - abs(i - j)
            assert g == 1
            traces[i, j] = t
            size = len(t)
        for (i, j), values in traces.items():
            assert all(x + y == a + b for x, y, a, b in
                       zip(values, traces[0, 0], traces[i, 0], traces[0, j]))
    # Exercise all three distance regimes, including ties at the cutoff.
    count = 0
    for i, j in product(range(N), repeat=2):
        for offset in (Q(-1, 16), Q(1, 8), Q(1, 16), Q(3, 2)):
            w = grid(i, j, -2)
            w[2 * bits,] += offset
            _, _, g = trace(w)
            assert g == max(0, 1 - 8 * abs(offset))
            _, _, g = trace(grid(i, j, -2), offset)
            assert g == max(0, 1 - 8 * abs(offset))
            count += 2
    print(f"{N} by {N}, {size} raw and comparison values, two grids, {count} perturbations")


if __name__ == "__main__":
    check(1)
    check(2)
