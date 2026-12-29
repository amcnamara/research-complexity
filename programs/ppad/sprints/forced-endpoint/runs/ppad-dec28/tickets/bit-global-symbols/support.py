"""Check the two reply regions and their exact whole-box counts."""
from itertools import product

from four import bounds


def repeat(w):
    return next(a for a in range(len(w)-1) if w.count(a) >= 2)


def address(w):
    return w[w[-1]]


def regions(n):
    digits = range(n)
    words = tuple(product(digits, repeat=n+1))
    avoiding = [tuple(b for b in digits if a != b) for a in digits]
    legal = {repeat: [], address: []}
    for z in words:
        outcomes = {repeat: set(), address: set()}
        for w in product(*(avoiding[b] for b in z)):
            for f in outcomes:
                outcomes[f].add(f(w))
            if all(len(s) == n for s in outcomes.values()):
                break
        assert outcomes[repeat] == {a for a in digits if z.count(a) <= n-1}
        assert outcomes[address] == {a for a in digits if any(
            j != z[-1] and z[j] != a for j in digits)}
        legal[repeat].append(0 in outcomes[repeat])
        legal[address].append(0 in outcomes[address])
    for f, possible in legal.items():
        holes = [z for z, ok in zip(words, possible, strict=True) if not ok]
        assert len(holes) == 1 + (n+1)*(n-1)
        for i in range(n+1):
            assert any(all(z[:i] + (t,) + z[i+1:] in holes for t in digits)
                       for z in holes)
        handled = sum(all(any(a == b for a, b in zip(z, w, strict=True))
                          for z in holes) for w in words)
        assert handled == n**(n+1) - 2*n*(n-1)**n
        print("Alphabet, rule, holes, handled:", n, f.__name__, len(holes), handled)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check")
    for size in (3, 4, 5):
        regions(size)
    threshold = (4**4 - 2*3**4)*4**4
    assert max(bounds(7, 21)) == 20192 < threshold == 24064
