"""Independent path orders. Only the traversal rank supplies sampling bits."""
from dataclasses import dataclass
from functools import lru_cache
from math import factorial, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-fidelity"))
from fidelity import certificate, fidelity
from encoding import control, rank, suffix_size


def size(u):
    if u < 2:
        return 2*u
    return suffix_size(1 << (u*u))+3


def path_rank(v, arcs):
    """Exact spanning directed path on 1..v, with arbitrary initial vertex."""
    if v < 1 or len(arcs) != v-1:
        return None
    succ = dict(arcs)
    first = set(range(1, v+1)).difference(succ.values())
    if len(succ) != v-1 or len(first) != 1:
        return None
    word = [first.pop()]
    seen = set(word)
    while word[-1] in succ:
        y = succ[word[-1]]
        if not 1 <= y <= v or y in seen:
            return None
        seen.add(y)
        word.append(y)
    if len(word) != v:
        return None
    return rank([z-1 for z in word])


def locate(v, arcs):
    z = path_rank(v, arcs)
    if z is None:
        return None
    for u in range(2, v):
        w = size(u)
        if v == w:
            return u, z
        if v < w:
            break
    return None


def move(side, j, a):
    """Four affine shears and inverses on the square torus, with multiplicity."""
    assert 0 <= j < side*side and 0 <= a < 8
    x, y = divmod(j, side)
    if a & 4:
        x, y = y, x
    step = 2*y + (a & 1)
    x = (x-step if a & 2 else x+step) % side
    if a & 4:
        x, y = y, x
    return x*side+y


def threshold(m, hits, j, limit):
    """Integer root comparison with a ceiling of limit slots per hit."""
    assert 0 <= hits <= m and 0 <= j < 2*m*m and m <= limit <= 2*m
    return int(j < min(m*m, limit*hits) and (m*m-j)**2 > m**3 * max(0, m-2*hits))


@dataclass(frozen=True)
class Design:
    total: int
    width: int
    side: int
    steps: int
    block: int
    limit: int

    def decode(self, z):
        assert 0 <= z < self.total
        if z >= self.total-self.total % self.block:
            return None
        m = self.steps
        y, j = divmod(z % self.block, 2*m*m)
        y, start = divmod(y, self.side**2)
        indices = [start]
        for _ in range(m-1):
            y, letter = divmod(y, 8)
            indices.append(move(self.side, indices[-1], letter))
        assert y == 0
        return tuple(indices), j


@lru_cache(maxsize=128)
def design(u, cap=None):
    """None uses the largest fitting walk. A cap counts individual calls."""
    assert u >= 2 and (cap is None or cap >= 2)
    v = size(u)
    total, width = factorial(v), factorial(v-2)
    side = 1+isqrt(width-1)
    e = 1-(1-certificate(u))*width/(side**2)
    assert 0 <= e < 1
    m = 1
    while True:
        block = side**2 * 8**(m-1) * (2*m*m)
        if block*m > total or (cap is not None and 2*m > cap):
            break
        limit = max(m, (2*m-1)//(1+e))
        best = Design(total, width, side, m, block, limit)
        m += 1
    return best


def calls(u, z, cap=None):
    d = design(u, cap)
    decoded = d.decode(z)
    if decoded is None:
        return (), 0
    positions, j = decoded
    pair = fidelity(u).pair
    return tuple(pair(i) if i < d.width else (0, 0) for i in positions), j


def evaluate(v, arcs, source, budget=None):
    """Optional budget is a fixed function of u, independent of the table."""
    key = locate(v, arcs)
    if key is None:
        return 0
    u, z = key
    cap = None if budget is None else budget(u)
    limit = design(u, cap).limit
    pairs, j = calls(u, z, cap)
    if not pairs:
        return 0
    # All query addresses, including duplicates, have been constructed.
    hits = sum(source(u, x) != source(u, y) for x, y in pairs)
    return threshold(len(pairs), hits, j, limit)
