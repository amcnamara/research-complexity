"""Exact checks for the two price spaces and the translated-call comparison."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import sys

from triangles import build

old = Path(__file__).resolve().parents[5] / "cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control"
sys.path.insert(0, str(old))
import control

FLAGS = list(product(range(2), repeat=2))
LOCAL = list(product(range(2), repeat=3))


def incidence(graph):
    """Enumerate actual edge vectors, independently of the hidden bit table."""
    labels, _, n, edges = graph
    adj = [{} for _ in range(n)]
    for k, (u, v) in enumerate(edges):
        adj[u][v] = adj[v][u] = k
    wires = list(edges.values())
    raw = [0] * len(wires)
    shown = [0] * len(labels)

    def visit(free):
        if not free:
            yield tuple(raw), tuple(shown)
            return
        u = min(free, key=lambda i: len(free.intersection(adj[i])))
        for v in free.intersection(adj[u]):
            j = adj[u][v]
            raw[j] = 1
            for k in wires[j]:
                shown[k] += 1
            yield from visit(free - {u, v})
            for k in wires[j]:
                shown[k] -= 1
            raw[j] = 0

    yield from visit(set(range(n)))


def rank(rows, prime=1009):
    """A modular rank is a lower bound on the rational rank."""
    basis = {}
    for row in rows:
        x = list(row)
        for i, a in enumerate(x):
            if not a:
                continue
            if i not in basis:
                b = pow(a, -1, prime)
                basis[i] = [v*b % prime for v in x]
                break
            for j in range(i, len(x)):
                x[j] = (x[j] - a*basis[i][j]) % prime
    return len(basis)


def spans():
    m, n = 2, 4
    g = build(m, n)
    labels = g[0]
    other = control.build(m, n, wires=True)
    assert labels == other[0]
    records = list(incidence(g))
    old_records = list(incidence(other))
    D = len(labels)
    K = n + m
    dim = D - n
    extra = m + K - 3
    raw = [r for r, _ in records]
    augmented = [r for r, _ in old_records]
    visible = [v for _, v in records]
    assert rank(visible) == dim + 1
    assert rank(raw) == dim + 1 + extra
    assert rank(augmented) == dim + 1 + extra + 4*m
    # st is linear in the triangle readings. xst is not. Read xst on
    # the old graph via the visible left product and the right flag.
    def features(v):
        y = dict(zip(labels, v))
        return (tuple(y["y", 2*i, i]*y["y", 2*i+1, i] for i in range(m)),
                tuple(y["z", i, 0]*y["y", 2*i+1, i] for i in range(m)))
    for tab, rise in [(records, m), (old_records, 0)]:
        base = rank(r for r, _ in tab)
        assert rank(r + features(v)[0] for r, v in tab) == base
        assert rank(r + features(v)[1] for r, v in tab) == base + rise
        print("fibers, affine dimension, triple rank increment", len(tab), base-1, rise)
    return labels, records, old_records


def box_checks():
    def covers(words, centers):
        return all(any(all(x != y for x, y in zip(z, c)) for c in centers)
                   for z in words)

    for r in range(1, 5):
        words = list(product(range(4), repeat=r))
        if r <= 3:
            # One of the r+1 constant words avoids all r forbidden letters
            # if its symbol is unused. No r words suffice by diagonalization.
            centers = [(i,)*r for i in range(r+1)]
        else:
            # Use products of the two length-two covers as a safe upper test.
            centers = [(i, i, j, j) for i in range(3) for j in range(3)]
        assert covers(words, centers)
        for sign in (-1, 1):
            for s, t in FLAGS:
                def score(z):
                    x, a, b = z
                    excluded = (a, b) == (s, t) and sum(z) % 2 == (sign > 0)
                    return sign*x*a*b - int(excluded)
                assert sum((-1)**sum(z)*score(z) for z in LOCAL) == 0
        # At each triple the lost score is nonnegative and may be
        # forced to zero in all coordinates by one common center.
        for z in product(LOCAL, repeat=r):
            flags = tuple(2*s+t for x, s, t in z)
            assert any(all(a != b for a, b in zip(flags, c)) for c in centers)
        print("length, centers tested, local tuples", r, len(centers), 8**r)


def test_calls(labels, records):
    """Unit error probes with integer prices, for both signs in both blocks."""
    rng = Random(397)
    m, n = 2, 4
    offsets = [[rng.randint(-11, 11) for _ in records[0][0]] for _ in range(8)]
    shifts = [[sum(a*b for a, b in zip(cost, raw)) for raw, _ in records]
              for cost in offsets]
    rows = [dict(zip(labels, v)) for _, v in records]
    idx = {v: i for i, (_, v) in enumerate(records)}

    def value(w, p):
        return sum(a*p[key] for key, a in w.items())

    def state(z):
        active = set()
        for i, (x, s, t) in enumerate(z):
            if x:
                active.add(("x", i))
            for k, flag in enumerate((s, t)):
                active.add(("y", 2*i+k, i if flag else 1-i))
                if x and flag:
                    active.add(("z", i, k))
        return tuple(int(key in active) for key in labels)

    checks = signed = 0
    for d in product((-12, 12), repeat=m):
        def height(p):
            return sum(d[i]*p["z", i, 0]*p["y", 2*i+1, i] for i in range(m))
        words = list(product(FLAGS, repeat=m))
        missed = [set() for _ in shifts]
        for word in words:
            z = [((int(u > 0) ^ s ^ t), s, t) for u, (s, t) in zip(d, word)]
            p = idx[state(z)]
            w = {("x", i): -d[i]*s*t for i, (_, s, t) in enumerate(z)}
            w.update({k: 12 for k in labels if k[0] == "y" and rows[p][k]})
            # T times (one minus the Hamming distance on exits and bits).
            delta = {k: 3*(2*rows[p][k]-1) for k in labels if k[0] in ("x", "y")}
            q = n - 1 + sum(x for x, _, _ in z)
            credits = [3*(q//n + int(j < q % n)) for j in range(n)]
            for k in labels:
                if k[0] == "p":
                    delta[k] = -credits[k[1]] - credits[k[2]]
                elif k[0] == "y":
                    delta[k] -= credits[k[1]]
            w1 = {k: w.get(k, 0)+delta.get(k, 0) for k in labels}
            assert max(map(abs, w1.values())) <= 24
            a = [value(w, v) for v in rows]
            b = [value(w1, v) for v in rows]
            assert b[p]-a[p] == 3 and all(b[j] <= a[j] for j in range(len(a)) if j != p)
            assert max(y+height(v) for y, v in zip(a, rows)) == 12*n
            assert max(y+height(v) for y, v in zip(b, rows)) == 12*n + 3
            for j, f in enumerate(shifts):
                gain = 0
                for i, (x, s, t) in enumerate(z):
                    other = z.copy()
                    other[i] = (1-x, s, t)
                    k = idx[state(other)]
                    gain += max(0, a[k]+f[k] - a[p]-f[p])
                assert max(u+y for u, y in zip(a, f)) >= a[p]+f[p]+gain
                if gain >= 3:
                    missed[j].add(word)
                    assert max(u+y for u, y in zip(b, f)) <= max(u+y for u, y in zip(a, f))
                checks += 1
        for gone in missed:
            for i in range(m):
                assert any(all(z in gone for z in words if z[i] == flag) for flag in FLAGS)
            # Signed test with the local quadratic penalty. The two
            # nonconstant monomials are already available products.
            for radius in (1, 2):
                prices = dict(w)
                constant = 3*radius
                for i, (x, s, t) in enumerate(z):
                    # X = f + e * actual_bit is one for the requested x
                    f, e = 1-x, 2*x-1
                    constant -= 3*(1 + f*(s+t-1))
                    prices["x", i] -= 3*e*(s+t-1)
                    for u, flag in enumerate((s, t)):
                        prices["y", 2*i+u, i] = prices.get(("y", 2*i+u, i), 0) - 3*f*(1-2*flag)
                        prices["z", i, u] = -3*e*(1-2*flag)
                # Spread integer constant via row equations.
                shares = [constant//n + int(j < constant % n) for j in range(n)]
                for key in labels:
                    if key[0] == "p":
                        prices[key] = shares[key[1]] + shares[key[2]]
                    elif key[0] == "y":
                        prices[key] = prices.get(key, 0) + shares[key[1]]
                assert max(map(abs, prices.values())) <= 24
                pert = [value(prices, v) for v in rows]
                assert max(y+height(v) for y, v in zip(pert, rows)) == 12*n + 3*radius
                for f in shifts:
                    lost = 0
                    for i, (x, s, t) in enumerate(z):
                        other = z.copy()
                        other[i] = (1-x, s, t)
                        k = idx[state(other)]
                        lost += min(3, max(0, a[k]+f[k]-a[p]-f[p]))
                    change = (max(u+y for u, y in zip(pert, f))
                              - max(u+y for u, y in zip(a, f)))
                    assert 3*(radius-2*m) <= change <= 3*radius-lost
                    signed += 1
    print("paired probes, Hamming and local quadratic", checks, signed)


def compare_winners(labels, records, cube):
    """Two bits on four rows. Compare all optimal images including multiplicity."""
    states = [v for _, v in records]
    decorated = [v for _, v in cube]
    rng = Random(540)
    pos = {k: j for j, k in enumerate(labels)}
    flags = [(pos["y", 2*i, i], pos["y", 2*i+1, i]) for i in range(2)]
    # A basis of actual configurations, with the other exit as reference.
    base = {("y", j, 1-j//2) for j in range(4)}
    ref = {j: ("y", j, 1-j//2) for j in range(4)}
    choices = {(): base}
    for key in labels:
        if key[0] == "y" and key not in base:
            choices[key] = base - {ref[key[1]]} | {key}
        if key[0] == "p":
            choices[key] = base - {ref[key[1]], ref[key[2]]} | {key}
        if key[0] == "x":
            choices[key] = base | {key}
        if key[0] == "z":
            _, i, b = key
            choices[key] = choices["y", 2*i+b, i] | {key, ("x", i)}
    assert len(choices) == len(labels)-4+1
    vectors = {k: tuple(int(a in active) for a in labels) for k, active in choices.items()}
    assert all(v in states for v in vectors.values())
    bonus = {k: [25*(2*t-1) for t in v] for k, v in vectors.items()}
    def dot(a, v):
        return sum(c*b for c, b in zip(a, v))
    def triple(v, i):
        return v[pos["z", i, 0]]*v[flags[i][1]]
    def winners(candidates):
        best = max(s for s, v in candidates)
        return best, Counter(v for s, v in candidates if s == best)
    ties = 0
    for trial in range(6):
        W = (0, 1, 1, 3, 12, 24)[trial]
        u = [rng.randint(-W, W) for key in labels]
        old_score = {v: dot(u, v) for v in states}
        measured = {}
        for key, vec in vectors.items():
            scored = [(old_score[v]+dot(bonus[key], v), v) for v in states]
            best, won = winners(scored)
            assert won == Counter([vec])
            measured[key] = best - dot(bonus[key], vec)
        prices = [measured.get(k, measured[()])-measured[()] for k in labels]
        for i, b in FLAGS:
            prices[pos["z", i, b]] -= prices[pos["x", i]]+prices[pos["y", 2*i+b, i]]
        assert all(measured[()]+dot(prices, v) == old_score[v] for v in states)
        for d in product((-12, 0, 12), repeat=2):
            score = lambda v: dot(u, v) + sum(d[i]*triple(v, i) for i in range(2))
            best, won = winners([(score(v), v) for v in states])
            ties += len(won) > 1
            # Three constant centers cover two flags. Take the union of
            # winners of the calls attaining the largest score.
            calls = []
            for center in FLAGS[:3]:
                tab = []
                for v in states:
                    loss = 0
                    for i, (a, b) in enumerate(flags):
                        if (v[a], v[b]) == center and (v[i]+v[a]+v[b]) % 2 == (d[i] > 0):
                            loss += abs(d[i])
                    tab.append((score(v)-loss, v))
                calls.append(winners(tab))
            assert max(h for h, _ in calls) == best
            assert {v for h, group in calls if h == best for v in group} == set(won)
            positive, group = winners([(score(v), v) for v in decorated])
            correction = sum(max(0, c) for c in u[:2])
            assert positive - correction == best
            assert group == Counter((v[0]+w[0], v[1]+w[1], *v[2:])
                                    for v in won for w in FLAGS if dot(u[:2], w) == correction)
    print("signed basis replays, winner tests, ties", 6, 54, ties)


if __name__ == "__main__":
    labels, records, cube = spans()
    test_calls(labels, records)
    compare_winners(labels, records, cube)
    box_checks()
