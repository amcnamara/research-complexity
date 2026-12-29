"""Bit-parallel audit of the compressed positive recurrence on every input.

Real vectors have two bits, the auxiliary part one. A wire is an integer
whose bit x carries the value on input x. Only OR and AND combine signals.
Constant tests and sparse zero suppression are simulation conveniences.
The oracle only reads the simulated wires. This is not a size measurement.
"""
from collections import Counter
from functools import reduce
from itertools import product
from operator import or_

N = 5
ON = (1 << (1 << N)) - 1
INPUT = [sum(1 << x for x in range(1 << N) if x >> i & 1) for i in range(N)]
NAMES = (0,) + tuple(1 << i for i in range(N))
E = (1, 2, 7)
J = range(3)
EMPTY = (0,) * 7
counts = Counter()


def either(xs):
    return reduce(or_, xs, 0)


def const(b):
    return (0, ON) if b else (ON, 0)


def plus(x, y):
    return ((x[0] & y[0]) | (x[1] & y[1]), (x[0] & y[1]) | (x[1] & y[0]))


def times(x, y):
    return ((x[0] & (y[0] | y[1])) | (x[1] & y[0]), x[1] & y[1])


def apply(rows, x):
    return sum(((x & r).bit_count() % 2) << i for i, r in enumerate(rows))


def row(x):
    return (ON, *const(x & 1), *const(x & 2), *const(x & 4))


def rails(t):
    return t[1:3], t[3:5], t[5:7]


def complete(t):
    return t[0] & (t[1] | t[2]) & (t[3] | t[4]) & (t[5] | t[6])


def merge(out, h, t, ok):
    if ok:
        out[h] = tuple(u | (ok & v) for u, v in zip(out.get(h, EMPTY), t))


def join(a, b):
    out = {}
    for (h, s), (k, t) in product(a.items(), b.items()):
        ok = complete(s) & complete(t)
        if ok:
            u, v, w = (plus(x, y) for x, y in zip(rails(s), rails(t)))
            merge(out, h ^ k, (ok, *u, *v, *w), ok)
    return out


def request(tab, k, l, q):
    t = tab[k, l, 0]
    for unit in NAMES[1:]:
        if q & unit:
            t = join(t, tab[k, l, unit])
    return t


def majority(a, b, c):
    return (a & b) | ((a | b) & c)


def member(tab, C, v):
    def read(t):
        return t[0] & t[1+(v & 1)] & t[3+(v >> 1)] & t[5]

    V = apply(C, v)
    result = loose = 0
    for k in J:
        votes = [either(read(t) for t in request(tab, k, l, V).values()) for l in J]
        result |= majority(*votes)
        loose |= either(votes)
    return result, loose


def blank():
    return {key: {} for key in product(J, J, NAMES)}


def advance(tab, ranks, C, H, column):
    # Read the next row using only the old one-hot rank.
    def select(word):
        return tuple(either(flag for r, flag in enumerate(ranks[:-1])
                            if (word >> r) & 1 == bit) for bit in (0, 1))

    coeff = [select(apply(C, v)) for v in (1, 2)]
    rhs = {name: select(name) for name in NAMES}
    out = blank()
    for j, k in product(J, J):
        votes = [dict() for _ in J]
        for lam, c in product((0, 1), repeat=2):
            delta = lam * column
            q = apply(C, delta) ^ (c * E[j])
            extra = select(c * E[j])
            for l in J:
                correction = request(tab, k, l, q)
                for name in NAMES:
                    summed = join(correction, tab[k, l, name])
                    for t in summed.values():
                        ok = complete(t) & t[5]
                        if not ok:
                            continue
                        u, v, _ = rails(t)
                        x, y = plus(u, const(delta & 1)), plus(v, const(delta & 2))
                        f = plus(times(coeff[0], x), times(coeff[1], y))
                        ok &= plus(plus(f, extra), rhs[name])[0]
                        if not ok:
                            continue
                        z = const(c)
                        for m, rows in enumerate(H):
                            tests = [const(0) for _ in rows]
                            for s, mask in enumerate(rows):
                                for i, values in enumerate((x, y, z)):
                                    if mask >> i & 1:
                                        tests[s] = plus(tests[s], values)
                            for h in range(1 << len(rows)):
                                sent = ok
                                for i, test in enumerate(tests):
                                    sent &= test[h >> i & 1]
                                merge(votes[l], (m, name, h), (ok, *x, *y, *z), sent)

        # Vote separately at k before merging across k. Even the presence is voted.
        for key in set().union(*votes):
            m, name, h = key
            t = tuple(majority(*b) for b in zip(*(v.get(key, EMPTY) for v in votes)))
            merge(out[j, m, name], h, t, t[0])
    return out


def thresholds(inputs):
    t = [ON] + [0] * N
    for bit in inputs:
        t = [ON] + [x | (y & bit) for x, y in zip(t[1:], t)]
    return t


def destinations(i, a, g):
    pre, post = thresholds(INPUT[:i]), thresholds(INPUT[i:])
    guards = [pre[w] & post[max(0, a-w)] for w in range(a+g)]
    return {(w, step): either(bit for u, bit in enumerate(guards)
                              if u >= step and u % (g+1) == w)
            for w in range(g+1) for step in (0, 1)}


def layer(states, i, a, g, column, C, H):
    gates = destinations(i+1, a, g)
    before = {}
    for (w, r), (ranks, tab) in states.items():
        same = member(tab, C, column)[0]
        for used, inc in ((0, 0), (1, 0), (1, 1)):
            w1, r1 = (w+used) % (g+1), (r+inc) % (g+3)
            ok = gates[w1, used] & either(ranks)
            if used:
                ok &= INPUT[i]
                if not inc:
                    ok &= same
            if not ok:
                continue
            key = w1, r1
            if key not in before:
                before[key] = ([0] * (N+1), blank())
            flags, dest = before[key]
            for rank in range(N+1-inc):
                flags[rank+inc] |= ranks[rank] & ok
            src = advance(tab, ranks, C, H, column) if inc else tab
            for index, table in src.items():
                for h, t in table.items():
                    merge(dest[index], h, t, ok)
    after = {}
    for key, (ranks, tab) in before.items():
        passed = 0
        for j in J:
            unit = ON
            for name in NAMES:
                unit &= either(t[0] for t in tab[j, 0, name].values())
            passed |= unit
        if passed:
            masked = blank()
            for index, table in tab.items():
                for h, t in table.items():
                    merge(masked[index], h, t, passed & t[0])
            after[key] = ([x & passed for x in ranks], masked)
    return before, after

# Direct enumeration used only for assertions.
def oracle(cols, index, mask):
    W = {0}
    for i, value in enumerate(cols[:index]):
        if mask >> i & 1:
            W |= {v ^ value for v in W}
    return W


def check_tables(tab, W, r, C, H, true, bit):
    for (j, l, name), table in tab.items():
        expected = {}
        for y, z in product(W, range(2)):
            if (apply(C, y) ^ (E[j]*z) ^ name) % (1 << r) == 0:
                pair = y+4*z
                merge(expected, apply(H[l], pair), row(pair), ON)
        exact = True
        for h in set(table) | set(expected):
            for have, want in zip(table.get(h, EMPTY), expected.get(h, EMPTY)):
                assert not have & bit or want
                exact &= bool(have & bit) == bool(want)
        assert exact or not true
        counts['tables'] += 1
        counts['partial tables'] += int(not exact)
        counts['true tables'] += int(true)


def check(cols, C, H, a, g):
    states = start(H)
    masks = [x for x in range(1 << N) if a <= x.bit_count() < a+g]
    for i, value in enumerate(cols, 1):
        before, states = layer(states, i-1, a, g, value, C, H)
        for x in masks:
            p = (x % (1 << i)).bit_count()
            W = oracle(cols, i, x)
            s = len(W).bit_length()-1
            bit = 1 << x
            for (u, t), (ranks, _) in before.items():
                assert sum(bool(b & bit) for b in ranks) <= 1
                for r, b in enumerate(ranks):
                    if b & bit:
                        assert r % (g+3) == t and s-g <= r <= s+2
                        counts['before guard'] += 1
                        counts['excess trimmed'] += int(r > s+1)
            actual = False
            for (u, t), (ranks, table) in states.items():
                for r, b in enumerate(ranks):
                    if not b & bit:
                        continue
                    w = p - (p-u) % (g+1)
                    assert 0 <= w <= p < w+g and r <= w
                    assert s+w <= r+p and r <= s+1 and r % (g+3) == t
                    true = (p, s) == (w, r)
                    actual |= true
                    counts['off rank'] += int(s != r)
                    # Check the small trial has enough injective voters at the read.
                    for j in J:
                        kernel = [y+4*z for y, z in product(W, range(2))
                                  if (apply(C, y) ^ (E[j]*z)) % (1 << r) == 0]
                        bad = tuple(l for l in J if any(v and not apply(H[l], v) for v in kernel))
                        assert len(bad) <= 1
                        if bad:
                            counts['collision for map ' + str(bad[0])] += 1
                    check_tables(table, W, r, C, H, true, bit)
            assert actual
    for v in range(4):
        outputs = [member(t, C, v) for _, t in states.values()]
        answer, loose = [either(bits) for bits in zip(*outputs)]
        for x in masks:
            truth = v in oracle(cols, N, x)
            assert bool(answer & (1 << x)) == truth
            counts['hit' if truth else 'miss'] += 1
            if not truth and loose & (1 << x):
                counts['false without votes'] += 1


def start(H):
    initial = blank()
    for (_, l, _), table in initial.items():
        for z in (0, 4):
            merge(table, apply(H[l], z), row(z), ON)
    return {(0, 0): ([ON] + [0] * N, initial)}


def challenges(flat):
    C = (0, 1, 2)
    states = start(flat)
    _, states = layer(states, 0, 2, 1, 0, C, flat)
    before, after = layer(states, 1, 2, 1, 0, C, flat)
    # The first two zero columns have permission. Inspect rank candidate 2.
    bit = 1 << 3
    flags, table = before[0, 2]
    assert flags[2] & bit
    def present(j, name):
        return bool(bit & either(t[0] for t in table[j, 0, name].values()))
    assert all(any(present(j, name) for j in J) for name in NAMES)
    assert not any(all(present(j, name) for name in NAMES) for j in J)
    assert (0, 2) not in after or not after[0, 2][0][2] & bit
    print('Two zero columns: mixed lists pass, one list fails as required.')

    # Only the first column 11 is present. The vector 01 is absent.
    states = start(flat)
    for i, value in enumerate((3, 0, 3, 0, 1)):
        _, states = layer(states, i, 1, 1, value, C, flat)
    bit = 1 << 1
    voted, loose = member(states[1, 1][1], C, 1)
    assert not voted & bit and loose & bit
    print('A single 11: target 01 fails the vote, passes a loose OR.')


def main():
    # These three maps kill different lines. Which one collides can depend on j.
    lines = ((1, 6), (2, 5), (3, 4))
    # A deliberately collapsed labelling and two injective ones.
    flat = ((0, 0, 0), (1, 2, 4), (3, 6, 4))
    challenges(flat)
    for cols in [(0, 1, 1, 3, 2), (3, 0, 3, 0, 1)]:
        for C, H, width in [((1, 2), lines, 2), ((0, 1, 2), flat, N+1)]:
            for g in range(1, width+1):
                for a in range(N+2-g):
                    check(cols, C, H, a, g)
    for label, count in sorted(counts.items()):
        print(label, count)
        assert count > 0
    assert counts['false without votes'] > 0


if __name__ == '__main__':
    main()
