"""Independent finite checks of (1)-(3), using only the standard library.

In an affine form the N low bits name inputs. Bit N is constant one,
followed by the AND outputs. Formal polynomials use tuples with
multiplicities, so a power cannot silently turn into a single letter.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def bits(a):
    while a:
        b = a & -a
        yield b
        a -= b


def value(f, x):
    return (f & x).bit_count() % 2


def evaluate(n, gates, out, x):
    env = x | (1 << n)
    for j, (l, r) in enumerate(gates):
        env |= (value(l, env) & value(r, env)) << (n + 1 + j)
    return value(out, env)


def anf(table):
    """Recursively use the two restrictions at the highest input."""
    b = len(table) // 2
    if not b:
        return {0} if table[0] else set()
    lo, hi = anf(table[:b]), anf(table[b:])
    return lo | {m | b for m in lo ^ hi}


def leaves(n, gates, out):
    """Eliminate one placeholder by a change of the factors on its pivot."""
    branches = [(0, [out])]
    for i in reversed(range(len(gates))):
        bit = 1 << (n + 1 + i)
        new = []
        for q, fs in branches:
            pivot = next((f for f in fs if f & bit), None)
            if pivot is None:
                new.append((q + 1, fs))
                continue
            tail = fs.copy()
            tail.remove(pivot)
            tail = [f ^ pivot ^ (1 << n) if f & bit else f for f in tail]
            assert all(f < bit for f in tail)
            new.append((q + 1, tail + [pivot ^ bit]))
            new.append((q, tail + list(gates[i])))
        branches = new
    return branches


def subproduct(n, factors):
    return anf([all(value(f, x | (1 << n)) for f in factors)
                for x in range(1 << n)])


def layer(poly, d):
    return {m for m in poly if m.bit_count() == d}


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            lead = row.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = row
                break
            row ^= pivots[lead]
    return len(pivots)


def derivatives(poly, k):
    """Rows keyed by differentiated input sets. Column m is monomial m."""
    rows = {}
    for m in poly:
        for subset in combinations(bits(m), k):
            i = sum(subset)
            rows[i] = rows.get(i, 0) ^ (1 << (m ^ i))
    return list(rows.values())


def price(g):
    coeff = [1, 2]
    for _ in range(g):
        coeff = [a + 3*b for a, b in zip(coeff + [0], [0] + coeff)]
    return coeff


# Ordinary polynomials over F_2[x], stored as their sets of odd terms.
def times(p, q):
    ans = set()
    for u, v in product(p, q):
        ans.symmetric_difference_update([tuple(sorted(u + v))])
    return frozenset(ans)


class Truncated:
    """Straight-line operations through parameter degree 2*loss."""
    def __init__(self, loss):
        self.size = 2*loss + 1
        self.zero = (frozenset(),) * self.size
        self.one = self.input(())
        self.gates = 0

    def input(self, monomial):
        return (frozenset([monomial]),) + self.zero[1:]

    def add(self, p, q):
        self.gates += self.size
        return tuple(a ^ b for a, b in zip(p, q))

    def sum(self, ps):
        total = self.zero
        for p in ps:
            total = self.add(total, p)
        return total

    def mul(self, p, q):
        ans = list(self.zero)
        for i, a in enumerate(p):
            for j, b in enumerate(q[:self.size-i]):
                self.gates += 2  # multiply and accumulate, even for zeros
                if a and b:
                    ans[i+j] ^= times(a, b)
        return tuple(ans)

    def dot(self, u, v):
        assert len(u) == len(v)
        return self.sum(self.mul(a, b) for a, b in zip(u, v))

    def coefficients(self, m):
        """All coefficients of det(I+tM), keeping t separate from z."""
        j = len(m)
        if not j:
            return [self.one]
        small = [row[1:] for row in m[1:]]
        prev = self.coefficients(small)
        col = [row[0] for row in m[1:]]
        factor = [self.one, m[0][0]]
        for i in range(j - 1):
            factor.append(self.dot(m[0][1:], col))
            if i + 2 < j:
                col = [self.dot(row, col) for row in small]
        return [self.dot(prev[:q+1], factor[q::-1][:len(prev)])
                for q in range(j+1)]

    def compiled(self, n, fs, losses, on):
        w, scalar = [], self.one
        for i, f in enumerate(fs):
            if i not in losses:
                w.append([self.one if f >> j & 1 else self.zero for j in range(n)])
            elif i in on:
                z = (self.zero[0], self.one[0]) + self.zero[2:]
                scale = self.add(self.one, z)
                if f >> n & 1:
                    scalar = self.mul(scalar, scale)
                for row in w:
                    for j in range(n):
                        if f >> j & 1:
                            row[j] = self.mul(row[j], scale)
        variables = [self.input((j,)) for j in range(n)]
        weighted = [[self.mul(x, c) for x, c in zip(variables, row)] for row in w]
        gram = [[self.dot(row, col) for col in w] for row in weighted]
        det = self.coefficients(gram)[-1]
        answer = self.mul(self.mul(scalar, scalar), det)
        assert not any(answer[1::2])
        for p in answer:
            assert all(len(m) == len(set(m)) == len(w) for m in p)
        return {sum(1 << i for i in m) for m in answer[-1]}

def check_branch(n, fs, ref, d, stats):
    r = len(fs)
    s = r - d
    cost = count = 0
    ans = set()
    for losses in combinations(range(r), s):
        for j in range(s + 1):
            for on in combinations(losses, j):
                z = Truncated(s)
                ans ^= z.compiled(n, fs, losses, on)
                cost += z.gates + 1
                count += 1
    assert ans == layer(ref, d)
    assert count == comb(r, s) * (1 << s)
    stats['determinants'] += count
    stats['formal_branches'] += 1
    return cost, count


def check(n, gates, out, stats, formal=False):
    g = len(gates)
    assert all(max(a, b) < 1 << (n + i + 1) for i, (a, b) in enumerate(gates))
    assert out < 1 << (n + g + 1)
    truth = anf([evaluate(n, gates, out, x) for x in range(1 << n)])
    branches = leaves(n, gates, out)
    pieces = []
    total = set()
    for q, fs in branches:
        assert len(fs) == g + 1 - q
        p = subproduct(n, fs)
        assert all(m.bit_count() <= len(fs) for m in p)
        total ^= p
        pieces.append((fs, p))
    assert total == truth
    assert all(num <= comb(g, q) for q, num in Counter(q for q, _ in branches).items())
    stats['circuits'] += 1
    stats['leaves'] += len(pieces)
    deg = max((m.bit_count() for m in truth), default=0)
    for h, bound in enumerate(price(g)[:g+1]):
        d = g + 1 - h
        target = layer(truth, d)
        active = [(fs, p) for fs, p in pieces if len(fs) >= d]
        retained = set()
        for _, p in active:
            retained ^= p
        assert layer(retained, d) == target
        ranks = [rank(derivatives(target, k)) for k in range(d + 1)]
        stats['layers'] += 1
        stats['orders'] += len(ranks)
        for k, rho in enumerate(ranks):
            band_sum = sum(sum(comb(len(fs), a) for a in range(d-k, len(fs)-k+1))
                           for fs, _ in active)
            assert rho <= band_sum <= comb(d, k)*bound
        assert sum(ranks) <= (1 << d)*bound
        if h == 1 and deg > d and target:
            stats['nonzero_below_top'] += 1
        if deg <= d:
            lifted = rank(v for k in range(d+1) for v in derivatives(retained, k))
            capacity = sum(1 << len(fs) for fs, _ in active)
            sharp = (1 << d)*sum(comb(g, j) << (h-j) for j in range(h+1))
            assert sum(ranks) <= lifted <= capacity <= sharp
            stats['top_tests'] += 1
            if target and any(m.bit_count() > d for _, p in active for m in p):
                stats['higher_cancelled'] += 1
        if formal:
            L, D = 3*g + 3, 2*h + 1
            cost = count = 0
            for fs, p in active:
                extra, number = check_branch(n, fs, p, d, stats)
                cost += extra
                count += number
            assert count <= bound
            assert cost <= 100*(n+L)*L**3*D**2*bound
            stats['formal_layers'] += 1
            stats['max_gate_count'] = max(cost, stats['max_gate_count'])


def run():
    stats = Counter()
    for out in range(4):
        check(1, [], out, stats, True)
    check(1, [(1, 1), (4, 4)], 8, stats, True)
    # Two copies of the same AND cancel in the input to a third AND.
    check(4, [(1, 2), (1, 2), (32 ^ 64 ^ 8, 4)], 128, stats, True)
    assert stats['higher_cancelled']
    # The formal product has x_2^2, contributing x_2 to the Boolean layer.
    assert times({(2,)}, {(2,)}) == {(2, 2)}
    assert subproduct(3, [5, 6]) == {3, 5, 6, 4}
    check(3, [(5, 6)], 16, stats, True)
    # Exhaust all two-port lifts of the first shared value on three inputs.
    for a, b in product(range(16), repeat=2):
        check(3, [(11, 6), (16 | a, 16 | b)], 32 ^ 16 ^ 7, stats, True)
    # Dependent factors, long chains and input constants.
    check(6, [(7, 26), (128 ^ 49, 11), (256 ^ 128, 128 ^ 38)], 512 ^ 4, stats, True)
    check(6, [(1, 2), (128, 4), (256, 8), (512, 16)], 1024, stats, True)
    rng = Random(71840)
    for n, g, reps in [(6, 3, 64), (8, 4, 32), (9, 5, 16), (10, 6, 8)]:
        for z in range(reps):
            gates = []
            for j in range(g):
                limit = 1 << (n + j + 1)
                shared = limit - (1 << (n + 1)) if z % 2 == 0 else 0
                gates.append(tuple(shared | rng.randrange(limit) for _ in range(2)))
            check(n, gates, (1 << (n + g + 1)) - 1, stats, g == 3 and z < 8)
    assert stats['nonzero_below_top']
    for key in sorted(stats):
        print(key, stats[key])


if __name__ == '__main__':
    run()
