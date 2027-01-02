"""Exact test of unordered labels, exposure, inversion and the full barycenter."""
from collections import Counter
from itertools import product


def dot(x, y):
    return (x & y).bit_count() & 1


def multiply(a, b):
    return sum_xor(a << i for i in range(b.bit_length()) if b >> i & 1)


def sum_xor(xs):
    z = 0
    for x in xs:
        z ^= x
    return z


def walsh(a):
    y = list(a)
    h = 1
    while h < len(y):
        for i in range(0, len(y), 2*h):
            for j in range(i, i+h):
                y[j], y[j+h] = y[j]+y[j+h], y[j]-y[j+h]
        h *= 2
    return y


def labels(q):
    # Each frequency table below gives four times the physical bit.
    rows = [{0: 4}]
    for i in range(1, q):
        rows.append({0: 2, i: -2})
        a, b = i & -i, i ^ (i & -i)
        if b:
            rows.append({0: 1, i: 1, a: -1, b: -1})
            for x in range(q):
                assert dot(x, i) == dot(x, a)+dot(x, b)-2*dot(x, a)*dot(x, b)
    return rows


def run():
    t, u = 2, 2
    p, b, q = 1 << t, 1 << u, 1 << (2*t+u)
    atoms = [(0, 1), (1, 2), (0, 3)]
    weights = [1, 13, 2**96+3]
    codes = [[a | (multiply(a, bank) << t) for a in range(p)] for bank in range(b)]
    owner = {f: bank for bank, code in enumerate(codes) for f in code[1:]}
    assert len(owner) == b*(p-1)
    for code in codes:
        assert all(code[i ^ j] == code[i] ^ code[j] for i, j in product(range(p), repeat=2))
    tags = labels(q)
    tags_data = [{0: 4}] + [{0: 2, i: -2} for i in range(1, q)]
    touched = lambda row: {owner[f] for f in row if f in owner}
    assert all(len(touched(h)) <= 3 for h in tags)
    checked = changed = 0
    for bank, code in enumerate(codes):
        projection = [sum(dot(code[1 << i], z) << i for i in range(t)) for z in range(q)]
        assert set(Counter(projection).values()) == {q//p}
        # The proof uses a single translation for the whole input, including
        # atoms lighter than the largest one by a factor exceeding 2**96.
        avg = Counter()
        for shift in range(p):
            colors = [projection[x] ^ projection[y] ^ shift
                      for x, y in product(range(q), repeat=2)]
            for k, color in enumerate(colors):
                if color < len(atoms):
                    avg[k, color] += weights[color]
            for i in [None, 0, 1, 2, 3]:
                w = [p*weights[c] if c < len(atoms) and
                     (i is None or i in atoms[c]) else 0 for c in colors]
                readings = walsh(w)
                assert readings[0] == q*q*sum(m for a, m in zip(atoms, weights)
                                              if i is None or i in a)
                # All character pairs are obtained from the corresponding bit
                # products and singles by expanding (1-2A)(1-2B).
                assert walsh(readings) == [v*q*q for v in w]
                assert all(not s or (k//q == k % q and k % q in code)
                           for k, s in enumerate(readings))
                # All varying pairs, including tags used to impose XOR.
                for f in (tags if i is None else tags_data):
                    for g in tags:
                        actual = sum(a*z*readings[j*q+k]
                                     for j, a in f.items() for k, z in g.items())
                        ref = f[0]*g[0]*readings[0]
                        assert actual % 16 == 0 and 0 <= actual <= 16*readings[0]
                        checked += 1
                        if actual != ref:
                            assert bank in touched(f) & touched(g)
                            changed += 1
        assert avg == {(k, a): w for k in range(q*q) for a, w in enumerate(weights)}
    # The two directions on a moving old product have magnitude 1, 1/2 or 1/4.
    for f, g in product(tags_data, repeat=2):
        assert sum(z*g.get(j, 0) for j, z in f.items()) in (4, 8, 16)
    print(f"{b} banks, {p} shifts, {q*q} states, {checked} readings, {changed} changes")


if __name__ == "__main__":
    run()
