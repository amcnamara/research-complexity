"""An independent path-order compiler with a per-table RMS cap.

The optional budget callback receives the unary size u (as an integer) and
returns an integer >= 2. See sampler.md for the asymptotic main regime.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import islice
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-adaptive"))
import levels as L
from amplify import translation
from traversal import locate


def calls(ell, j):
    # Sum 4^(j-i) (10*4^i-1)/3 over i=0,...,j, plus one pair.
    return 2 + L.repetition(ell)*(((30*j+26)*4**j+1)//9)


def square_cost(ell):
    cost = calls(ell, L.FIRST)**2
    for j in range(L.FIRST+1, ell+1):
        cost += (1 << (ell-j))*calls(ell, j)**2
    return Fraction(cost, 1 << (ell-L.FIRST))


@dataclass(frozen=True)
class Tape:
    ell: int
    trigger: int       # local and global gaps, fresh
    layers: tuple      # (child seed bits, field degree) starting at the leaves
    root: int          # seed bits for all cluster addresses

    @property
    def bits(self):
        return self.ell-L.FIRST + 4*self.ell + self.trigger + self.root


def plan(ell, inner, outer):
    h = L.gap(ell)
    s = h*max(inner, outer)
    depth = (calls(ell, ell)-3).bit_length()  # ceiling log of count after the pair
    layers = []
    for _ in range(depth):
        b = 1 << (h+s.bit_length()-1).bit_length()
        layers.append((s, b))
        s += 2*b
    return Tape(ell, h*(inner+outer), tuple(layers), s)


def choose(space, cap, inner, outer):
    ell, last = L.FIRST, None
    while square_cost(ell) <= cap*cap:
        tape = plan(ell, inner, outer)
        if tape.bits + 2*ell > space:
            break
        last = tape
        ell += 1
    return last


@lru_cache(maxsize=128)
def design(u, cap):
    assert u >= 2 and cap >= 2
    total = factorial(L.vertices(u, 3))
    space = total.bit_length()-1-u*u
    return total, choose(space, cap, L.width(u), L.width(1 << (u*u)))


def words(layers, seed):
    """Expand left-to-right without one Python stack frame per level."""
    pending = [(len(layers), seed)]
    while pending:
        depth, node = pending.pop()
        if depth == 0:
            yield node
            continue
        s, b = layers[depth-1]
        mask, left = divmod(node, 1 << s)
        # Index zero has zero dot products in every position.
        right = left ^ (translation(s, b, mask) if mask else 0)
        pending.append((depth-1, right))
        pending.append((depth-1, left))


def locations(ell, j):
    """False means start a new cluster. Every later move inside it is local."""
    R = L.repetition(ell)
    for a, n in L.layout(j):
        for _ in range(n):
            yield False
            yield from (True for _ in range(R*((10*a-1)//3)-1))


def addresses(u, j, tape, seed):
    """Low bits give the first matrix, then both fresh gaps, then the root."""
    h = L.gap(tape.ell)
    seed, x = divmod(seed, 1 << (u*u))
    inner, outer = L.base(u), L.base(1 << (u*u))
    yield x
    x, seed = L.advance(u, x, seed, True, h, inner)
    yield x
    x, seed = L.advance(u, x, seed, False, h, outer)
    assert 0 <= seed < 1 << tape.root
    labels = words(tape.layers, seed)
    for i, local in enumerate(locations(tape.ell, j)):
        label = next(labels)
        # The fresh global gap has supplied the first cluster's start.
        if i:
            x, _ = L.advance(u, x, label, local, h, inner if local else outer)
        yield x


def evaluate_rank(u, rank, source, cap, adaptive=False):
    total, tape = design(u, cap)
    assert 0 <= rank < total
    if tape is None:
        g, i = divmod(rank, u-1)
        if g >= 1 << (u*u):
            return 0
        x = L.relabel(u, g, L.adjacent(u)[i])
        return int(source(u, g) != source(u, x))

    ell = tape.ell
    block = 1 << (u*u+tape.bits)
    if rank >= total-total % block:
        return 0
    seed, digit = divmod(rank % block, 1 << (ell-L.FIRST))
    seed, coin = divmod(seed, 1 << (4*ell))
    j = L.level(ell, digit)
    stream = addresses(u, j, tape, seed)
    if not adaptive:
        stream = iter(list(stream))
    signs = (1-2*int(source(u, x)) for x in stream)
    left, right = islice(signs, 2)
    if left == right:
        if not adaptive:
            for _ in signs:
                pass
        return 0
    rows = L.scores(ell, j, signs)
    return int(coin < L.threshold(ell, j, rows, single=True))


def evaluate(v, arcs, source, budget=None, adaptive=False):
    position = locate(v, arcs)
    if position is None:
        return 0
    u, rank = position
    cap = max(2, u.bit_length()-1) if budget is None else budget(u)
    return evaluate_rank(u, rank, source, cap, adaptive)
