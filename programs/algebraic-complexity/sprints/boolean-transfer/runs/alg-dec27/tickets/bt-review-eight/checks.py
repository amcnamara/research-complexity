"""Exact controls for bounded weights and the signed trace factorization."""

from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial, prod


def det(rows):
    n = len(rows)
    total = 0
    for pi in permutations(range(n)):
        inv = sum(pi[i] > pi[j] for i, j in combinations(range(n), 2))
        total += (-1)**inv * prod(row[col] for row, col in zip(rows, pi))
    return total


def value(coef, word):
    return coef[0] + sum(w * bit for w, bit in zip(coef[1:], word, strict=True))


@lru_cache(None)
def witnesses(m):
    """Enumerate every invertible active row set and sign vector up to arity 3."""
    words = list(product(range(2), repeat=m))
    bank = {}
    for active in combinations(words, m + 1):
        rows = tuple((1, *a) for a in active)
        den = det(rows)
        if not den:
            continue
        for signs in product((-1, 1), repeat=m+1):
            nums = tuple(det(tuple(row[:i] + (sgn,) + row[i+1:]
                                   for row, sgn in zip(rows, signs)))
                         for i in range(m+1))
            coef = tuple(x if den > 0 else -x for x in nums)
            assert max(map(abs, coef)) <= factorial(m+1)
            assert all(value(coef, a) == s*abs(den) for a, s in zip(active, signs))
            scores = [value(coef, a) for a in words]
            if min(map(abs, scores)) >= abs(den):
                rule = tuple(int(y > 0) for y in scores)
                # Exercise the larger input budgets among equally valid choices.
                if rule not in bank or sum(map(abs, coef[1:])) > sum(map(abs, bank[rule][1:])):
                    bank[rule] = coef
    return bank


def threshold(ports, coef, strict=False):
    def decide(y):
        return int(y > 0 if strict else y >= 0)
    table = tuple(decide(value(coef, x)) for x in product(range(2), repeat=len(ports)))
    assert table in witnesses(len(ports))
    return ports, table


def audit(n, gates, output):
    """Keep the common denominator outside the products. Check all row-column pairs."""
    size = n + len(gates)
    arity = max([1] + [len(ports) for ports, _ in gates])
    U = arity * factorial(arity+1)
    level = [0] * n
    into = [[] for _ in range(n)]
    out = [[] for _ in range(size)]
    bias = [0]*n
    for i, (ports, table) in enumerate(gates, n):
        c, *weights = witnesses(len(ports))[table]
        assert sum(map(abs, weights)) <= U
        bias.append(c)
        level.append(1 + max((level[j] for j in ports), default=0))
        # Keep parallel occurrences separate, including cancelling wires.
        into.append(list(zip(ports, weights)))
        for j, w in into[i]:
            out[j].append((i, w))

    traces = []
    for word in product(range(2), repeat=n):
        z = list(word)
        scores = [0]*n
        for i, (ports, table) in enumerate(gates, n):
            pos = 0
            for j in ports:
                pos = 2*pos + z[j]
            z.append(table[pos])
            scores.append(bias[i] + sum(w*z[j] for j, w in into[i]))
            assert (2*z[i]-1)*scores[i] >= 1
        traces.append((z, scores))

    depth = max(level)
    cap = U**depth
    for shift, scale in [(1, cap), (2, 7*cap)]:
        q = [0]*size
        q[output] = shift
        for j in reversed(range(n, size)):
            for i, w in into[j]:
                q[i] += abs(w)*q[j]
        assert sum(q[:n]) <= shift*U**level[output] <= scale
        vectors = [{}, {}]
        for z, scores in traces:
            side = z[output]
            vec = []
            for i in range(size):
                sig = 2*z[i]-1
                slack = (scale - q[i] if i < n
                         else q[i]*(2*sig*scores[i]-1))
                slack += sum(q[j]*(abs(w) - w*sig*(2*z[j]-1)) for j, w in out[i])
                assert slack >= 0
                for orientation in ([1] if i == output else [0, 1]):
                    hit = int(z[i] == (orientation if side else 1-orientation))
                    vec.extend((hit*slack, hit) if side else (hit, hit*slack))
            assert len(vec) == 4*size-2 and min(vec) >= 0
            vectors[side][tuple(z[:n])] = vec
        no, yes = vectors
        assert yes and no
        for x, row in yes.items():
            for y, col in no.items():
                h = sum(u != v for u, v in zip(x, y))
                assert sum(a*b for a, b in zip(row, col)) == 2*(scale*h-shift)
    return len(yes)*len(no), depth, sum(q[:n]).bit_length()


def main():
    print("local rules by arity", [len(witnesses(m)) for m in range(4)])
    pairs = 0
    for m in (1, 2, 3):
        for rule in witnesses(m):
            if min(rule) != max(rule):
                pairs += audit(m, [(tuple(range(m)), rule)], m)[0]
    print("single gate pairs per shift", pairs)
    assert audit(1, [], 0)[:2] == (1, 0)

    big = 1 << 180
    gates = [
        threshold((), (0,)),                               # node 3, tie accepts
        threshold((), (0,), True),                         # node 4, tie rejects
        threshold((0, 0, 1), (-1, big, 1-big, 1)),         # node 5, parallel
        threshold((5, 2, 3), (0, big, big-1, -big)),       # node 6, small relative gap
        threshold((5, 1, 4), (0, 1, -1, 1), True),         # node 7, strict
        threshold((5, 2, 2), (0, 1, big, -big), True),     # node 8, cancellation
        threshold((6, 7, 8), (-2, 1, 1, 1)),               # node 9
    ]
    for j in range(10, 90):
        gates.append(threshold((j-1, j-2, 5), (-2, 1, 1, 1)))
    print("shared pairs, depth, input numerator bits", audit(3, gates, 89))
    print("primary with unused gates", audit(3, gates, 2))
    print("interior output", audit(3, gates, 7))


if __name__ == "__main__":
    main()
