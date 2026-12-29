"""Count only the two explicit controls from sources.md."""
from collections import Counter
from itertools import product


def verify():
    # Permissive gate. Name 3 is isolated.
    s = (2, 1, 2, 0)
    p = (0, 1, 0, 0)
    assert p[0] == p[s[0]] == 0 != s[0]
    f = {x for x in range(4) if p[s[x]] != x}
    r = {x for x in range(1, 4) if s[p[x]] != x}
    assert f | r == {2, 3} and f ^ r == {2}
    for d in range(1, 9):
        m = 2**d
        replies = set(product((2, 3), repeat=d))
        certs = {(1, w+w+w) for w in replies}
        s = list(range(4*m))
        p = s.copy()
        for x in range(0, m+1, 2):
            s[x], p[x+1] = x+1, x
        assert p[0] == p[s[0]] == 0 != s[0]
        ends = {x for x in range(1, 4*m) if (p[s[x]] == x) != (s[p[x]] == x)}
        assert ends == set(range(1, m+2)) and max(ends) < 2*m
        seen = Counter()
        for v in ends:
            w = tuple(2 + ((v-1) >> i & 1) for i in range(d))
            seen[1, w+w+w] += 1
        assert set(seen) == certs
        assert Counter(seen.values()) == {1: m-1, 2: 1}
    print("One necessary duplicate attained for 1 through 8 keys")


if __name__ == "__main__":
    verify()
