"""Direct gate replay over all four-bit continuations, with guards packed in columns."""

from collections import Counter
from itertools import combinations, permutations, product

from table import EDGES, REQUESTS, R, rules


def nine():
    draws = []
    for i, j in [(1, 2), (2, 3), (3, 1)]:
        for c, d, a in [(0, i, j), (j, i, 0)]:
            b, = R - {a, c, d}
            draws.append(rules((a, b, c, d))["tournament"])
    for c in (1, 2, 3):
        b, d = sorted(R - {0, c})
        draws.append(rules((0, b, c, d))["both"])
    for req in REQUESTS:
        for sign in (0, 1):
            assert sum(req not in row[sign] for row in draws) == 1
    return draws


def bit(i):
    return 1 << i


WORDS = range(16)
ALL = (1 << 16) - 1
VAR = tuple(sum(bit(x) for x in WORDS if x & bit(i)) for i in R)
COVERS = [(x, x | bit(i)) for x in WORDS for i in R if not x & bit(i)]
POS = [a for a in range(ALL + 1)
       if all(not a & bit(x) or a & bit(y) for x, y in COVERS)]
COLUMN = [sum(bit(i) for i, g in enumerate(POS) if g & bit(x)) for x in WORDS]


def columns(a, d):
    universe = bit(len(POS)) - 1
    answer = [universe if a & bit(x) else universe ^ COLUMN[x] if d & bit(x) else 0
              for x in WORDS]
    legal = universe
    for x, y in COVERS:
        legal &= ~(answer[x] & ~answer[y])
    return legal


def freeze(t, insert):
    def one(u, i):
        if insert:
            v = u & VAR[i]
            return v | v >> bit(i)
        v = u & ~VAR[i]
        return v | v << bit(i)

    single = [one(t, i) for i in R]
    double = [[one(single[i], j) for j in R] for i in R]
    return single, double


def encode(pos):
    # For each marked assignment, independently turn on the two products in (2).
    terms = [[] for _ in R]
    for e in EDGES:
        for i in e:
            j, = e - {i}
            add = []
            for k in R - e:
                l, = R - e - {k}
                first = VAR[k] if pos.get((e, frozenset({k}))) == i else 0
                second = VAR[l] if pos.get((e, R - e)) == i else 0
                add.append((k, first | second))
            terms[i].append((j, *add))
    return terms


def vector(ac, dc, terms):
    a, aa = ac
    d, dd = dc
    result = []
    for i, incident in enumerate(terms):
        u = 0
        for j, (k, v), (l, w) in incident:
            u |= aa[i][j] & (dd[i][k] | v) & (dd[i][l] | w)
        result.append(a[i] | (d[i] & u))
    return result


def check_cube():
    assert len(POS) == 168
    positive = set(POS)
    samples = nine()
    sample_terms = [encode(p) for p, _ in samples]
    plan = rules((0, 1, 2, 3))
    favor = encode(plan["positive"][0])
    oppose = encode(plan["negative"][0])
    up = {a: freeze(a, True) for a in POS}
    down = {d: freeze(d, False) for d in POS}
    pairs = [(i, j, bit(i), bit(j)) for i, j in combinations(R, 2)]
    count = [0] * 5
    for a, d in product(POS, repeat=2):
        if a & ~d:
            continue
        guards = columns(a, d)
        count[0] += 1
        count[1] += guards.bit_count()
        draws = [vector(up[a], down[d], terms) for terms in sample_terms]
        yes = vector(up[a], down[d], favor)
        no = vector(up[a], down[d], oppose)
        assert all(t in positive for row in draws + [yes, no] for t in row)
        assert all(not lo & ~hi for lo, hi in zip(no, yes))
        for x in WORDS:
            z = bit(x)
            if not z & (a ^ d):
                continue
            for i, j, u, v in pairs:
                base = x & ~(u | v)
                failed = 0
                for row in draws:
                    y = base | (0 if row[i] & z else u) | (0 if row[j] & z else v)
                    bad = guards & (COLUMN[x] ^ COLUMN[y])
                    assert not bad & failed
                    failed |= bad
                # The guard at x selects the correct prediction for these two checks.
                for row, color in ((yes, ~COLUMN[x]), (no, COLUMN[x])):
                    y = base | (0 if row[i] & z else u) | (0 if row[j] & z else v)
                    assert not guards & color & (COLUMN[x] ^ COLUMN[y])
                count[2] += guards.bit_count()
                count[3] += failed.bit_count()
                count[4] += (failed & COLUMN[x]).bit_count()
    print("Cofactor pairs, compatible triples, pivot/pair tests, tight tests, tight high tests")
    print(*count)
    assert count[0:2] == [7581, 571684]
    assert 0 < count[4] < count[3] < count[2]


def score():
    positions = [(k, i) for k in R for i in R if k != i]
    tight = 0
    for word in range(4096):
        b = {ki: bool(word & bit(r)) for r, ki in enumerate(positions)}
        terms = [b[k, i] or b[k, j] for k in R for i, j in combinations(R - {k}, 2)]
        s = sum(terms)
        r = sum(b[i, j] and b[j, i] for i, j in combinations(R, 2))
        assert s <= 10 + r
        u, w = terms[0], True
        for t in terms[1:]:
            u, w = u and t, u or (w and t)
        assert u == (s >= 12) and w == (s >= 11)
        assert 2 - u - w <= 12 - s and u + w <= r
        tight += s == 10 + r
    print(f"4096 scores checked, {tight} with equality in (9)")


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] += u*v
    return r


def majority():
    # Substitute (1+v)/2 into the binomial tail and compare integer coefficients.
    n = [0] * 8
    for j, c in enumerate((35, 21, 7, 1), 4):
        term = [c]
        for k in range(7):
            term = mul(term, [1, 1 if k < j else -1])
        n = [a + b for a, b in zip(n, term)]
    n[0] -= 64
    factor = [35, 0, -35, 0, 21, 0, -5]
    assert n == [0] + [4*c for c in factor]
    lhs = mul([1, 1], factor)
    lhs[0] -= 32
    assert lhs == mul([1, -1], [3, 38, 3, -32, -11, 10, 5])
    print("Majority polynomial and nonnegative factorization agree")


def asymmetric():
    # First verify the two switches in (17), including the implied negative choices.
    names = {(0, 1): "tournament", (1, 0): "both", (1, 1): "positive", (0, 0): "negative"}
    errors = Counter()
    for order in permutations(R):
        plans = rules(order)
        for (y, z), name in names.items():
            for e, label in REQUESTS:
                singleton = len(label) == 1
                for sign in (0, 1):
                    complete = (y if singleton else z) if sign == 0 else not (z if singleton else y)
                    source = "positive" if complete == (sign == 0) else "negative"
                    assert plans[name][sign].get((e, label)) == plans[source][sign].get((e, label))
        # Then evaluate (20) at both predictor values on all 16 tag inputs.
        gate = {}
        for t, y in product(WORDS, (0, 1)):
            v = [bool(t & bit(j)) for j in order]
            output = [False] * 4
            for i, j in enumerate(order):
                if i < 2:
                    output[j] = v[i-1] or (v[(i+2) % 4] and (v[i+1] or y))
                else:
                    output[j] = v[i-1] or v[i-2]
            gate[t, y] = sum(bit(j) for j in R if output[j])
            if t.bit_count() in (1, 2):
                for e, g in product(EDGES, (0, 1)):
                    mask = sum(bit(j) for j in e)
                    r = t & ~mask | mask & ~gate[t, y]
                    new = r.bit_count() >= 3 or (g and r != 0)
                    errors[t, y, e, g] += int(new != g)
        assert all(not gate[t, y] & ~gate[s, y] for t, s in COVERS for y in (0, 1))
        assert all(not gate[t, 0] & ~gate[t, 1] for t in WORDS)
    for (t, y, e, g), count in errors.items():
        want = 0
        if not g and not y and t.bit_count() == 1 and all(not t & bit(j) for j in e):
            want = 4
        if g and y and t == sum(bit(j) for j in e):
            want = 8
        assert count == want
    print(f"Both switches verified, {len(errors)} conditional tag tests over 24 permutations")


if __name__ == "__main__":
    asymmetric()
    majority()
    score()
    check_cube()
