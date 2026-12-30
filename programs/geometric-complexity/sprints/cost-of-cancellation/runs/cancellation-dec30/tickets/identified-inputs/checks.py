"""Exact finite controls for input identification, optimal circuits and block cuts."""
from collections import Counter
from itertools import product


def sign(x):
    return (x > 0) - (x < 0)


def flat():
    cases = 0
    for m in range(1, 5):
        for k in (1, 3, 5, 9):
            for row in product((-1, 0, 1), repeat=m):
                leaves = [(i, (-1)**j, row[i]) for i in range(m) for j in range(k)]
                assert sum(a * abs(x) for _, a, x in leaves) == sum(map(abs, row))
                assert all(sign(x) == row[i] for i, _, x in leaves)
                cases += 1
    for r in range(1, 7):
        words = [v for v in product((0, 1), repeat=2*r)
                 if all(a != b for a, b in zip(v[::2], v[1::2]))]
        assert len(words) == 2**r and all(sum(v) == r for v in words)
        assert len({tuple(1 - x for x in v) for v in words}) == 2**r
    return cases


def add(u, v, a=1):
    return tuple(x+a*y for x, y in zip(u, v, strict=True))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def circuit(gains):
    """Affine slots in X,Y,earlier maxima. Use max(c*z,(c+2)*z) to encode 2[z]+."""
    p = len(gains)
    basis = [tuple(int(i == j) for i in range(p+2)) for j in range(p+2)]
    x, y = basis[:2]
    out = (0,)*(p+2)
    gates = []
    for j, c in enumerate(gains):
        d = 2**(p-j)-1
        z = add(x, y, d)
        left = tuple(c*v for v in z)
        gates.append((left, add(left, z, 2)))
        twice = add(basis[j+2], left, -1)
        x = add(x, twice, -1)
        out = add(out, twice, d)
    return gates, out


def paths(gates, out):
    p = len(gates)
    ways = [0]*p
    for i in reversed(range(p)):
        uses = [sum(a[i+2] != 0 for a in gate) for gate in gates[i+1:]]
        uses.append(int(out[i+2] != 0))
        for count in uses:
            assert count >= 1
            if count == 2:
                break
        ways[i] = dot(uses, ways[i+1:] + [1])
        assert ways[i] >= 2**(p-i-1)
    return ways


def trace(gates, out, x, y):
    values, slopes, record = [x, y], [1, 0], []
    for a, b in gates:
        assert all(c == 0 for v in (a, b) for c in v[len(values):])
        l, r = dot(a, values), dot(b, values)
        record.append(sign(r-l))
        values.append(max(l, r))
        slopes.append(dot(a if l >= r else b, slopes))
    return dot(out, values), tuple(record), dot(out, slopes)


def winners(record):
    indices = {0}
    for j, r in enumerate(reversed(record), 1):
        reflected = {2**j-1-i for i in indices}
        indices = indices if r < 0 else reflected if r > 0 else indices | reflected
    return indices


def blocked(x, y, record, width):
    """Charge fresh copies inside every block, tagging them with their source level."""
    p = len(record)
    cost = value = 0
    for first in range(0, p, width):
        last = min(first+width, p)
        def state(j):
            nonlocal cost
            if j == first:
                return x
            a, b = state(j-1), state(j-1)
            d = 2**(p-j+1)-1
            cost += 1
            assert sign(b+2*d*y+a) == record[j-1]
            return -max(-a, b+2*d*y)
        for j in range(first, last):
            d = 2**(p-j)-1
            z = state(j)+d*y
            assert sign(z) == record[j]
            cost += 1
            value += d*max(z, 0)
        if last < p:
            x = state(last)
    expected = sum((1 + (i+width < p))*(2**min(width, p-i)-1)
                   for i in range(0, p, width))
    assert cost == expected
    return value


def run():
    counts = Counter(flat=flat())
    for p in range(1, 9):
        n = 2**p
        layouts = [(0,)*p, (-2,)*p, (-1,)*p, tuple((j % 5)-3 for j in range(p))]
        for gains in layouts:
            gates, out = circuit(gains)
            ways = paths(gates, out)
            if gains in layouts[:2]:
                assert sum(ways) == n-1
            seen, ties = set(), Counter()
            for j in range(n):
                a, rec, slope = trace(gates, out, 2*j, -1)
                assert a == 2*j*j and slope == 2*j and 0 not in rec
                assert rec not in seen and winners(rec) == {j}
                seen.add(rec)
                probes = [trace(gates, out, 20*j+h, -10)[0] for h in (-9, -3, 3, 9)]
                assert all(v-u == 12*j for u, v in zip(probes, probes[1:]))
                counts['chords'] += 3
                if j:
                    changed = [i for i in range(p) if old[i] != rec[i]]
                    assert len(changed) == 1
                    boundary = trace(gates, out, 2*j-1, -1)[1]
                    assert [i for i in range(p) if boundary[i] == 0] == changed
                    ties[changed[0]] += 1
                old = rec
            assert ties == {i: 2**i for i in range(p)}
            for h in range(p):
                seen_prefix = set()
                for prefix in product((-1, 1), repeat=h):
                    slopes = [1, 0]
                    for r, (a, b) in zip(prefix, gates):
                        slopes.append(dot(a if r < 0 else b, slopes))
                    a, b = gates[h]
                    seen_prefix.add(sign(dot(b, slopes)-dot(a, slopes))
                                    * (-1)**prefix.count(1))
                assert len(seen_prefix) == 1 and 0 not in seen_prefix
            points = [(t, -1) for t in range(-1, 2*n)]
            points += [(h-(n-1)*v, v) for v in (0, 1, 3) for h in (-1, 0, 1)]
            for x, y in points:
                opt, rec, _ = trace(gates, out, x, y)
                scores = [i*x+i*i*y for i in range(n)]
                assert opt == 2*max(scores)
                assert winners(rec) == {i for i, s in enumerate(scores) if 2*s == opt}
                counts['scores'] += 1
                counts['tied'] += int(0 in rec)
                if gains == layouts[0]:
                    for width in range(1, p+1):
                        assert 2*blocked(x, y, rec, width) == opt
                        counts['blocks'] += 1
            counts['circuits'] += 1
    print(dict(counts))


if __name__ == '__main__':
    run()
