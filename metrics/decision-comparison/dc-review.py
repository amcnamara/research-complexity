"""Exact independent checks of finite report simulation. Run with assertions."""
from fractions import Fraction as Q
from itertools import product


def events(k):
    return [tuple(i for i, flag in enumerate(bits) if flag)
            for bits in product(range(2), repeat=k)]


def mix(p, rows):
    assert len(p) == len(rows) and min(p) >= 0 and sum(p) == 1
    return tuple(sum(w * x for w, x in zip(p, col)) for col in zip(*rows))


def tv(p, q, questions):
    assert len(p) == len(q) and min(p + q) >= 0 and sum(p) == sum(q) == 1
    delta = tuple(x - y for x, y in zip(p, q))
    error = max(abs(sum(delta[i] for i in t)) for t in questions)
    assert error == sum(map(abs, delta)) * Q(1, 2)
    return error


def singleton_check(k, bound):
    questions = events(k)
    # Rows indexed by sets of yes answers, including the empty set.
    bit = [tuple(int(i in s) for i in range(k)) for s in questions]
    report = [tuple(Q(x, len(s)) if s else Q(1, k) for x in row)
              for s, row in zip(questions, bit)]
    atoms = []
    errors = []
    for s in questions[1:]:
        weight = Q(1, len(s))
        law = tuple(weight * (t == s) + (1 - weight) * (not t)
                    for t in questions)
        target = mix(law, bit)
        actual = mix(law, report)
        error = tv(target, actual, questions)
        assert error == (1 - weight) * (1 - Q(len(s), k))
        atoms.append(law)
        errors.append(error)
    assert max(errors) == bound
    assert all((e == bound) == (len(s) == 2)
               for s, e in zip(questions[1:], errors))
    # Genuine mixtures include duplicate, disjoint and intersecting supports.
    for a, b in product(atoms, repeat=2):
        law = mix((Q(2, 5), Q(3, 5)), [a, b])
        weights = tuple(len(s) * p for s, p in zip(questions, law) if s)
        assert mix(weights, atoms) == law
        error = tv(mix(law, bit), mix(law, report), questions)
        assert error <= mix(weights, [(e,) for e in errors])[0] <= bound
        if error == bound:
            assert a == b
    return len(atoms)


def erasure_check(k):
    questions = events(k)
    states = range(k)
    r = Q(1, k - 1)
    a = [tuple(r * (i == j) for j in states) + (1 - r,) for i in states]
    b = [tuple(r * (i != j) for j in states) for i in states]
    # Solve for the common blank probability from the minimum target mass.
    for t in questions:
        masses = [sum(row[j] for j in t) for row in b]
        offset = min(min(masses), 1 - r)
        f = tuple((x - offset) / r for x in masses) + (offset / (1 - r),)
        assert min(f) >= 0 and max(f) <= 1
        assert [mix(row, [(x,) for x in f])[0] for row in a] == masses
    # Trace is linear. Enumerate every deterministic observation-to-report map.
    def trace(rule):
        return sum(row[y] for i, row in enumerate(a)
                   for y, j in enumerate(rule) if i == j)
    assert min(map(trace, product(states, repeat=k+1))) == 1 - r
    common = b + [(Q(1, k),) * k]
    for row, target in zip(a, b):
        assert tv(mix(row, common), target, questions) == Q(1, 6)
        # Invalid relaxation: a different rule in each state gives zero.
        assert tv(mix(row, [target] * len(row)), target, questions) == 0
    # Identical observations and distinct point targets cannot pass the
    # singleton test. Allowing state-specific answers would admit them.
    points = [tuple(int(i == j) for j in states) for i in states]
    assert len({row[0] for row in points}) == 2
    u = (Q(1, k),) * k
    assert max(tv(u, p, questions) for p in points) == 1 - Q(1, k)


def four_reports():
    questions = events(4)
    pairs = [t for t in questions if len(t) == 2]
    rows = {}
    for bits in product(range(2), repeat=6):
        pair = dict(zip(pairs, bits))
        if any(pair[u] + pair[v] != 1 for u, v in product(pairs, repeat=2)
               if set(u).isdisjoint(v)):
            continue
        degree = [sum(pair[e] for e in pairs if i in e) for i in range(4)]
        for i, j in pairs:
            assert degree[i] + degree[j] == 2 + 2 * pair[i, j]
        for marked in questions:
            s = len(marked)
            a = [int(i in marked) for i in range(4)]
            w = [4 * x + d - s for x, d in zip(a, degree)]
            loss = sum(max(-v, 0) for v in w)
            assert sum(w) == 6 and loss <= s
            proportional = tuple(Q(max(v, 0), 6 + loss) for v in w)
            r = [s + Q(loss, s) if x else min(s, d) for x, d in zip(a, degree)]
            marked_only = tuple((Q(4*x + d) - z) / 6
                                for x, d, z in zip(a, degree, r))
            for rule in (proportional, marked_only):
                assert min(rule) >= 0 and sum(rule) == 1
                delta = [6 * x - v for x, v in zip(rule, w)]
                assert max(abs(sum(delta[i] for i in t)) for t in questions) == loss
            rows[marked, bits] = (w, proportional, marked_only)
    assert len(rows) == 128

    # Join deterministic point targets and all four erasure rows using the
    # same two reporting matrices. On blanks mix uniformly over pair patterns.
    blank = [key for key in rows if not key[0]]
    assert len(blank) == 8
    laws = []
    for i in range(4):
        star = tuple(int(i in e) for e in pairs)
        triangle = tuple(1 - x for x in star)
        misses = tuple(j for j in range(4) if j != i)
        point = ((i,), star)
        reveal = (misses, triangle)
        laws.append(tuple(Q(key == point) for key in rows))
        laws.append(tuple(Q(key == reveal, 3) + Q(key in blank, 12) for key in rows))
    def replay(law):
        target = mix(law, [tuple(int(i in a) for i in range(4)) for a, _ in rows])
        pair_means = mix(law, [bits for _, bits in rows])
        assert pair_means == tuple(target[i] + target[j] for i, j in pairs)
        assert mix(law, [row[0] for row in rows.values()]) == tuple(6*x for x in target)
        return [tv(target, mix(law, [row[j] for row in rows.values()]), questions)
                for j in (1, 2)]
    for i, law in enumerate(laws):
        assert replay(law) == [Q(i % 2, 6)] * 2
    for a, b in product(laws, repeat=2):
        assert max(replay(mix((Q(2, 7), Q(5, 7)), [a, b]))) <= Q(1, 6)
    print("k=4  patterns=128  events=16  rules=2  states=8  mixtures=64  sharp=1/6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    for k, bound in [(3, Q(1, 6)), (4, Q(1, 4))]:
        count = singleton_check(k, bound)
        erasure_check(k)
        print(f"k={k}  atoms={count}  mixtures={count**2}  "
              f"maps={k**(k+1)}  lower=1/6  upper={bound}")
    four_reports()
