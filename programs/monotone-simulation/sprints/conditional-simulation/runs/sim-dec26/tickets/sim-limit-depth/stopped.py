"""Exact checks for stopped Bernoulli reads and restarting with stored answers."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt


def root_lower(n):
    # Rational lower bound on sqrt(n), used on the right side of the check.
    return F(isqrt(n << 96), 1 << 48)


@cache
def full(stop):
    if stop == 0:
        return ((),)
    smaller = full(stop-1)
    return ((),) + tuple(product(smaller, repeat=2))


def leaves(tree, p, t=0, z=F(0), mass=F(1)):
    if not tree:
        yield t, z, mass
    else:
        for b, side in enumerate(tree):
            yield from leaves(side, p, t+1, z+b-p, mass*(p if b else 1-p))


biases = (F(1, 8), F(5, 32), F(3, 16), F(1, 4), F(1, 2), F(7, 8))


def check_stop():
    tested = 0
    for tree, p in product(full(4), biases):
        Z = time = weight = second = count = 0
        for t, z, m in leaves(tree, p):
            Z += abs(z)*m
            second += z*z*m
            time += root_lower(t)*m
            count += t*m
            weight += m
        assert weight == 1
        assert second == p*(1-p)*count
        assert 4*Z <= 3*time
        tested += 1
    return tested


def transcript(x):
    a, b, c, d, e = x
    s = (a or b) and (c or d) or e
    t = (b or c or 1-s) and (d or e) or (a and c)
    u = (c or d) and (a or b or 1-t) or (e and (1-s))
    return s, t, u


def answer(x):
    s, t, u = transcript(x)
    return (s and (1-t)) or (x[1] and (1-u)) or (x[2] and x[3])


@cache
def completions(rho):
    return tuple(product(*[(0, 1) if v < 0 else (v,) for v in rho]))


@cache
def label(rho):
    values = {transcript(x) for x in completions(rho)}
    return values.pop() if len(values) == 1 else None


def read(rho, x, cap):
    # First try the decreasing index order. If unresolved, simulate
    # the increasing order on the original subcube from its own root.
    # A repeated read is answered from memory without a new query.
    first = list(rho)
    queried = set()
    for i in reversed(range(5)):
        if label(tuple(first)) is not None or len(queried) == cap:
            break
        if first[i] < 0:
            queried.add(i)
            first[i] = x[i]
    if label(tuple(first)) is not None:
        assert label(tuple(first)) == transcript(x)
        return queried, False, 0
    assert len(queried) == cap
    second = list(rho)
    repeated = 0
    for i in range(5):
        if label(tuple(second)) is not None:
            break
        if second[i] < 0:
            repeated += int(i in queried)
            queried.add(i)
            second[i] = x[i]
    assert label(tuple(second)) == transcript(x)
    return queried, True, repeated


def setbit(x, i, b):
    return x[:i]+(b,)+x[i+1:]


def restart():
    cases = restarted = repeats = toggles = laws = 0
    for rho, cap in product(product((-1, 0, 1), repeat=5), (1, 2, 4)):
        live = [i for i, v in enumerate(rho) if v < 0]
        calls = {}
        for x in completions(rho):
            Q, use, saved = read(rho, x, cap)
            calls[x] = Q
            cases += 1
            restarted += int(use)
            repeats += saved
        for x, Q in calls.items():
            for i in live:
                y = setbit(x, i, 1-x[i])
                assert (i in Q) == (i in calls[y])
                assert transcript(x) == transcript(y) or i in Q
                toggles += 1
        for p in biases:
            score = change = absolute = cost = 0
            for x, Q in calls.items():
                j = sum(x[i] for i in live)
                m = p**j*(1-p)**(len(live)-j)
                z = sum((x[i]-p for i in Q), F(0))
                score += m*answer(x)*z
                change += m*sum(answer(setbit(x, i, 1))-answer(setbit(x, i, 0))
                                for i in Q)
                absolute += m*abs(z)
                cost += m*root_lower(len(Q))
            assert score == p*(1-p)*change
            assert 4*absolute <= 3*cost
            laws += 1
    assert restarted and repeats
    return cases, restarted, repeats, toggles, laws


if __name__ == '__main__':
    print("stopping trees with biases", check_stop())
    print("paths, restarts, reused reads, toggles, conditional identities", *restart())
