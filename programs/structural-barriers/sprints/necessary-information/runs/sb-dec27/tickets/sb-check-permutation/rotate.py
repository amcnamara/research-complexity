"""Independent fixed order and finite checks. Run with python3 -B."""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def parameters(n, budget):
    """The construction is used for n >= 8. The others use direct storage."""
    ell = n.bit_length() - 2
    r = min(int(budget), 1 << ell).bit_length() - 1
    return ell, r


class Reader:
    """The integer state holds a variable-length name or a block, and two parities."""

    def __init__(self, n, ell, r):
        self.n, self.r, self.ell = n, r, ell
        m = self.m = n - ell - r
        self.turns, self.b, self.u = 1 << r, 1 << ell, 1 << m
        assert 0 <= r and 0 <= ell and self.turns <= m and self.b <= m
        self.limit = 16 * self.u
        self.start = 4  # marker 1, two zero parity bits
        self.order = tuple(self.permutation())
        counts = Counter((src, p) for src, p, *_ in self.order)
        assert len(counts) == 2 * n + (1 << n) == len(self.order)
        for src in ("x", "i", "V"):
            assert all(counts[src, p] == 1 for p in range(1 << n if src == "V" else n))
        assert self.turns == sum(
            w[0] == "V" and self.order[t - 1][0] != "V" for t, w in enumerate(self.order)
        )

    def permutation(self):
        for p in range(self.n):
            yield "x", p, 0, 0
        for j in range(self.turns):
            for y in range(self.u):
                # Match the name made by appending the dropped prefix, MSB first.
                rotated = ((y << j) % self.u) | (y >> (self.m - j))
                base = (j * self.u + y) * self.b
                for k in range(self.b):
                    yield "V", base + k, self.u + rotated, k
            if j + 1 < self.turns:
                yield "i", self.r + j, 0, 0
        for p in range(self.n):
            if not self.r <= p < self.r + self.turns - 1:
                yield "i", p, 0, 0

    def step(self, state, wire, bit, coins):
        """Only this return value crosses the layer boundary."""
        z, parity = divmod(state, 4)
        src, p, name, k = wire
        u = self.u
        if src != "V" and bit:
            parity ^= coins[p]
        if src == "x":
            if p < self.r:  # selector
                z = 2 * z + bit
                if p + 1 == self.r:
                    turn = z - self.turns
                    z = 2 * u + turn if turn else 1
            elif p < self.r + self.m:
                if z >= 2 * u:  # skip until the selected prefix has passed
                    if p - self.r + 1 == z - 2 * u:
                        z = 1
                else:
                    z = 2 * z + bit
        elif src == "V":
            if k == 0 and z == name:
                z = 2 * u  # discard the name on this transition
            if 2 * u <= z < 3 * u:
                z |= bit << k
                if k + 1 == self.b:
                    z += u
        elif self.r <= p < self.r + self.turns - 1:
            if z < 2 * u:
                assert z < u
                z = 2 * z + bit
        elif p >= self.n - self.ell:
            assert z >= 3 * u
            half = 1 << (self.n - 1 - p)
            z = 3 * u + (((z - 3 * u) >> (bit * half)) % (1 << half))
        result = 4 * z + parity
        assert 0 < result < self.limit
        return result

    def output(self, final):
        z, parity = divmod(final, 4)
        value = z - 3 * self.u
        assert value in (0, 1)
        return int(parity == 0 and value == 1)

    def bit(self, src, p, x, i):
        return ((x if src == "x" else i) >> (self.n - p - 1)) & 1

    def run(self, x, i, table, coins):
        state = self.start
        for w in self.order:
            src, p = w[:2]
            bit = (table >> p) & 1 if src == "V" else self.bit(src, p, x, i)
            state = self.step(state, w, bit, coins)
        return self.output(state)

def check_table_family(reader, x, i, coins):
    """Branch on every possible table bit and merge equal (state, target) pairs."""
    frontier = {(reader.start, None)}
    for w in reader.order:
        src, p = w[:2]
        bits = (0, 1) if src == "V" else (reader.bit(src, p, x, i),)
        frontier = {
            (reader.step(s, w, b, coins), b if src == "V" and p == i else target)
            for s, target in frontier for b in bits
        }
    if x == i:
        assert {v for _, v in frontier} == {0, 1}
        assert all(reader.output(s) == v for s, v in frontier)
    return any(reader.output(s) for s, _ in frontier)


def small():
    """Worst error over the whole domain, using one order per layout."""
    total = 0
    for n, ell, r in ((1, 0, 0), (2, 0, 0), (3, 0, 1), (3, 1, 0)):
        reader = Reader(n, ell, r)
        seeds = tuple(product(range(4), repeat=n))
        for x, i in product(range(1 << n), repeat=2):
            possible = sum(check_table_family(reader, x, i, seed) for seed in seeds)
            total += len(seeds) * (1 << (1 << n))
            # On a mismatch this allows a different worst table for each seed.
            if x != i:
                assert 4 * possible == len(seeds)
    print("Tiny inputs and seeds covered:", total, "worst error at most 1/4")


def layers(reader, seed):
    """Every reachable state at each boundary, including unequal inputs."""
    reachable = {reader.start}
    peak = 1
    for w in reader.order:
        reachable = {reader.step(s, w, b, seed) for s in reachable for b in (0, 1)}
        peak = max(peak, len(reachable))
    assert {reader.output(s) for s in reachable} == {0, 1}
    assert peak <= reader.limit
    return peak


def full_layouts():
    rng = Random(821)
    total = 0
    for n in (8, 9):
        h = 1 << n
        layouts = {parameters(n, k) for k in range(1, 2 * n + 2)}
        for ell, r in sorted(layouts):
            reader = Reader(n, ell, r)
            seed = tuple(rng.randrange(4) for _ in range(n))
            peak = layers(reader, seed)
            for x in range(h):
                assert check_table_family(reader, x, x, seed)
                total += 1
            print(f"n={n}, J={1 << r}, all tables on diagonal, peak {peak}/{reader.limit}")
    print(total, "diagonal addresses across layouts")

    # A large layout tests the last restoration, the first and last block
    # of every run, either offset endpoint, and a mismatch before selection.
    n = 16
    reader = Reader(n, *parameters(n, 2 * n + 1))
    seed = tuple(rng.randrange(4) for _ in range(n))
    all_ones = (1 << (1 << n)) - 1
    checked = 0
    for turn, name, offset in product(range(reader.turns), (0, reader.u - 1), (0, reader.b - 1)):
        x = (turn * reader.u + name) * reader.b + offset
        assert reader.run(x, x, 1 << x, seed) == 1
        assert reader.run(x, x, all_ones ^ (1 << x), seed) == 0
        bit = reader.r
        assert reader.run(x, x ^ (1 << (n - 1 - bit)), all_ones, seed) == (seed[bit] == 0)
        checked += 3
    print(checked, "first and last block checks at n=16")


def budgets():
    tested = 0
    for n in range(1, 513):
        for k in range(1, 2 * n + 2):
            # Check each integer budget and its half-integer neighbor.
            for budget in (k, min(Fraction(2 * k + 1, 2), 2 * n + 1)):
                if n < 8:
                    width = 1 << (n + 1)
                else:
                    ell, r = parameters(n, budget)
                    m = n - ell - r
                    assert (1 << r) <= budget and (1 << r) <= m and (1 << ell) <= m
                    width = 1 << (m + 4)
                assert width * n * budget < 1 << (n + 9)
                tested += 1
    print(tested, "budget checks through n=512")


def correlated_seeds():
    """No seed with both small J and adequate diagonal accuracy is needed."""
    n = 3
    h = 1 << n
    # Two one-run orders give constant opposite answers. The last order
    # retains the whole input, alternates the first six table cells with
    # the six address bits, then reads the last two table cells together.
    simple = list(range(h + 2 * n))
    many = [z for a in range(2 * n) for z in (a, h + a)] + [6, 7]
    runs = []
    for wires in (simple, simple, many):
        assert sorted(wires) == simple
        runs.append(sum(w < h and (j == 0 or wires[j - 1] >= h) for j, w in enumerate(wires)))
    assert runs == [1, 1, 7] and sum(runs) == 9
    scores = [0] * 3
    for raw in product((0, 1), repeat=h + 2 * n):
        x = raw[h:h+n]
        i = raw[h+n:]
        target = int(x == i and raw[int("".join(map(str, i)), 2)])
        saved = [raw[w] for w in many]
        v = [saved[many.index(j)] for j in simple]
        result = int(v[h:h+n] == v[h+n:] and v[int("".join(map(str, v[h+n:])), 2)])
        outputs = (0, 1, result)
        assert sum(bit == target for bit in outputs) == 2
        if x == i:
            for j, bit in enumerate(outputs):
                scores[j] += bit == target
    assert scores == [1024, 1024, 2048]
    print("Equal mixture, E J = 3, diagonal successes:", scores, "out of 2048 each")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run the checks.")
    small()
    correlated_seeds()
    budgets()
    full_layouts()
