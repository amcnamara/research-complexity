"""Local parity trades and exact exposed readings for the pure-cell test."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

corners = tuple(product(range(2), repeat=3))
even = tuple(t for t in corners if sum(t) % 2 == 0)
odd = tuple(t for t in corners if sum(t) % 2 == 1)
indices = tuple(combinations(range(3), 2))


def constant(n):
    return (n,)*3


def choose(u, v, mask):
    return tuple(v[i] if mask[i] else u[i] for i in range(3))


def edges(t):
    return tuple((i, t[i], j, t[j]) for i, j in indices)


def trade(u, v):
    return tuple(choose(u, v, b) for b in even), tuple(choose(u, v, b) for b in odd)


def frequencies(ts):
    return Counter(e for t in ts for e in edges(t))


def weight(t):
    i, j, k = t
    return ((i+2*j+5)*(7+j*k+3*i) + k*k + 9*i*k) % 191 - 99


def gain(u, v):
    plus, minus = trade(u, v)
    return sum(map(weight, plus)) - sum(map(weight, minus))


def expectation():
    # Three boxes with opaque but fixed integral heights. No optimization.
    boxes, total = [], 0
    for k in (2, 4, 6):
        u, v = constant(k), constant(k+1)
        if gain(u, v) < 0:
            u, v = v, u
        assert gain(u, v) > 0
        boxes.append(trade(u, v))
        total += gain(u, v)
    first = constant(0)
    initials = sum(gain(first, a) for P, _ in boxes for a in P)
    pair = {(b, a): gain(b, a) for i, (_, wi) in enumerate(boxes)
            for j, (uj, _) in enumerate(boxes) if i != j for b in wi for a in uj}
    count = mass = 0
    for order in permutations(range(3)):
        for chosen in product(*(tuple(product(*boxes[i])) for i in order)):
            (a, b), (c, d), (e, _) = chosen
            mass += total + gain(first, a) + pair[b, c] + pair[d, e]
            count += 1
    # Over paths of length 3 each box occurs 4/3 times in connector penalties.
    assert mass*12 == count*(12*total + initials - 2*total)
    return count, total


def seven():
    # Check the fresh pairs over the complete 0,1,2 half-unit grid.
    ref = frequencies(even[1:])
    old = edges(constant(0))
    rows = tuple(e for e in frequencies(corners) if e not in old)
    possibilities = 0
    for values in product(range(3), repeat=7):
        data = dict(zip(corners[1:], values))
        if all(sum(v for t, v in data.items() if e in edges(t)) == 2*ref[e] for e in rows):
            possibilities += 1
            u = data[constant(1)]
            assert all(data[t] == (u if t in odd else 2-u) for t in data)
    assert possibilities == 3
    return possibilities


def spike(t):
    # Height one on a disjoint list of triples. Label 1 is the
    # reserved all-ones tuple. Labels from 4 upward form the chain.
    return int(t[0] == t[1] == t[2] and (t[0] == 1 or t[0] >= 4 and t[0] % 2 == 0))


def chain(length):
    t = constant(0)
    for k in range(4, 4+2*length, 2):
        u, v = constant(k), constant(k+1)
        inp = choose(u, v, (1, 1, 0))  # An even corner with height zero.
        yield t, inp, inp, 0
        out = choose(u, v, (0, 0, 1))
        yield inp, out, out, 1
        t = out


def full(length):
    remaining = length
    last = constant(0)
    for t, v, next_t, delta in chain(length):
        assert t == last
        P, Q = trade(t, v)
        assert next_t in Q
        assert frequencies(P) == frequencies(Q)
        assert sum(map(spike, P)) - sum(map(spike, Q)) == delta
        # Check the height equality after putting the current residual on t,
        # the new residual on next_t and all other entries at their bounds.
        assert sum(map(spike, P))-remaining == sum(map(spike, Q))-(remaining-delta)
        remaining -= delta
        last = next_t
    assert remaining == 0
    return 2*length


def reading(q, t):
    return sum(q[e] for e in edges(t))


def attach(q, t, v, vals):
    """Extend pair entries on a single attached cube, keeping old ones."""
    assert reading(q, t) == vals[t]
    for i in range(3):
        a = list(t)
        a[i] = v[i]
        a = tuple(a)
        new = [e for e in edges(a) if e not in q]
        assert len(new) == 2
        q[new[0]] = 0
        q[new[1]] = 0
        q[new[0]] = vals[a]-reading(q, a)
    for a in trade(t, v)[0][1:]:
        e, = [e for e in edges(a) if e not in q]
        q[e] = 0
        q[e] = vals[a]-reading(q, a)
    assert all(reading(q, a) == value for a, value in vals.items())


def verify_small(length):
    used = range(4+2*length)
    labels = list(product(range(3), used))
    tested = routes = 0
    for bits in product(range(2), repeat=6):
        color = {(i, j): (j if j < 2 else bits[2*i+j-2]) for i in range(3)
                 for j in range(4)}
        q = {(i, a, j, b): -length*(1 if color[i, a] == color[j, b] else -1)
             for i, j in indices for a, b in product(range(4), repeat=2)}
        # An all-equal triple has value -3L, a mixed one L. Subtract
        # the constant L on the first bank pair to get -4L or zero.
        for a, b in product(range(4), repeat=2):
            q[0, a, 1, b] -= length
        # Use heights 4*spike in this small fixture.
        remaining, background = 4*length, []
        for t, v, next_t, delta in chain(length):
            P, Q = trade(t, v)
            vals = {a: 4*spike(a) for a in P+Q}
            vals[t] -= remaining
            remaining -= 4*delta
            vals[next_t] -= remaining
            attach(q, t, v, vals)
            background.extend(P[1:])
        assert remaining == 0
        # Every triple using an unassigned edge gets a strictly negative
        # reading. Include all physical triples, also within-bank pairs.
        cap = 1+2*max(map(abs, q.values()))
        for tri in combinations(labels, 3):
            val = sum(q.get((*u, *v), -cap) for u, v in combinations(tri, 2))
            t = tuple(a for _, a in tri)
            assert val <= (4*spike(t) if len({i for i, _ in tri}) == 3 else 0)
            tested += 1
        assert sum(reading(q, t) for t in background) == 4*length
        for t in product((2, 3), repeat=3):
            seen = {color[i, t[i]] for i in range(3)}
            if len(seen) > 1:
                row = [t]
            else:
                row = []
                path = (t, constant(0)) if seen == {1} else (t, constant(1), constant(0))
                for u, v in zip(path, path[1:]):
                    row.extend(choose(u, v, b) for b in corners[1:-1])
            row += [(0, 0, 1)]*(12-len(row))
            assert len(row) == 12
            assert all(reading(q, a) == 4*spike(a) == 0 for a in row)
            assert reading(q, t) == (-4*length if len(seen) == 1 else 0)
            routes += 1
    return tested, routes


def forest():
    for d in range(1, 257):
        # Uniform sign count, tested after clearing powers of two.
        mass = sum(comb(d, j) for j in range(d//8+1))
        assert mass*8**d <= 7**d * 2**d


if __name__ == "__main__":
    print("ordered chains, sum of box gains:", *expectation())
    print("admissible seven-corner lists:", seven())
    print("full chain steps:", full(65536))
    print("short certificate triangles, row lists:", *verify_small(3))
    forest()
    print("forest sizes checked: 256")
