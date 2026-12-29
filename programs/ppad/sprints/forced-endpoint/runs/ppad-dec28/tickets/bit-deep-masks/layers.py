"""Check the bank interfaces with an opaque complete-word Boolean predicate."""

from itertools import combinations, permutations, product
from math import prod

from windows import D, LEFT, RARE, RIGHT, S, legal


POS = (0, 1, 2)
MODES = [((e,) if e != 3 else S) for e in range(4)]
TEST = [tuple(x if x != m else (x + 1) % 3 for x in POS) for m in S]


def change(y, j, value):
    return y[:j] + (value,) + y[j + 1:]


def sign(y):
    return prod(1 if x < 3 else -1 for x in y)


def choice(is_mode, e, x):
    """None marks the preferred choice. Other results are mates."""
    if is_mode:
        if e != 3 or x == 2:
            return None
        return {0: 3, 3: 0, 1: 4, 4: 1}[x]
    pos = sorted(D[e] & set(POS))
    if x == pos[0]:
        return None
    for a, b in zip(pos[1:], sorted(D[e] - set(POS)), strict=True):
        if x in (a, b):
            return a ^ b ^ x
    raise AssertionError


def preferred(is_mode, e):
    return min(2, e) if is_mode else min(D[e])


def switch(u):
    for j in reversed(range(len(u))):
        if u[j] != 2:
            return change(u, j, {0: 3, 3: 0, 1: 4, 4: 1}[u[j]])
    return None


class Local:
    """Parents are hidden inside the supplied role. The exceptional rows are sent."""

    def __init__(self, chain, tables, role):
        self.w = (2,) * len(chain)
        self.tables = tables
        self.sent = tuple(t[2] for t in tables)
        self.l = len(tables)
        self.role = role
        self.count = 0

    def ask(self, u, y):
        self.count += 1
        return self.role(u, y)

    def pad(self, key, right, i):
        move, u, t, y = key
        if not move:
            return tuple(TEST[x][i] if j < t else x for j, x in enumerate(y))
        v = switch(u)
        a = next(z for z, b in zip(v if right else u, u if right else v) if z != b)
        return tuple(TEST[x][i] if (j < t) == right else
                     min(set(TEST[x]) & D[self.tables[j][a]]) for j, x in enumerate(y))

    def valid(self, key):
        move, u, t, y = key
        if not move and u == self.w and all(
                choice_value == preferred(j < t, self.sent[j])
                for j, choice_value in enumerate(y)):
            return False
        return all(self.ask(switch(u) if right else u, self.pad(key, right, i))
                   for right in range(move + 1) for i in POS)

    def recover(self, key, right, j):
        u = switch(key[1]) if right else key[1]
        z = self.pad(key, right, 0)
        return next((a for a in POS if not self.ask(u, change(z, j, a))), 3)

    def partner(self, port):
        key, entry = port
        if key[0] == -1:
            _, u, _, y = key
            if u == self.w and all(x == preferred(False, e) for x, e in zip(y, self.sent)):
                return None
            return (0, u, 0, y), True
        if not self.valid(key):
            return key, not entry
        move, u, t, y = key
        if t == 0 and entry:
            return ((0, u, self.l, y) if move else (-1, u, 0, y)), False
        if t == self.l and not entry:
            if move:
                return (0, switch(u), t, y), False
            if u == self.w:
                j = next(k for k in range(t) if y[k] != preferred(True, self.sent[k]))
                return (0, u, t, change(y, j, choice(True, self.sent[j], y[j]))), False
            if sign(u) == 1:
                return (1, u, 0, y), True
            return (1, switch(u), t, y), False

        j = t - entry
        e = self.recover(key, move and entry, j)
        mate = choice(move or entry, e, y[j])
        if mate is not None:
            return (move, u, t, change(y, j, mate)), entry
        f = self.recover(key, move and not entry, j) if move else e
        return (move, u, t + (-1 if entry else 1),
                change(y, j, preferred(move or not entry, f))), not entry


def instance(n, leaves):
    chain = [(None, 1)] + [(j - 1, LEFT) for j in range(1, n)]
    earlier = [u for u in product(S, repeat=n) if legal(chain, u, n)]
    l = len(leaves)

    def states(u):
        return [t[u[p]] for p, t in leaves]

    def role(u, y):
        return legal(chain, u, n) and all(y[j] in D[t[u[p]]] for j, (p, t) in enumerate(leaves))

    machine = Local(chain, [t for _, t in leaves], role)
    total, internal, missing, high = 0, 0, 0, 0

    def polarity(port):
        (move, u, _, y), entry = port
        return sign(y) * (1 if move == 1 else sign(u)) * (-1 if entry else 1)

    # Enumerate every field vector even if its modes or digits are invalid.
    for u in earlier:
        base = states(u)
        assert u == machine.w or switch(switch(u)) == u
        for y in product(S, repeat=l):
            keys = [((-1, u, 0, y), False)] if role(u, y) else []
            for move in (0, 1):
                if move and (sign(u) < 0 or u == machine.w):
                    continue
                target = states(switch(u)) if move else base
                for t in range(l+1):
                    key = move, u, t, y
                    expected = all(x in (MODES[target[j]] if j < t else
                                         MODES[base[j]] if move else D[base[j]])
                                   for j, x in enumerate(y))
                    if u == machine.w and all(x == preferred(j < t, base[j])
                                              for j, x in enumerate(y)):
                        expected = False
                    assert machine.valid(key) == expected
                    internal += not expected
                    keys.extend([(key, False), (key, True)])
            for port in keys:
                total += 1
                machine.count = 0
                other = machine.partner(port)
                high = max(high, machine.count)
                if other is None:
                    assert port[0][0] == -1 and u == machine.w and role(u, y)
                    missing += 1
                else:
                    assert polarity(port) == -polarity(other)
                    assert machine.partner(other) == port
    assert missing == 1 and high <= 12
    return total, internal, missing, high


def prefix(n):
    number = 0
    for a in permutations(range(n)):
        for i in range(n):
            u = (0,) * i + (3,) + (2,) * (n-i-1)
            for mask in range(1 << n):
                y = tuple(1 if mask & (1 << k) else 2 for k in range(n))
                actual = all(y[j] in D[RIGHT[u[p]]] for j, p in enumerate(a))
                assert actual == (not mask & (1 << a.index(i)))
                number += 1
    for x, y in combinations(range(n), 2):
        assert sum(((s >> x) ^ (s >> y)) & 1 for s in range(1 << n)) == 1 << (n - 1)
    for i, j, k in combinations(range(n), 3):
        u = (0,) * j + (3,) + (2,) * (n-j-1)
        assert not set.intersection(*(set(D[RARE[u[p]]]) for p in (i, j, k)))
    return number


if __name__ == "__main__":
    print("prefix", prefix(5))
    for a, b in product(permutations(range(2)), repeat=2):
        print("permutations", a, b,
              instance(2, [(p, RIGHT) for p in a] + [(p, RARE) for p in b]))
    print("repetitions and stars", instance(3, [(1, (3, 2, 3, 1, 0)), (1, RARE),
                                                 (2, (0, 1, 3, 2, 3))]))
