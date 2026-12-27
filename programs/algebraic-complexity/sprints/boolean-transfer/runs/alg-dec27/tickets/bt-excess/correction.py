"""Exact finite checks of correction.md. Run with python3 -B correction.py."""
from collections import Counter
from itertools import combinations, product
from math import comb


# Ordinary coefficient dictionaries indexed by sorted tuples of variable labels.
# Keep noncommuting marked words and flag subsets as separate outer keys.
p = 2
ONE = {(): 1}


def add(a, b):
    c = a.copy()
    for k, v in b.items():
        c[k] = (c.get(k, 0) + v) % p
        if not c[k]:
            del c[k]
    return c


def mul(a, b):
    c = Counter()
    for u, x in a.items():
        for v, y in b.items():
            c[tuple(sorted(u + v))] += x*y
    return {k: w % p for k, w in c.items() if w % p}


def scale(a, c):
    return mul(a, {(): c})


def power(a, j):
    b = ONE
    for _ in range(j):
        b = mul(b, a)
    return b


def var(i):
    return {(i,): 1}


def weight(i, j):
    x = var(i)
    y = add(ONE, scale(x, -1))
    return add(mul(x, power(y, j)), mul(y, power(scale(x, -1), j)))


def hasse(poly, t):
    """Expand monomials with ordinary binomial coefficients, ignoring word order."""
    answer = {}
    for key, c in poly.items():
        m = Counter(key)
        for js in product(*(range(b+1) for b in m.values())):
            if sum(js) != t:
                continue
            term = {(): c}
            for (i, b), j in zip(m.items(), js):
                term = mul(term, scale(mul({(i,)*(b-j): 1}, weight(i, j)), comb(b, j)))
            answer = add(answer, term)
    return answer


def accumulate(out, k, value):
    out[k] = add(out.get(k, {}), value)
    if not out[k]:
        del out[k]


def words(dag, limit):
    """Upper triangular evaluation. Key w denotes the consecutive shifts w."""
    data = []
    for op, *args in dag:
        if op == "x":
            i, = args
            out = {(): var(i)}
            if limit:
                out[(i,)] = ONE
        elif op == "c":
            out = {(): scale(ONE, args[0])}
        else:
            a, b = (data[i] for i in args)
            if op in "+-":
                out = a.copy()
                for w, val in b.items():
                    accumulate(out, w, scale(val, 1 if op == "+" else -1))
            else:
                assert op == "*"
                out = {}
                for w, v in a.items():
                    for u, z in b.items():
                        if len(w)+len(u) <= limit:
                            accumulate(out, w+u, mul(v, z))
        data.append(out)
    return data[-1]


def factor(n, t):
    """Expand the flag formula F, retaining all subsets of degree at most t."""
    out = {frozenset(): ONE}
    for i in range(n):
        x = var(i)
        y = add(ONE, scale(x, -1))
        old, out = out, {}
        for prev, a in old.items():
            for sign, leading, base in ((1, x, y), (-1, y, scale(x, -1))):
                for j in range(t-len(prev)+1):
                    value = mul(a, mul(leading, power(base, j)))
                    for js in combinations(range(t), j):
                        key = prev.union((u, i, sign) for u in js)
                        accumulate(out, key, value)
    return out


def match(data, n, t, take_component=True):
    table = factor(n, t)
    out = {}
    for w, c in data.items():
        if len(w) != t:
            continue
        for signs in product((-1, 1), repeat=t):
            a = frozenset((j, i, signs[j]) for j, i in enumerate(w))
            if take_component:
                out = add(out, mul(c, table.get(a, {})))
            else:
                for b, v in table.items():
                    if len(a | b) == t:
                        out = add(out, mul(c, v))
    return out


def core_tests():
    total = supports = 0
    for beta in product(range(6), repeat=3):
        key = tuple(i for i, m in enumerate(beta) for _ in range(m))
        target = tuple(sorted(set(key)))
        out = {}
        for t in range(sum(beta)+1):
            layer = hasse({key: 1}, t)
            assert all(set(k) == set(key) and len(k) <= len(key) for k in layer)
            out = add(out, layer)
            if t >= 2*(len(key)-len(target)):
                assert out == {target: 1}
                supports += 1
            total += 1
    return total, supports


def flag_tests():
    x, y = ("x", 0), ("x", 1)
    gates = [x, y, ("+", 0, 1), ("*", 2, 2), ("*", 3, 2), ("-", 4, 0)]
    # A commutator has distinct marked words but formal commutative value zero.
    comm = [x, y, ("*", 0, 1), ("*", 1, 0), ("-", 2, 3)]
    # Powers cancel only at the output.
    high = [x] + [("*", i, i) for i in range(7)] + [("*", 6, 6), ("-", 7, 8), ("+", 9, 0)]
    count = 0
    for dag, n, top in ((gates, 2, 4), (comm, 2, 3), (high, 1, 4)):
        data = words(dag, top)
        poly = data.get((), {})
        if dag is comm:
            assert not poly and (0, 1) in data and (1, 0) in data
        if dag is high:
            assert poly == var(0)
        for t in range(top+1):
            assert match(data, n, t) == hasse(poly, t)
            count += 1
    return count


def controls():
    assert p == 2
    # Equal operands produce both marked orders, including when the sum vanishes.
    data = words([("x", 0), ("x", 1), ("+", 0, 1), ("*", 2, 2)], 2)
    assert (0, 1) in data and (1, 0) in data and (1,) not in data
    # A repeated identifier can use all 2h marks.
    assert hasse({(0, 0, 1, 1): 1}, 4)[(0, 1)] == 1
    assert all((0, 1) not in hasse({(0, 0, 1, 1): 1}, j) for j in range(4))
    assert hasse({(0,)*128: 1}, 128) == add(var(0), {(0,)*128: 1})
    # At most one of 0..3 is enabled. Slot two has only variable 4.
    poly = {(0, 4): 1, (0, 1, 2, 3): 1}
    assert hasse(poly, 0) == poly and all(not hasse(poly, t) for t in range(1, 5))
    assert {k: c for k, c in poly.items() if len(k) == 2 and 4 in k} == {(0, 4): 1}
    # Single slot touched by four distinct variables can survive even at degree d.
    slots = {0: 0, 1: 0, 2: 0, 3: 0, 4: 1, 5: 2, 6: 3}
    poly = {(0, 4, 5, 6): 1, (0, 1, 2, 3): 1}
    assert {k for k in poly if len({slots[i] for i in k}) == 4} == {(0, 4, 5, 6)}
    # The two sign choices duplicate a strict subset in characteristic two, so
    # omitting F's homogeneous extraction happens to work there (see odd control).
    assert match({(0,): ONE}, 1, 1, False) == {}


if __name__ == "__main__":
    for p in (2, 3, 5):
        print("field", p, "layers and saturated prefixes", core_tests(), "flag layers", flag_tests())
        if p == 2:
            controls()
        else:
            assert match({(0,): ONE}, 1, 1) == {}
            assert match({(0,): ONE}, 1, 1, False) == {(): 2}
    print("controls passed")
