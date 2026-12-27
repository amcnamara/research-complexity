"""Two calls per active path. The pair sampler is external to both evaluations."""
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
import sys

from cells import cell, lift, relabel, unrank

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-random"))
from traversal import locate, size
from amplify import base
from generators import degree, perm


def valuation(n):
    return (n & -n).bit_length()-1


@dataclass(frozen=True)
class Plan:
    u: int
    vertices: int
    graphs: int
    orders: int
    bits: int
    slots: int
    tails: tuple       # half-open intervals encoded by start and length

    @property
    def active(self):
        return self.graphs*self.slots

    @property
    def tail_count(self):
        return len(self.tails)

    def part(self, rank):
        """Equality of these keys defines the partition."""
        assert 0 <= rank < self.orders
        if rank >= self.active:
            index = bisect_right(self.tails, (rank, self.orders))-1
            return ("tail", self.tails[index])
        return ("cell", cell(self.u, rank//self.slots))

    def weight(self, rank):
        kind, c = self.part(rank)
        n = c[1] if kind == "tail" else c.size*self.slots
        return Q(n, self.orders)

    def mate(self, rank, fresh):
        """Use one independent uniform rank to sample uniformly inside the part."""
        assert 0 <= fresh < self.orders
        kind, c = self.part(rank)
        if kind == "tail":
            start, length = c
            return start + fresh % length
        # slots * u! divides orders. Lifting has the same multiplicity everywhere.
        q, slot = divmod(fresh, self.slots)
        graph = lift(self.u, c, q % factorial(self.u))
        return graph*self.slots+slot

    def addresses(self, rank):
        assert 0 <= rank < self.orders
        if rank >= self.active:
            return ()
        x, slot = divmod(rank, self.slots)
        y = cell(self.u, x).rep
        return y, move(self.u, x, self.bits, slot % (1 << self.bits))

    def evaluate(self, rank, source):
        pair = self.addresses(rank)
        if not pair:
            return 0
        return int(source(self.u, pair[0]) != source(self.u, pair[1]))

    def error_bound(self):
        """Uniform rational relative error guarantee, including inactive ranks."""
        c, J = base(self.u)
        tail = Q(J-1, J)**(2*(self.bits//c))
        return 1-Q(self.active, self.orders)*(1-tail)


@lru_cache(maxsize=128)
def design(u):
    assert u >= 2
    v = size(u)
    V, N = factorial(v), 1 << (u*u)
    R, quotient = V//N, V//factorial(u)
    b = min(R.bit_length()-u.bit_length(), valuation(quotient))
    assert b >= degree(u).bit_length()
    copies = R >> b
    while quotient % (copies << b):
        copies -= 1
    d = copies << b
    assert 0 < d <= R and quotient % d == 0
    # Each factorial divides V. Finish sooner if the entire remainder divides V.
    tails = []
    start, block, j = N*d, V, v
    while start < V:
        left = V-start
        while block > left:
            block //= j
            j -= 1
        length = block if V % left else left
        tails.append((start, length))
        start += length
    return Plan(u, v, N, V, b, d, tuple(tails))


def move(u, x, bits, seed):
    """Compose independent letters of the padded generator list."""
    generators = degree(u)
    width = generators.bit_length()
    for _ in range(bits//width):
        seed, i = divmod(seed, 1 << width)
        if i < generators:
            x = relabel(u, x, perm(u, i))
    return x


def ordered_path(u, rank):
    """Arc list on names 1 through k+3 in the specified traversal order."""
    plan = design(u)
    assert 0 <= rank < plan.orders
    word = unrank(plan.vertices, rank)
    return [(a+1, b+1) for a, b in zip(word, word[1:])]


def evaluate(v, arcs, source):
    """A single run only. No mate or shared seed is supplied."""
    found = locate(v, arcs)
    if found is None:
        return 0
    u, rank = found
    return design(u).evaluate(rank, source)
