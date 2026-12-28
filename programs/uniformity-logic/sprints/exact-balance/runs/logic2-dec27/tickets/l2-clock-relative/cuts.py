"""Finite certificates for the free edge and every inner column boundary.

Digits are 1 through 6. Carries are shifted by one to 0 through 3.
A missing left column is encoded by zero. Run with python3 -B cuts.py.
"""
from fractions import Fraction
from functools import cache
from itertools import product

DIGITS = range(1, 7)
CARRIES = range(4)
PAIR = {"D": (2, 1), "N": (1, 3)}
SIGNS = (-1, 1)


def factors(length, scale=1024):
    # At width w >= scale multiply each total by scale/w.
    # The real interval forgets the lattice and rounds the error out to 3.
    def walk(word, lo, hi):
        if len(word) == length:
            yield word
            return
        for tag, (p, q) in PAIR.items():
            a = max(scale, Fraction(p*lo-3, q))
            b = min(6*scale, Fraction(p*hi+3, q))
            if a <= b:
                yield from walk(word+tag, a, b)
    yield from walk("", scale, 6*scale)


def left_digits(edge):
    return (0,) if edge else DIGITS


@cache
def moves(state, tag):
    # Track signs of unfinished constant unit changes, all ending at this row.
    u, v, active = state
    p, q = PAIR[tag]
    targets = set()
    for x, y, c in product(left_digits(u == 0), DIGITS, CARRIES):
        a = c-p*u+q*x
        b = c+p*v-q*y
        if a not in CARRIES or b not in CARRIES:
            continue
        # Returning to zero makes a legal switch. Drop the original path.
        if any(c+p*e in CARRIES for e in active):
            continue
        live = tuple(e for e in SIGNS
                     if (not x or x+e in DIGITS) and y-e in DIGITS
                     and (c-q*e in CARRIES or
                          (e in active and c+(p-q)*e in CARRIES)))
        targets.add(((x, y, live), a, c, b))
    return targets


def frozen(word, edge=False):
    # Forward reachable states and backward trimming to full paths.
    layers = [{(u, v, ()) for u, v in product(left_digits(edge), DIGITS)}]
    for tag in word:
        layers.append({z[0] for state in layers[-1] for z in moves(state, tag)})
    edges = [None]*len(word)
    for i in reversed(range(len(word))):
        edges[i] = [(s, t, a, c, b) for s in layers[i]
                    for t, a, c, b in moves(s, word[i]) if t in layers[i+1]]
        layers[i] = {z[0] for z in edges[i]}
    return layers, edges


def separated(edges):
    # Two consecutive frozen seams would share both digits of the step
    # and the two carries on either side of their common column.
    for i, layer in enumerate(edges):
        first = {(s[0], t[0], a, c) for s, t, a, c, b in layer}
        second = {(s[1], t[1], c, b) for s, t, a, c, b in layer}
        if first.isdisjoint(second):
            return i
    return None


def rigid(layers, edges):
    def isolated(pts):
        for u, v in pts:
            if u == v:
                return False
            for e in SIGNS:
                alt = (u+e, v) if u < v else (u, v+e)
                if alt in pts:
                    return False
        return True

    for k in range(len(edges)-15+1):
        fixed = all(isolated({(u, v) for u, v, _ in layers[i]})
                    for i in range(k+1, k+15))
        constant = all((s[0] < s[1]) == (t[0] < t[1])
                       for i in range(k+1, k+14)
                       for s, t, *_ in edges[i])
        if fixed and constant:
            return k
    return None


def check():
    short = set(factors(15))
    long = set(factors(28))
    assert (len(short), len(long)) == (16, 29)
    for word in sorted(short):
        assert any(key in word for key in ("DDNDNDDNDN", "NDNDDNDNDD", "NDNDDNDDNDN"))
        assert not frozen(word, True)[0][-1]
        gap = separated(frozen(word)[1])
        assert gap is not None
        print(word, "incompatible shared column at step", gap)
    for word in sorted(long):
        layers, edges = frozen(word)
        k = rigid(layers, edges)
        assert k is not None and word[k:k+15] in short
        print(word, "rigid smaller side in window starting at", k)
    print(len(short), "edge and adjacent checks,", len(long), "inner checks")


if __name__ == "__main__":
    check()
