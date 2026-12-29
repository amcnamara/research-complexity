"""Verify the two-colour boundary on a fixed tiny switched chain.

Use one bank before and one bank after a chosen row of the middle bank.
The rows are the pinned port tables from check.py. Compare two full
assignments differing in just one lifted bit, keeping all other links valid.
"""
from check import gates, ports
from slice import route
from itertools import product

WIDTH = 8
ROWS = ports(WIDTH)
FIRST = [1, 1, 1, 0, 0, 0, 0, 0]
RIGHT = [1, 1, 0, 0, 0, 0, 0, 0]
TERMINAL = [1, 0, 0, 0, 0, 0, 0, 0]


def passes(x, row, back=False):
    y = [None]*WIDTH
    for a, b, c, d in row:
        if back:
            a, b, c, d = c, d, a, b
        y[c], y[d] = x[a], x[b]
    assert None not in y
    return y


def bank(x, y):
    choices = [[i for i, a in enumerate(x) if a == bit] for bit in (0, 1)]
    permutation = [choices[bit].pop() for bit in y]
    out = [[x[j] for j in row] for row in route(permutation)]
    assert out[-1] == y
    return out


def visit(words):
    # n=1 with three banks in each of two links. The raw names begin
    # with the two activities, chosen as one and zero.
    values = {0: 0, -1: 1, 1: 1, 2: 0}
    first = 3
    for row in words + 3*bank(TERMINAL, TERMINAL):
        for bit in row:
            values[first] = bit
            first += 1
    return {name: (0, bit) for name, bit in values.items()}


def evaluate(lifted):
    x = {a: b ^ c for a, (b, c) in lifted.items()}
    red = blue = 0
    bad = []
    stream = gates(1, 3)
    for link in range(2):
        for row in range(16):
            for _ in range(WIDTH if row == 15 else WIDTH//2):
                a, b, weight = next(stream)
                assert weight == 1 << link
                diff = sum(x[i] for i in a) - sum(x[i] for i in b)
                if diff:
                    bad.append((link, row))
                if not link:
                    if row % 2 == 0:
                        red ^= diff & 1
                    else:
                        blue ^= diff & 1
    assert red ^ blue == 1
    assert red == 1 ^ (sum(x[i] for i in range(3, 3+15*WIDTH)) % 2)
    return red, bad


def main():
    flips = 0
    for k, row in enumerate(ROWS):
        for a, b, c, d in row:
            at = [0]*WIDTH
            at[a] = 1
            rest = sorted(set(range(WIDTH)) - {a, b})
            at[rest[0]] = at[rest[1]] = 1
            before = [at]
            for prev in reversed(ROWS[:k]):
                before.insert(0, passes(before[0], prev, True))
            out = passes(at, row)
            out[c] = 0
            assert out[d] == 0 and sum(out) == 2
            after = [out]
            for later in ROWS[k+1:]:
                after.append(passes(after[-1], later))
            words = (bank(FIRST, before[0]) + before[1:] + after
                     + bank(after[-1], RIGHT))
            assignment = visit(words)
            red, bad = evaluate(assignment)
            assert bad == [(0, 5+k)] and red == int((5+k) % 2 == 0)
            for j in (c, d):
                name = 3+(5+k)*WIDTH+j
                assert assignment[name] == (0, 0)
                for pair in ((0, 1), (1, 0)):
                    changed = assignment | {name: pair}
                    bit, newbad = evaluate(changed)
                    assert newbad == [(0, 6+k)] and bit == 1-red
                    flips += 1
    assert flips == 80
    print('opposite pure assignments at all middle-bank lifted positions', flips)


def charge(size):
    """Unfold one balanced XOR formula on every augmented assignment."""
    eq = {}

    def tree(lo, hi):
        if hi == lo+1:
            return lo
        mid = (lo+hi)//2
        inputs = tree(lo, mid), tree(mid, hi)
        key = size + len(eq)
        eq[key] = inputs
        return key

    top = tree(0, size)
    terms = {}
    for x in product((0, 1), repeat=2*size-1):
        frontier = {top}
        accounted = x[top]
        for out in reversed(eq):
            a, b = eq[out]
            frontier.remove(out)
            context = sum(x[i] for i in frontier) % 2
            change = (context ^ x[a] ^ x[b]) - (context ^ x[out])
            if change:
                assert x[out] != x[a] ^ x[b]
                cube = tuple((j, x[j]) for j in sorted(frontier | {a, b, out}))
                assert terms.setdefault((out, cube), change) == change
            accounted += change
            frontier.update((a, b))
        assert frontier == set(range(size))
        assert accounted == sum(x[:size]) % 2
    assert len(terms) == 2**(size+1)-4
    return len(terms)


if __name__ == '__main__':
    main()
    print('charged units for two through six inputs', [charge(k) for k in range(2, 7)])
