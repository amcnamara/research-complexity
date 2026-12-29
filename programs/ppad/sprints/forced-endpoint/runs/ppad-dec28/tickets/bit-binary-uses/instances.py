"""Build, print and decode the clock family. All physical names are one-based."""
from collections import Counter
from itertools import product


def row(args, function):
    names = tuple(sorted(args))
    assert len(set(names)) == len(args) <= 2
    order = [names.index(i) for i in args]
    truth = tuple(int(function(*(word[i] for i in order)))
                  for word in product((0, 1), repeat=len(names)))
    return names, truth


ZERO = (), (0,)
ONE = (), (1,)


def copy(i):
    return (i,), (0, 1)


def xor(pair):
    a, b = sorted(pair)
    assert a != b
    return (a, b), (0, 1, 1, 0)


def value(r, bit):
    names, truth = r
    code = 0
    for i in names:
        code = 2 * code + bit(i)
    return truth[code]


def round_trip(r, ell):
    """Verify every field of the fixed-width serialization."""
    names, truth = r
    field = format(len(names), "02b")
    field += "".join(format(i, f"0{ell}b") for i in names).ljust(2*ell, "0")
    field += "".join(map(str, truth)).ljust(4, "0")
    assert len(field) == 6 + 2*ell
    k = int(field[:2], 2)
    slots = tuple(int(field[2+i*ell:2+(i+1)*ell], 2) for i in range(2))
    t = tuple(map(int, field[-4:]))
    assert not any(slots[k:]) and not any(t[1 << k:])
    read = slots[:k], t[:1 << k]
    assert read == r
    return read


class Layout:
    def __init__(self, k, n, pad=0):
        assert n & (n-1) == 0 and n >= 3*k*(k+1)//2 + 2
        self.k, self.n, self.L, self.m = k, n, 2*k+1, 16*n-1+pad
        self.C = self.L*(self.L+1)*(self.L+2)//3
        assert self.C + 3*n < 8*n
        self.clock, self.free, self.public = {}, {}, {}
        name = 2
        for i in range(1, self.L+1):
            width = 2*i*(self.L+1-i)
            level = []
            for h in range(width):
                if (i, h) == (k+2, 0):
                    level.append(1)
                else:
                    level.append(name)
                    name += 1
            self.clock[i] = level
        assert name == self.C+1
        for a in self.clock[1]:
            self.public[0, a] = ONE
        for a in self.clock[self.L]:
            self.public[1, a] = ZERO
        for i in range(1, self.L):
            left, right = self.clock[i], self.clock[i+1]
            p = min(len(left), len(right))
            for h in range(p):
                self.public[0, right[h]] = copy(left[h])
                self.public[1, left[h]] = copy(right[(h+1) % p])
            e = abs(len(left)-len(right))
            assert e <= p
            if len(left) < len(right):
                for a, b in zip(left[p-e:], right[p:], strict=True):
                    self.public[0, b] = copy(a)
            else:
                for a, b in zip(left[p:], right[p-e:], strict=True):
                    self.public[1, a] = copy(b)
        assert len(self.public) == 2*self.C
        counts = Counter(i for names, _ in self.public.values() for i in names)
        for i, level in self.clock.items():
            assert max(counts[h] for h in level) <= 2
            self.free[i] = [h for h in level for _ in range(2-counts[h])]
            assert len(self.free[i]) == 4
        for i in range(2, self.L):
            self.public[0, self.clock[i+1][0]] = row(
                (self.clock[i][0], self.free[i-1].pop(0)), lambda x, y: x & y)
        self.seeds = [(self.free[1+2*j].pop(0), self.free[3+2*j].pop(0))
                      for j in range(k)]
        for a in range(n):
            s, t = self.x(a)+1, self.x(a)+2
            self.public[0, t] = copy(s)
            self.public[1, s] = row((s, t), lambda x, y: x & (1-y))
            self.public[1, t] = ZERO

    def x(self, a):
        return self.C+1+3*a

    def target(self, kind, a):
        return ((0, self.x(a)), (1, self.x(a)), (0, self.x(a)+1))[kind]

    def records(self, pairs):
        assert len(pairs) == 3*self.n
        result = dict(self.public)
        for (kind, a), pair in pairs.items():
            address = self.target(kind, a)
            assert address not in result
            result[address] = xor(pair)
        assert len(result) == 2*(self.C+3*self.n)
        return result

    def printed(self, pairs):
        ell = self.m.bit_length()
        result = self.records(pairs)
        seen = Counter()
        for side in range(2):
            for i in range(1, self.m+1):
                key = side, i
                r = round_trip(result.get(key, ZERO), ell)
                if key in result:
                    result[key] = r
                else:
                    assert r == ZERO
                for shift in range(len(r[0])):
                    assert any(t != r[1][j ^ (1 << shift)] for j, t in enumerate(r[1]))
                seen.update(r[0])
        assert min(seen) >= 1 and max(seen) <= self.m and max(seen.values()) == 2
        assert sum(seen.values()) == 2*self.C-3*self.L-2+9*self.n
        return result


def complete(layout, order):
    """One full and one truncated description using the given allocation order."""
    order = iter(order)
    parents = layout.seeds
    live, pairs = {}, {}
    for d in range(1, layout.k+1):
        current = []
        for j, tap in enumerate(parents):
            a = next(order)
            current.append(layout.x(a))
            live[layout.x(a)] = d+1+2*j
            for side in range(2):
                pairs[side, a] = tap[side], layout.x(next(order))
        parents = list(zip(current, current[1:]))
    assert len(current) == 1
    g, spare = next(order), next(order)
    pool = iter(range(8*layout.n, 16*layout.n))
    for i in range(layout.n):
        for kind in range(3):
            if (kind, i) not in pairs:
                pairs[kind, i] = next(pool), next(pool)
    short = pairs | {(2, g): (current[0], layout.x(spare))}
    return live, pairs, short
