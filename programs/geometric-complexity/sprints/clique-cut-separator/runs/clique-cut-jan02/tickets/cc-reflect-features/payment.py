"""Exact integer replay. Scale the first list by 2P and the repair by 2B."""
from itertools import product


def demand(n, gates, outputs):
    load = [0] * (n+len(gates))
    for t in outputs:
        load[t] += 1
    for g in reversed(range(n, len(load))):
        i, j, _ = gates[g-n]
        load[i] += load[g]
        load[j] += load[g]
    assert sum(load[:n]) <= len(outputs) << len(gates)
    return load, max(max(load[:n]), len(outputs))


def evaluate(bits, gates):
    word = list(bits)
    for i, j, code in gates:
        word.append((code >> (2*word[i]+word[j])) & 1)
    return word


def fold(bits):
    tail, terms = 0, []
    for d, t in enumerate(reversed(bits)):
        mag = (1 << d) + tail
        terms.append(mag)
        tail = (2*t-1)*mag
    return tail, terms[::-1]


def pay(n, gates, outputs, x, y):
    load, p = demand(n, gates, outputs)
    x, y = evaluate(x, gates), evaluate(y, gates)
    f, left = fold(x[:n])
    h, right = fold(y[:n])
    distance = ((f-h)//2)**2
    mismatch = [int(a != b) for a, b in zip(x, y)]
    terms = []
    for i, (a, b) in enumerate(zip(left, right)):
        for side in (0, 1):
            rect = (x[i] == side)*(y[i] != side)
            terms.extend([2*p*rect*(a-1)*b, 2*p*rect*(b-1),
                          2*(p-load[i])*rect])
    for g, (i, j, code) in enumerate(gates, n):
        for u, v in product((0, 1), repeat=2):
            value = (code >> (2*u+v)) & 1
            entry = (u != y[i]) + (v != y[j]) - (value != y[g])
            assert entry >= 0
            terms.append(2*load[g]*int((u, v) == (x[i], x[j]))*entry)
    assert len(terms) == 6*n+4*len(gates) and min(terms) >= 0
    X, Y = ([1-2*word[t] for t in outputs] for word in (x, y))
    base = sum(terms)
    assert base == 2*p*distance - len(outputs) + sum(a*b for a, b in zip(X, Y))
    return X, Y, base, 2*p*distance


def repair(X, Y, base, target, coeff, offset):
    b = max(1, sum(map(abs, coeff.values())))
    left, right = [0]*len(X), [0]*len(X)
    for (i, j), a in coeff.items():
        left[i] += a*X[j]
        right[j] += a*Y[i]
    qx = offset + sum(t*u for t, u in zip(X, left))
    qy = offset + sum(t*u for t, u in zip(Y, right))
    items = [qx-1, -1-qy]
    for i in range(len(X)):
        for r in (-1, 1):
            rect = (X[i] == r)*(Y[i] != r)
            items.extend([2*(b-r*left[i])*rect, 2*(b-r*right[i])*rect])
    assert len(items) == 4*len(X)+2 and min(items) >= 0
    assert 2*b*base + sum(items) == 2*b*target-2


def walsh(m):
    # Free literals after the printed restriction, one constant bit at exit.
    # A trunk of repeated ports deliberately maximizes demand.
    n = 2*m+1
    gates = [(i, i+m, 8) for i in range(m)]
    last = n
    for i in range(1, m):
        gates.append((last, n+i, 6))
        last = n+len(gates)-1
    outputs = [2*m, last, 0, 1, n]
    for _ in range(80):
        gates.append((last, last, 14))
        last += 1
        outputs.append(last)
    _, p = demand(n, gates, outputs)
    assert p > 2**80
    words = [[], []]
    for bits in product((0, 1), repeat=2*m):
        flag = sum(bits[i]*bits[i+m] for i in range(m)) % 2
        words[flag].append(bits+(0,))
    count = 0
    for x, y in product(words[1], words[0]):
        X, Y, base, target = pay(n, gates, outputs, x, y)
        assert X[1] == -1 and Y[1] == 1
        assert X[1]**2 == Y[1]**2
        # Dense, nonsymmetric perturbation. One constant and copies of
        # parity give the strict signs independently of its contribution.
        a = {(i, j): (7*i+2*j) % 9-4 for i in range(12) for j in range(12)}
        a[0, 1] = -1000
        repair(X, Y, base, target, a, 10)
        count += 1
    print("Odd by even, repeated-port depth 80", count, "load bits", p.bit_length())


if __name__ == "__main__":
    count = 0
    for code in range(16):
        for x, y in product(list(product((0, 1), repeat=4)), repeat=2):
            pay(4, [(0, 1, code), (4, 4, 7), (4, 2, 6), (5, 6, code)],
                [0, 1, 4, 4, 5, 6, 7], x, y)
            count += 1
    print("All two-input tables", count)
    walsh(3)
