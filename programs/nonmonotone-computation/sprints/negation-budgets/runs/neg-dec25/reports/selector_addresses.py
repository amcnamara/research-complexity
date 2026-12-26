"""Check only the address schedule on a chain of distinct permutation labels."""
from math import comb


def check(n):
    d = (n - 1) ** 2
    r = 1 << (d.bit_length() - 1)
    t = 2 * r - 1 - d
    p = 0
    while comb(p, p // 2) < n * n:
        p += 1
    lower, upper = max(p, t + 2), 2 + max(t, p)
    assert lower <= upper <= lower + 2
    if n >= 5 and r == d:
        assert lower == upper == d + 1
    graph = enabled = 0
    trace = [(graph, enabled)]
    for i in range(r):
        graph += 1
        trace.append((graph, enabled))
        if i == r - 1:
            break
        if i < t:
            enabled += 1
        else:
            graph += 1
        trace.append((graph, enabled))
    assert (graph, enabled) == (d, t)
    # Distinct labels represent incomparable equal-weight words.
    # A term for that label fires at its recorded prefix length and above.
    terms = dict(trace[::2])
    assert len(terms) == r
    out = [terms.get(g, t + 1) <= a for g, a in trace]
    assert out == [True, False] * r
    assert sum(x > y for x, y in zip(out, out[1:])) == r


if __name__ == "__main__":
    for side in range(3, 130):
        check(side)
    print("Alternating address schedules passed for sides 3 through 129.")
