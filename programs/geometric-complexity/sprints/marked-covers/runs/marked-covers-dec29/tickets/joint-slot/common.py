"""One folded word with rows of varying support and freely chosen prefix pairs."""
from dataclasses import dataclass
from itertools import chain

from caps import bits, colors, core, extend, orders
from torus import comm, frame, inv, mul, pairs, perm, power, propagate, reverse
from blocks import as_commutator, conjugator, cross, lift, port, split, star_data, stock
from shared import reader


@dataclass(frozen=True)
class Row:
    r: int
    j: int
    offset: int

    @property
    def d(self):
        return core(self.r)

    def entries(self):
        x, _, z = colors(self.r)
        h = mul(x, z)
        p = power(h, self.j)
        return x, z, h, frame(x, p), frame(z, p)


class Family:
    def __init__(self, K, budget=None, subset=None):
        assert K >= 6
        self.K = K
        self.b = bits(K) if budget is None else budget
        choices = [(r, j) for r in orders(K) for j in range(1, r)]
        if subset is not None:
            assert set(subset) <= set(choices)
            choices = subset
        self.rows = {}
        size = 0
        for r, j in choices:
            self.rows[r, j] = Row(r, j, 4*size)
            size += core(r)-2
        self.a = 7+4*size          # prefix choices
        self.seam = self.a+2*self.b
        self.fresh = self.seam+2
        self.common = self.fresh+4*size
        self.out = self.common+4    # second-projection copies of choices
        self.n = self.out+2*self.b-1
        assert self.n == 12+8*size+4*self.b <= 21*K**3

    def initial(self, key, mask, k):
        """Slot input. All unassigned pairs use the constant of their region."""
        row = self.rows[key]
        assert 0 <= mask < 1 << self.b and row.d <= k <= self.K
        x, y, z = colors(row.r)
        top = pairs(inv(x), z, inv(x)) + pairs(*([x]*((self.a-7)//2)))
        first = 6+row.offset
        for i, (a, b, _, _) in enumerate(star_data(x)):
            pos = first+4*i
            top[pos:pos+4] = pairs(a, b)
        top += pairs(*(y if (mask >> i) & 1 else x for i in range(self.b)))
        top += pairs(*([inv(x)]*((self.n-self.seam+1)//2)))
        return [extend(g, k) for g in top]

    def expected(self, key, mask, k):
        v = self.initial(key, mask, k)
        return v[:self.seam-1] + pairs(*([v[1]]*((self.n-self.seam+1)//2)))

    def steps(self):
        """Emit (selected pair, signed control, width), or a single crossing."""
        def act(pos, g, read):
            for t in split(g):
                for s in read(t):
                    yield pos, s, 1

        def raw(w):
            for s in w:
                yield 0, s, 0

        def controls(row):
            return lambda t: stock(t, self.fresh-7+row.offset)

        rows = self.rows.values()
        for row in rows:
            x, _, _, xp, _ = row.entries()
            read = reader(x, xp, row.offset)
            for i, (_, _, f, g) in enumerate(star_data(inv(x))):
                pos = self.fresh+row.offset+4*i
                yield from act(pos, f, read)
                yield from act(pos+2, g, read)

        move = cross(3, 2, 2)
        yield from raw(move)
        for row in rows:
            _, _, h, _, _ = row.entries()
            yield from act(3, power(h, row.j), controls(row))
        for row in rows:
            x, z, h, xp, zp = row.entries()
            read = controls(row)
            yield from act(3, conjugator(inv(xp), zp), read)
            yield from raw([-2]*(2*row.j))
            offset = self.fresh-7+row.offset
            nest = [v for i in range(3, row.d+1) for p in [port(i)+offset]
                    for v in (p+2, p+1, p+2)]
            yield from raw(nest)
            for t in split(power(h, -row.j)):
                for s in as_commutator(row.d, t):
                    yield 4, (port(s)+offset)*(1 if s > 0 else -1), 2
            yield from raw(reverse(nest))
            yield from act(3, conjugator(z, inv(x)), read)
        yield from raw(reverse(move))

        # One pair of starts reads the same star in all second projections.
        for row in rows:
            x = colors(row.r)[0]
            _, _, f, g = next(star_data(inv(x)))
            yield from act(self.common, f, controls(row))
            yield from act(self.common+2, g, controls(row))
        star = [self.common, -(self.common+2)]
        for i in range(self.b):
            a, out = self.a+2*i, self.out+2*i
            for s in comm([1, a], star):
                yield out, s, 1
            for s in comm([2, out], star):
                yield a, s, 1

        for row in rows:
            x, z, _, _, _ = row.entries()
            read = controls(row)
            for pos, entry in [(1, inv(x)), (3, z), (5, inv(x))]:
                yield from act(pos, conjugator(entry, x), read)
            for i, (_, _, f, g) in enumerate(star_data(x)):
                pos = 7+row.offset+4*i
                yield from act(pos, inv(f), read)
                yield from act(pos+2, inv(g), read)
        yield from raw(range(self.seam, self.n))

    def braid(self):
        word = []
        raw = 0
        for pos, s, width in self.steps():
            letters = lift(pos, s, width) if pos else [s]
            assert len(letters) <= 4*self.n
            raw += len(letters)
            for v in letters:
                if word and word[-1] == -v:
                    word.pop()
                else:
                    word.append(v)
        assert raw <= 410000*self.K**6
        print("K, rows, bits, ports, raw, reduced:", self.K, len(self.rows), self.b,
              self.n, raw, len(word), flush=True)
        return word


def sample():
    small = Family(6, budget=2, subset=[(3, 1), (4, 2)])
    w = small.braid()
    for key in small.rows:
        images = set()
        for mask in range(4):
            v = small.initial(key, mask, 6)
            first = propagate(v, w)
            assert first == small.expected(key, mask, 6)
            shifted = propagate(v, chain([2]*(2*key[1]), w, range(1, small.n)))
            assert all(a == inv(b) for a, b in zip(shifted[::2], shifted[1::2]))
            images.add(tuple(first))
        assert len(images) == 4
        print("distinct paired tables with shifted closures:", key, len(images))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    sample()
