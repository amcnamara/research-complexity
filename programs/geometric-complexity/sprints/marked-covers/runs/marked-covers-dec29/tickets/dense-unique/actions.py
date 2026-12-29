"""Maps on supplied five-sheet actions in the two plat presentations.

A permutation is its tuple of five images numbered 0 through 4.
A top tuple lists one down meridian per cap in order. The new presentation
also records the two outgoing geometric labels per literal crossing.
"""

from functools import cache
from itertools import pairwise, permutations

from layout import bounds, levels, rectangle


ONE = tuple(range(5))
D = (1, 0, 3, 2, 4)
X = (2, 4, 0, 3, 1)
Y = (1, 0, 2, 4, 3)
Z = (4, 3, 2, 1, 0)


@cache
def mul(a, b):
    return tuple(a[i] for i in b)


@cache
def inv(a):
    return tuple(a.index(i) for i in ONE)


def rename(a, p):
    return mul(mul(p, a), inv(p))


SEEDS = {tuple(rename(a, p) for a in (D, X, Y)): p for p in permutations(ONE)}


def encode(bits, p=ONE):
    """Choose any simultaneous sheet relabeling of the canonical action."""
    bits, p = tuple(bits), tuple(p)
    if not bits or any(b not in (0, 1) for b in bits) or tuple(sorted(p)) != ONE:
        raise ValueError("nonempty bit list and sheet permutation required")
    return tuple(rename(a, p) for a in (D, X, Y) + tuple(Z if b else Y for b in bits))


def decode(top):
    """Recognize the reviewed tuple forms. Return None on the trivial action."""
    if len(top) < 4:
        raise ValueError("at least four caps required")
    if all(a == ONE for a in top):
        return None
    p = SEEDS.get(top[:3])
    if p is None:
        raise ValueError("invalid seed")
    y, z = rename(Y, p), rename(Z, p)
    if any(a not in (y, z) for a in top[3:]):
        raise ValueError("invalid return label")
    return tuple(int(a == z) for a in top[3:]), p


def apply_crossing(labels, letter):
    """Update geometric labels in place and return the ordered output pair."""
    i = abs(letter)-1
    a, b = labels[i], labels[i+1]
    x, y = (b, rename(a, inv(b))) if letter > 0 else (rename(b, a), a)
    labels[i], labels[i+1] = x, y
    return x, y


@cache
def slits(direction):
    """Recover signed local slot indices by crossing vertical slits behind tubes."""
    result = []
    for (x, _, z), (a, _, _) in pairwise(rectangle(direction)):
        if a != x and z <= -2:
            for j, center in enumerate((-12, -4, 4, 12), 1):
                if min(a, x) == center:  # slit at center + 1/2
                    result.append((a - x)*j)
    return tuple(result)


def read(labels, window):
    v = ONE
    for j in slits(window["direction"]):
        a = labels[window["first"] - 2 + abs(j)]
        v = mul(v, a if j > 0 else inv(a))
    return v


def forward(old_top):
    """Extend a legal action to the expanded diagram. Include all based readings."""
    top = tuple(map(tuple, old_top))
    decode(top)
    n = len(top)-3
    labels = [g for a in top for g in (a, inv(a))]
    outputs, marks = [], {}
    for row in levels(n):
        for window in row.get("readings", ()):
            marks[tuple(window["label"])] = read(labels, window)
        for letter in row.get("crossings", ()):
            outputs.append(apply_crossing(labels, letter))
    if any(labels[i] != inv(labels[i+1]) for i in range(0, len(labels), 2)):
        raise ValueError("bottom caps did not close")
    return (top, tuple(outputs)), marks


def backward(expanded):
    """Read the old input cut after the inverse. Validate the supplied extensions."""
    (top, outputs), _ = forward(expanded[0])
    if expanded[1] != outputs:
        raise ValueError("wrong geometric crossing data")
    n = len(top)-3
    labels = [g for a in top for g in (a, inv(a))]
    count = 8 * bounds(n)["marks"]
    i = 0
    for row in levels(n):
        for letter in row.get("crossings", ()):
            a = abs(letter)-1
            labels[a:a+2] = outputs[i]
            i += 1
        if i == count:
            break
    return tuple(labels[::2])


def vector(marks, n):
    """Return singleton bits and verify all pair XOR readings."""
    readings = {k: sum(i != j for i, j in enumerate(g)) for k, g in marks.items()}
    if len(readings) != n*(n+1)//2 or not set(readings.values()) <= {0, 4}:
        raise ValueError("invalid list of readings")
    bits = tuple(readings[i,]//4 for i in range(1, n+1))
    for i in range(n):
        for j in range(i+1, n):
            if readings[i+1, j+1] != 4*(bits[i] ^ bits[j]):
                raise ValueError("invalid pair reading")
    return bits
