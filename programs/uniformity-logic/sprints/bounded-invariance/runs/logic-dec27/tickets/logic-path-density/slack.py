"""A comparison list of size at most (1+eta)*N. See slack.md."""
from fractions import Fraction
from math import ceil, comb, factorial

from compiler import Plan, simple, suffix_size
from generators import BOUND, degree, image, perm
from groups import div_up, subset


def subrank(length, positions):
    """Lexicographic rank of the sorted tuple among subsets of this weight."""
    left = len(positions)
    chosen = set(positions)
    rank = 0
    for i in range(length):
        if not left:
            break
        if i in chosen:
            left -= 1
        else:
            rank += comb(length-i-1, left-1)
    return rank


def act(u, g, p):
    """Like encoding.relabel, using a bit array at the larger test sizes."""
    bits = f"{g:0{u*u}b}"
    return int("".join(bits[i*u+j] for i in p for j in p), 2)


class Grids:
    """Coordinate 0 or 1 selects a disjoint interval of length ell."""
    def __init__(self, u, ell, batch, bound=BOUND):
        assert 1 <= ell and 3*ell <= u and batch >= 1
        self.u, self.ell, self.batch, self.bound = u, ell, batch, bound
        self.h = sum(div_up(comb(ell, j), batch) for j in range(ell+1))
        self.total = 1 << (u*u)
        self.free = self.total >> ell
        self.reps = self.h * self.free
        self.slots = self.total + 4*bound*self.reps

    def positions(self, g, axis):
        word = f"{g:0{self.u*self.u}b}"
        return tuple(i for i in range(self.ell)
                     if word[(i+axis*self.ell)*(self.u+1)] == "1")

    def coordinate(self, g, axis):
        positions = self.positions(g, axis)
        rank = subrank(self.ell, positions)
        start = (rank//self.batch)*self.batch
        width = min(self.batch, comb(self.ell, len(positions))-start)
        return rank-start, width

    def move(self, g, axis, target):
        """Move within one batch, preserving the order within each bit class."""
        positions = self.positions(g, axis)
        rank = subrank(self.ell, positions)
        start = (rank//self.batch)*self.batch
        assert 0 <= target < min(self.batch, comb(self.ell, len(positions))-start)
        if start+target == rank:
            return g
        ones = set(subset(self.ell, len(positions), start+target))
        offset = axis*self.ell
        src = set(positions)
        old_zero = iter(i for i in range(self.ell) if i not in src)
        old_one = iter(positions)
        p = list(range(self.u))
        for i in range(self.ell):
            p[offset+i] = offset+next(old_one if i in ones else old_zero)
        return act(self.u, g, p)

    def representative(self, axis, ix):
        """Unrank a partially normalized graph from h choices and u^2-ell free bits."""
        assert 0 <= ix < self.reps
        block, bits = divmod(ix, self.free)
        for j in range(self.ell+1):
            count = div_up(comb(self.ell, j), self.batch)
            if block < count:
                positions = set(subset(self.ell, j, block*self.batch))
                break
            block -= count
        frozen = {(axis*self.ell+i)*(self.u+1): str(int(i in positions))
                  for i in range(self.ell)}
        other = iter(f"{bits:0{self.u*self.u-self.ell}b}")
        return int("".join(frozen[i] if i in frozen else next(other)
                           for i in range(self.u*self.u)), 2)

    def outside(self, g, axis, gen):
        complement = [i for i in range(self.u) if i//self.ell != axis]
        assert degree(len(complement)) <= self.bound
        if gen >= degree(len(complement)):
            return g
        p = list(range(self.u))
        for x, y in zip(complement, perm(len(complement), gen)):
            p[x] = complement[y]
        return act(self.u, g, p)

    def along_chain(self, g):
        i, _ = self.coordinate(g, 0)
        j, _ = self.coordinate(g, 1)
        return self.move(g, 0, i-1) if i and j else g

    def on_axes(self, g, axis, gen):
        """Number the i=0 row first, followed by the j=0 column without its corner."""
        i, a = self.coordinate(g, 0)
        j, b = self.coordinate(g, 1)
        assert (i, j)[axis] == 0
        if axis == 1 and i == 0:
            return g
        n = a+b-1
        assert degree(n) <= self.bound
        if gen >= degree(n):
            return g
        out = image(n, gen, j if i == 0 else b+i-1)
        x, y = (0, out) if out < b else (out-b+1, 0)
        return self.move(self.move(g, 0, x), 1, y)

    def pair(self, index):
        assert 0 <= index < self.slots
        if index < self.total:
            return index, self.along_chain(index)
        region, offset = divmod(index-self.total, self.bound*self.reps)
        ix, gen = divmod(offset, self.bound)
        outside, axis = divmod(region, 2)
        g = self.representative(axis, ix)
        return g, (self.outside if outside else self.on_axes)(g, axis, gen)


def parameters(eta):
    assert isinstance(eta, Fraction) and 0 < eta <= 1
    batch = ceil(8*BOUND/eta)
    ell = 1
    while (ell+1)*batch > 1 << ell:
        ell += 1
    return ell, batch


def mixed(u, eta=Fraction(1, 2)):
    """Choose k+2 when fixed fractional slack is available and both blocks fit."""
    ell, batch = parameters(eta)
    if u < 3*ell:
        return simple(u)
    total = 1 << (u*u)
    k = suffix_size(total)
    if factorial(k) < (1+eta)*total:
        return simple(u)
    grids = Grids(u, ell, batch)
    assert grids.slots <= (1+eta)*total
    return Plan(k+2, grids.slots, grids.pair)
