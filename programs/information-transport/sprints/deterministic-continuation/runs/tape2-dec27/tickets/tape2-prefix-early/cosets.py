"""Finite prescribed-image, sparse-support and prediction controls. Python 3."""
from functools import reduce
from operator import xor
from random import Random
from route import system


class Field:
    def __init__(self, modulus):
        self.f = modulus.bit_length()-1
        self.size = 1 << self.f
        self.modulus = modulus
        self.mul = [[self.multiply(a, b) for b in range(self.size)]
                    for a in range(self.size)]
        for row in self.mul[1:]:
            assert set(row) == set(range(self.size))

    def multiply(self, a, b):
        ans = 0
        while b:
            if b & 1:
                ans ^= a
            b >>= 1
            a <<= 1
            if a >= self.size:
                a ^= self.modulus
        return ans

    def evaluate(self, coefficients, x):
        y = 0
        for c in coefficients[::-1]:
            y = self.mul[x][y] ^ c
        return y

    def at(self, bits, x):
        return self.evaluate([(bits >> off) % self.size
                              for off in range(0, bits.bit_length(), self.f)], x)

    def frobenius(self, x, i):
        for _ in range(i):
            x = self.mul[x][x]
        return x

    def image_poly(self, space):
        # Independent direct product for the vanishing polynomial.
        v = [1]
        for alpha in space:
            v = [self.mul[alpha][b] ^ a for a, b in zip([0]+v, v+[0])]
        assert all(not c or (i and not i & (i-1)) for i, c in enumerate(v))
        size = len(space)
        rem = [0]*(self.size+1)
        rem[1] = rem[-1] = 1
        poly = [0]*(self.size//size+1)
        log_size = size.bit_length()-1
        for high in range(self.f, log_size-1, -1):
            pos = 1 << (high-log_size)
            lead = self.frobenius(rem[1 << high], self.f-log_size)
            poly[pos] ^= lead
            for i in range(log_size+1):
                rem[pos << i] ^= self.mul[v[1 << i]][self.frobenius(lead, i)]
        assert not any(rem) and poly[-1] == 1
        assert {self.evaluate(poly, i) for i in range(self.size)} == set(space)
        return poly

    def scaled(self, poly, v, i=1):
        return sum(self.mul[c][self.frobenius(v, j.bit_length()-1)] << (j*i*self.f)
                   for j, c in enumerate(poly) if c)


def span(vecs):
    ans = [0]
    for v in vecs:
        ans += [x ^ v for x in ans]
    assert len(set(ans)) == len(ans)
    return ans


def reduced(vecs):
    rows = {}
    for v in vecs:
        for p, row in rows.items():
            if v >> p & 1:
                v ^= row
        assert v
        i = v.bit_length()-1
        for p in rows:
            if rows[p] >> i & 1:
                rows[p] ^= v
        rows[i] = v
    return rows


def images():
    count = 0
    for modulus in (3, 7, 11, 19, 37):
        field = Field(modulus)
        seen = {frozenset([0])}
        pending = list(seen)
        while pending:
            s = pending.pop()
            field.image_poly(s)
            for x in range(field.size):
                new = s | {y ^ x for y in s}
                if new not in seen:
                    pending.append(new)
                    seen.add(new)
        count += len(seen)
    print('all subspaces through dimension five', count)


def check(outer, inner, nested, degree_count):
    rng = Random(543719)
    J = [0, 1]
    basis = [1]
    if nested:
        inner_map = inner.image_poly(J)
        basis += [inner.scaled(inner_map, 1 << b) for b in range(inner.f)]
    E = span(basis)
    assert max(E) < outer.size
    assert {inner.at(v, y) for v in E for y in range(inner.size)} == set(J)
    outer_map = outer.image_poly(E)
    basis += [outer.scaled(outer_map, 1 << b, i) for i in range(1, degree_count+1)
              for b in range(outer.f)]
    rows = reduced(basis)
    w = max(rows)+2
    _, parts, _ = system(w, rows)
    active = reduce(lambda a, b: a | b, basis)
    assert active.bit_count() <= outer.f + degree_count*outer.f*(1+outer.f)
    key = sorted(rows)
    assert rows[0] == 1 and len(key) == len(basis)

    def shift(z):
        return reduce(xor, (rows[i] for bit, i in enumerate(key) if z >> bit & 1), 0)

    def label(u, x, y):
        return inner.at(outer.at(u, x), y)

    counters = [0, 0, 0]
    slots = [(x, y) for x in range(outer.size) for y in range(inner.size)]
    for x, y in slots:
        assert all(label(v, x, y) in J for v in rows.values())
    for _ in range(12):
        base = rng.getrandbits(w)
        for i in rows:
            base &= ~(1 << i)
        r = parts(base)[0]
        # An arbitrary interval of addresses, not a counter-aligned one.
        first = rng.randrange(1 << len(key))
        last = rng.randint(first, (1 << len(key))-1)
        left, right = base ^ shift(first), base ^ shift(last)
        lo, hi = 0, 1 << len(key)
        while lo < hi:
            mid = (lo+hi)//2
            if base ^ shift(mid) < left:
                lo = mid+1
            else:
                hi = mid
        assert lo == first
        old = -1
        sample = rng.sample(slots, 5)
        local = 3
        for z in range(first, min(last+1, first+400)):
            u = base ^ shift(z)
            assert old < u and left <= u <= right and parts(u) == (r, z)
            old = u
            if z == first or z % (1 << local) == 0:
                high = shift(z >> local << local)
                coarse = [label(high, x, y) for x, y in sample]
                counters[0] += 1
            if z == first or z % 2 == 0:
                mid = shift(z % (1 << local) & ~1)
                prepared = [[label(base, x, y) ^ coarse[s] ^ label(mid, x, y) ^ b
                             for b in J] for s, (x, y) in enumerate(sample)]
                counters[1] += 1
            for s, (x, y) in enumerate(sample):
                assert prepared[s][z % 2] == label(u, x, y)
                counters[2] += 1
    print('fields, nested, D, rank, width, refreshes, lists, labels',
          outer.size, inner.size, nested, degree_count, len(key), w, *counters)


if __name__ == '__main__':
    images()
    check(Field(19), Field(7), False, 2)
    check(Field(67), Field(7), True, 1)
    check(Field(67), Field(7), True, 3)
