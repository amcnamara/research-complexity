"""Check the stationary calculation in flow.md on complete output rules."""
from collections import Counter
from itertools import product


def inspect(alphabet, weights, rule, n):
    D = len(alphabet)
    outgoing = Counter()
    incoming = Counter()
    for w in product(alphabet, repeat=n):
        vector = Counter(weights)
        for b in w:
            result = Counter()
            for s, value in vector.items():
                for a in alphabet:
                    y, t = rule(s, a)
                    if y == b:
                        result[t] += value
            vector = result
        assert sum(vector.values()) == sum(weights.values())
        for s, value in vector.items():
            outgoing[s, w] += value
            y, t = rule(s, w[0])
            incoming[t, w[1:]+(y,)] += value
    assert sum(outgoing.values()) == sum(weights.values())*D**n
    return outgoing-incoming, incoming-outgoing


def four(s, a):
    b = (a-int(s == 2)) % 4
    return b, b or s


def last(s, a):
    return a, a


def check():
    for n in range(1, 10):
        assert inspect(range(2), {0: 1, 1: 1}, last, n) == ({}, {})
    for n in range(1, 8):
        excess, shortage = inspect(range(4), {1: 1, 2: 1, 3: 1}, four, n)
        z = (0,)*(n-1)
        assert excess == {(2, z+(2,)): 3, (2, z+(0,)): 1}
        assert shortage == {(1, z+(1,)): 3, (3, z+(3,)): 1}
        print(n, sum(excess.values()), sum(shortage.values()))


if __name__ == "__main__":
    check()
