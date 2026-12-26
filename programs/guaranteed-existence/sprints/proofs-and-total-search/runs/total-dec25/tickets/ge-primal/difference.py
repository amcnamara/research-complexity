"""Expand the change under insertion recursively, with independent sign counts."""
from collections import Counter
from functools import cache

from verify import appendix, check, mixed, star


def change(old, x):
    """Triangle expansion for F(old+x) - F(old), on len(old)+1 labels."""
    n = len(old) + 1
    if n == 3:
        # F(old) is identically zero.
        for term in mixed(x, old[0], old[1:]):
            yield 1, term
        return
    r, a = old[:n // 2], old[n // 2:]
    for c, edges in change(r, x):
        yield c, star(a, x) | edges
    for i in a:
        for c, edges in change(r, i):
            yield -c, star(a, i) | {(x, i)} | edges
    for j in r:
        for c, edges in change([j] + a, x):
            yield c, star(r, j) | edges


def total(s):
    """Triangle expansion for F(s)."""
    n = len(s)
    if n < 4:
        yield from appendix(s)
        return
    r, b = s[:n // 2], s[n // 2:]
    yield from total(r)
    for i in b:
        for c, edges in change(r, i):
            yield c, star(b, i) | edges
    for j in r:
        for c, edges in total([j] + b):
            yield c, star(r, j) | edges


@cache
def counts(n):
    """Positive/negative in F, then positive/negative in its difference."""
    if n <= 2:
        return 0, 0, 0, 0
    if n == 3:
        return 2, 0, 2, 0
    a, b = (n+1)//2, n//2
    p, q, _, _ = counts(b)
    _, _, u, v = counts(b+1)
    r, s, w, z = counts(a+1)
    return (p + a*u + b*r, q + a*v + b*s,
            u + (a-1)*v + b*w, v + (a-1)*u + b*z)


def check_change(labels):
    *old, x = labels
    # Check merged counts independently of the counts for the parent.
    coeffs = Counter()
    for c, edges in change(old, x):
        assert {i for pair in edges for i in pair} == set(labels)
        assert len(edges) == len(labels)  # every difference term has full degree
        coeffs[edges] += c
    _, _, u, v = counts(len(labels))
    assert Counter(coeffs.values()) == Counter({1: u, -1: v})
    # Sum the difference and the previous F, a different expansion of 1
    # once the global stars are included. Their supports are disjoint.
    def telescoping(s):
        yield from change(s[:-1], s[-1])
        yield from total(s[:-1])

    p, q, _, _ = counts(len(old))
    # Put x last. The first old label is incident in both groups.
    check(labels, telescoping, (p + u, q + v), len(labels) <= 7)


if __name__ == "__main__":
    print("n positive negative mass delta_positive delta_negative")
    for n in range(3, 19):
        labels = list(range(n))
        check_change(labels)
        p, q, u, v = counts(n)
        print(n, *check(labels, total, (p, q), n <= 7), u, v)
