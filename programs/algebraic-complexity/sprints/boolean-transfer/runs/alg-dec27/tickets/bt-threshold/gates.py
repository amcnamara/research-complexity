"""Exact finite tests for gates.md. Indices start with the primary bits.
The score gaps here use reachable traces. Output is the last gate.
"""

from fractions import Fraction as Q
from itertools import product


def score(a, z):
    return sum(w * z[j] for j, w in a.items())


def gate(wires, cut, strict=False):
    coeff = {}
    for j, w in wires:
        coeff[j] = coeff.get(j, 0) + w
    return coeff, cut, strict


def trace(bits, gates):
    z = list(bits)
    for a, cut, strict in gates:
        v = score(a, z)
        z.append(int(v > cut if strict else v >= cut))
    return tuple(z)


def check(n, gates, words=None):
    data = [trace(x, gates) for x in
            (words if words is not None else product(range(2), repeat=n))]
    k = n + len(gates)
    w = [{} for _ in range(n)] + [g[0] for g in gates]
    out = [{} for _ in range(k)]
    a, b = [0] * n, [1] * n
    budget = [0] * k
    lam = [0] * k
    r = [0] * (k - 1) + [1]
    for i in range(n, k):
        a.append(max(score(w[i], z) for z in data if not z[i]))
        b.append(min(score(w[i], z) for z in data if z[i]))
        assert a[i] < b[i]
    for i in reversed(range(n, k)):
        lam[i] = Q(budget[i] + r[i], b[i] - a[i])
        for j, v in w[i].items():
            assert j < i
            out[j][i] = v * lam[i]
            budget[j] += abs(v) * lam[i]
    t = max([1] + budget[:n])
    lam[:n] = [t] * n
    c = [lam[i] * a[i] + sum(max(0, -v) for v in out[i].values())
         for i in range(k)]

    def field(z):
        return [lam[i] * (score(w[i], z) if i >= n else z[i])
                - score(out[i], z) for i in range(k)]

    def factors(z, row):
        f = field(z)
        s = [f[i] - c[i] - r[i] if z[i] else c[i] - f[i] for i in range(k)]
        assert min(s) >= 0
        for i in range(k):
            for bit in ([1] if i == k - 1 else [0, 1]):
                if row:
                    yield s[i] if z[i] == bit else 0
                    yield int(z[i] == bit)
                else:
                    yield int(z[i] != bit)
                    yield s[i] if z[i] != bit else 0

    # LP with the output center raised by one. Test its objective gap
    # on the true traces and on one deliberately fractional extension.
    center = [c[i] + r[i] for i in range(k)]

    def excess(z):
        return (sum(max(0, v - h) for v, h in zip(field(z), center))
                + sum(x * h for x, h in zip(z, center)) - t * sum(z[:n]))

    yes, no = {}, {}
    for z in data:
        assert excess(z) == 0
        if not z[-1]:
            trial = z[:n] + (Q(1, 2),) * (k - n - 1) + (1,)
            assert excess(trial) >= 1
        (yes if z[-1] else no)[z] = tuple(factors(z, bool(z[-1])))
    assert yes and no
    for x, u in yes.items():
        for y, v in no.items():
            assert len(u) == len(v) == 4 * k - 2
            h = sum(i != j for i, j in zip(x[:n], y[:n]))
            total = sum(l * m for l, m in zip(u, v))
            assert total == t * h - 1
            assert v[-2] == 1
            eps = 1 / (Q(t) * 2**40)
            assert (total + (1 - t * eps) * v[-2]) / t == h - eps
    return len(yes) * len(no), t


def main():
    # Every nonconstant signed two-parent threshold with weights in [-2,2].
    count = pairs = 0
    for w, v, cut, strict in product(range(-2, 3), range(-2, 3), range(-4, 5), range(2)):
        gates = [gate([(0, w), (1, v)], cut, strict)]
        if len({trace(x, gates)[-1] for x in product(range(2), repeat=2)}) > 1:
            pairs += check(2, gates)[0]
            count += 1
    print("signed gates, pairs", count, pairs)

    # Parallel and cancelling wires, skip edges, sharing and a negative edge.
    dag = [gate([(0, 7), (1, 1), (0, -6), (2, 4), (2, -4)], 1),
           gate([(0, 1), (3, -1), (2, 2)], 0, True),
           gate([(3, 1), (4, -1), (1, 1)], 1),
           gate([(0, 1), (3, -1), (4, 2), (5, -2)], 0)]
    print("shared DAG, pairs and T", check(3, dag))

    # A dense family with all-to-all fan-out between layers.
    dense = [gate([(j, 1) for j in range(6)], i) for i in range(1, 7)]
    dense += [gate([(j, 1) for j in range(6, 12)], i) for i in range(1, 7)]
    dense += [gate([(j, (-1)**j) for j in range(12, 18)], 1)]
    print("dense DAG, pairs and T", check(6, dense))

    # Each gate copies its first parent. Use the same secondary input.
    d, bits = 9, 70
    chain = [gate([(j + 1 if j else 0, 1), (1, 1 - Q(1, 2**bits))], 1)
             for j in range(d)]
    pairs, t = check(2, chain)
    assert t == 2**(bits*d)
    print("near ties, pairs and log2 T", pairs, bits*d)

    # Samples attain both actual class endpoints by the cardinality rule.
    n = 4096
    words = [(1,) * j + (0,) * (n-j) for j in (0, n//2-1, n//2, n)]
    print("wide gate sample, pairs and T", check(n, [gate(enumerate([1]*n), n//2)], words))


if __name__ == "__main__":
    main()
