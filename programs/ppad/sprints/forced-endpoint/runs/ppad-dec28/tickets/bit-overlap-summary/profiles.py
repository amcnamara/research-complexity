"""Test prefix queries using only table types, the word and full membership."""
from functools import cache
from itertools import product
from random import Random
from controls import D, FREE


def path_types(parent, rules):
    result = []
    for p, rule in zip(parent, rules, strict=True):
        result.append(((rule[0],) if p is None else result[p]) + (() if p is None else (rule,)))
    return tuple(result)


@cache
def options(t):
    if len(t) == 1:
        return FREE[t[0]]
    return set.union(*(FREE[t[-1][a]] for a in options(t[:-1])))


@cache
def paths(t):
    if len(t) == 1:
        return {c: (c,) for c in FREE[t[0]]}
    return {c: v+(c,) for a, v in paths(t[:-1]).items() for c in FREE[t[-1][a]]}


def joint(t, bits):
    if len(t) == 1:
        rows = [((), options(t))]
    else:
        rows = [(v, FREE[t[-1][a]]) for a, v in paths(t[:-1]).items()]
    for path, allowed in rows:
        if {bits[a] for a in allowed} == {0, 1}:
            return path, tuple(min(a for a in allowed if bits[a] == b) for b in (0, 1))
    raise AssertionError("nonconstant test with no coavailable pair")


@cache
def context(types, tau, c):
    sigma = tau[:-1]
    bits = {a: int(c in FREE[tau[-1][a]]) for a in options(sigma)}
    if len(set(bits.values())) == 1:
        return next(iter(bits.values()))
    path, pair = joint(sigma, bits)
    possible = {}
    for t in sorted(set(types), key=len):
        if t == sigma:
            possible[t] = pair
        elif len(t) < len(sigma) and t == sigma[:len(t)]:
            possible[t] = (path[len(t)-1],)
        else:
            allowed = (options(t) if len(t) == 1 else
                       set.intersection(*(FREE[t[-1][d]] for d in possible[t[:-1]])))
            a = min(allowed)
            possible[t] = (a, c) if t == tau else (a,)
        assert set(possible[t]) <= options(t)
    return bits, possible


def test_prefix(types, v, ask):
    # No addresses are used here. v is the proposed initial part.
    if any(c not in options(types[i]) for i, c in enumerate(v)):
        return False
    for tau, c in set(zip(types, v)):
        if len(tau) == 1:
            continue
        data = context(types, tau, c)
        if data == 0:
            return False
        if data == 1:
            continue
        bits, possible = data
        question = []
        for i, t in enumerate(types):
            if t == tau[:-1] and i < len(v):
                a = possible[t][bits[v[i]]]
            elif t == tau and i < len(v) and v[i] == c:
                a = c
            else:
                a = possible[t][0]
            question.append(a)
        if not ask(question):
            return False
    return True


def check(parent, rules, cases):
    types = path_types(parent, rules)
    assert all(set(paths(t)) == options(t) for t in types)

    def legal(v):
        return all(c in FREE[rules[i][v[parent[i]] if parent[i] is not None else 0]]
                   for i, c in enumerate(v))

    calls = 0

    def role(v):
        nonlocal calls
        calls += 1
        assert len(v) == len(types)
        return legal(v)

    count = 0
    for v in cases:
        assert test_prefix(types, v, role) == legal(v)
        count += 1
    return count, calls


if __name__ == "__main__":
    n, seen, calls = 0, 0, 0
    A = (0, 1, 2, 0, 1)
    B = (2, 1, 0, 2, 0)
    C = (3, 2, 1, 2, 0)
    # The same types can hide any of the four choices of parents for the
    # two children. Interchange and repetition are both included.
    for e, a, b, d in product(range(4), range(2), range(2), (2, 3)):
        par = (None, None, a, b, d, 4)
        rules = [(e,)*5]*2 + [A, A, B, C]
        u, w = check(par, rules, (v for k in range(7) for v in product(D, repeat=k)))
        n, seen, calls = n+1, seen+u, calls+w
    # Include interleaved roots, deeper chains, and arbitrary row tables.
    rng = Random(3651)
    for _ in range(64):
        par = tuple(rng.choice([None]+list(range(i))) for i in range(10))
        rules = [tuple(rng.randrange(4) for _ in D) for _ in par]
        u, w = check(par, rules, (tuple(rng.choice(D) for _ in range(rng.randrange(11)))
                                  for _ in range(256)))
        n, seen, calls = n+1, seen+u, calls+w
    print("forests, prefixes, full questions", n, seen, calls)
